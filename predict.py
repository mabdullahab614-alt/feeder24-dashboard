import sys, os, argparse, joblib, numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import clean, features

MARGIN = 1.05

def trip_feats(a, tl):
    gk = [c for c in ["window_id","feeder_id"] if c in a.columns]
    t = tl.copy(); t["trip_time"] = pd.to_datetime(t.trip_time); t["d"] = t.trip_time.dt.normalize()
    dc = t.groupby(gk+["d"]).size().rename("n").reset_index(); out = []
    for k, g in a.groupby(gk):
        kk = k if isinstance(k, tuple) else (k,); q = dc
        for c, v in zip(gk, kk): q = q[q[c]==v]
        s = q.set_index("d").n
        for d in g.date.unique():
            v = s.reindex(pd.date_range(d-pd.Timedelta(days=7), d-pd.Timedelta(days=1))).fillna(0).values
            out.append((*kk, d, v.sum(), v[-1], v[-3:].sum()))
    return a.merge(pd.DataFrame(out, columns=gk+["date","trips7","trips1","trips3"]), on=gk+["date"], how="left")

def plan_day(g, sup, F, margin=MARGIN):
    dem = g.pivot(index="feeder_id", columns="hour", values="demand_mw").reindex(columns=range(24)) * margin
    shed = pd.DataFrame(0, index=dem.index, columns=range(24))
    run = pd.Series(0, index=dem.index); tot = pd.Series(0, index=dem.index)
    for h in range(24):
        pick = pd.Series(1.0, index=dem.index); off = run > 0
        pick[off] = 1 + 0.12*np.minimum(run[off], 3); newshed = pd.Series(0, index=dem.index)
        for st, fids in F.loc[dem.index].groupby("grid_station").groups.items():
            fids = list(fids); load = dem.loc[fids, h]*pick[fids]; avail = sup[st][h]
            cands = [f for f in fids if F.loc[f,"critical"]==0 and run[f]<2 and tot[f]<6]
            cands.sort(key=lambda f: (F.loc[f,"priority_weight"], -dem.loc[f,h])); on = load.sum()
            for f in cands:
                if on <= avail: break
                on -= load[f]; newshed[f] = 1
        shed[h] = newshed.values; run = pd.Series(np.where(newshed==1, run+1, 0), index=dem.index); tot = tot+newshed
    return shed

def plan_day2(g, sup, F, margin=MARGIN):
    """Peak-first: shed hours sab se bade deficit wale ghanton par lagao, budget subah zaya na ho."""
    dem = g.pivot(index="feeder_id", columns="hour", values="demand_mw").reindex(columns=range(24)) * margin
    shed = pd.DataFrame(0, index=dem.index, columns=range(24))
    for st, fids in F.loc[dem.index].groupby("grid_station").groups.items():
        fids = list(fids); n = len(fids)
        Dm = dem.loc[fids].values
        crit = F.loc[fids, "critical"].values == 1
        w = F.loc[fids, "priority_weight"].values
        avail = np.asarray(sup[st], float)
        S = np.zeros((n, 24), int)
        def loads():
            L = np.zeros(24)
            for i in range(n):
                run = 0
                for h in range(24):
                    if S[i, h]: run += 1
                    else:
                        L[h] += Dm[i, h] * (1 + 0.12 * min(run, 3)); run = 0
            return L
        def can(i, h):
            if crit[i] or S[i, h] or S[i].sum() >= 6: return False
            l = 0; j = h - 1
            while j >= 0 and S[i, j]: l += 1; j -= 1
            r = 0; j = h + 1
            while j < 24 and S[i, j]: r += 1; j += 1
            return l + 1 + r <= 2
        dead = set()
        for _ in range(72):
            over = loads() - avail
            hs = [h for h in np.argsort(-over) if over[h] > 1e-9 and h not in dead]
            if not hs: break
            h = hs[0]; added = []
            for i in sorted(range(n), key=lambda i: (w[i], -Dm[i, h])):
                if over[h] <= 1e-9: break
                if can(i, h):
                    S[i, h] = 1; added.append(i); over = loads() - avail
            if over[h] > 1e-9:
                for i in added: S[i, h] = 0
                dead.add(h)
        shed.loc[fids] = S
    return shed


def main(data, out):
    os.makedirs(out, exist_ok=True)
    T = os.path.join(data, "test") if os.path.isdir(os.path.join(data, "test")) else data
    root = data if os.path.exists(os.path.join(data, "feeders.csv")) else os.path.dirname(T)
    F = pd.read_csv(os.path.join(root, "feeders.csv")); cal = pd.read_csv(os.path.join(root, "calendar.csv"))
    # ---- B ----
    mb = joblib.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), "model_b.joblib"))
    rb = pd.read_csv(f"{T}/task_b_rows.csv"); rb["date"] = pd.to_datetime(rb.date)
    Ht = clean.despike(clean.build_hourly(pd.read_csv(f"{T}/meter_readings.csv"), pd.read_csv(f"{T}/shedding_log.csv"), F), F)
    tg = {k: pd.DatetimeIndex(sorted(g.date.unique())) for k, g in rb.groupby(["window_id","feeder_id"])}
    Xt = features.make(Ht, tg, pd.read_csv(f"{T}/weather.csv"), cal, F)
    Xt["pred"] = (mb.predict(Xt[features.FEATS])*Xt.lvl_f).clip(lower=0)
    o = rb.merge(Xt[["window_id","feeder_id","date","hour","pred"]], on=["window_id","feeder_id","date","hour"], how="left")
    o["pred"] = o.pred.fillna(o.feeder_id.map(F.set_index("feeder_id").capacity_mw)*0.4)
    o["demand_mw"] = o.pred; o[["row_id","demand_mw"]].to_csv(f"{out}/submission_b.csv", index=False)
    # ---- A ----
    ma = joblib.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), "model_a.joblib"))
    ra = pd.read_csv(f"{T}/task_a_rows.csv"); ra["date"] = pd.to_datetime(ra.date); ra = ra.rename(columns={"complaints_24h":"comp_feat"})
    At = trip_feats(ra, pd.read_csv(f"{T}/trip_log.csv")); Fm = F.copy()
    for c in ["category","loss_band","grid_station"]: Fm[c+"_c"] = Fm[c].astype("category").cat.codes
    At = At.merge(Fm[["feeder_id","capacity_mw","critical","transformer_age_years","category_c","loss_band_c","grid_station_c"]], on="feeder_id")
    c2 = cal.copy(); c2["date"] = pd.to_datetime(c2.date); At = At.merge(c2, on="date", how="left")
    wt = pd.read_csv(f"{T}/weather.csv"); tt = pd.to_datetime(wt.ts_local); wt["date"] = tt.dt.normalize(); wt["hour"] = tt.dt.hour
    bw = wt.assign(block=wt.hour//6).groupby(["window_id","date","block"]).agg(temp=("temp_c","mean"), hum=("humidity","mean"),
         wind=("wind_kmh","mean"), rain=("rain_mm","sum"), cloud=("cloud_pct","mean")).reset_index()
    At = At.merge(bw, on=["window_id","date","block"], how="left"); At["dow"] = At.date.dt.dayofweek
    At["trip_prob"] = ma["model"].predict_proba(At[ma["feats"]])[:,1]; At["trip_flag"] = (At.trip_prob >= ma["thr"]).astype(int)
    ra[["row_id"]].merge(At[["row_id","trip_prob","trip_flag"]], on="row_id", how="left").to_csv(f"{out}/submission_a.csv", index=False)
    # ---- C ----
    ss = pd.read_csv(f"{T}/station_supply.csv"); ss["date"] = pd.to_datetime(ss.date); Fi = F.set_index("feeder_id"); parts = []
    for (w, d), g in o.groupby(["window_id","date"]):
        s = ss[(ss.window_id==w)&(ss.date==d)]
        sup = {st: x.sort_values("hour").available_mw.values for st, x in s.groupby("grid_station")}
        sh = plan_day2(g[["feeder_id","hour","demand_mw"]], sup, Fi)
        gg = g[["row_id"]].copy(); gg["shed"] = [sh.loc[f,h] for f,h in zip(g.feeder_id, g.hour)]; parts.append(gg)
    pd.concat(parts).to_csv(f"{out}/submission_c.csv", index=False)
    o.merge(F[["feeder_id","grid_station"]], on="feeder_id").merge(pd.concat(parts), on="row_id").to_csv(f"{out}/report_data.csv", index=False)
    print("done ->", out)

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--data", required=True); ap.add_argument("--out", default="outputs")
    a = ap.parse_args(); main(a.data, a.out)
