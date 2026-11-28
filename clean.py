import pandas as pd, numpy as np

def shed_hours(s):
    """Shedding log -> (group keys, ts) har shed ghantay ke liye."""
    s = s.copy()
    d = pd.to_datetime(s.date, format="%d/%m/%Y")
    st = d + pd.to_timedelta(s.start_time + ":00")
    en = d + pd.to_timedelta(s.end_time + ":00")
    en = en.where(en > st, en + pd.Timedelta(days=1))      # overnight fix
    first = st.dt.floor("h")
    last = (en - pd.Timedelta(minutes=1)).dt.floor("h")
    n = ((last - first) / pd.Timedelta(hours=1)).astype(int) + 1
    r = s.loc[s.index.repeat(n)].copy()
    off = r.groupby(level=0).cumcount()
    r["ts"] = first.loc[r.index].values + pd.to_timedelta(off.values, unit="h")
    keys = [c for c in ["window_id", "feeder_id"] if c in r.columns]
    return r[keys + ["ts"]].drop_duplicates()

def build_hourly(m, shed, feeders):
    """Raw meter -> saaf hourly table with demand (NaN jahan unknown)."""
    m = m.copy()
    m["ts"] = pd.to_datetime(m.ts) + pd.Timedelta(hours=5)   # UTC -> PKT
    gk = [c for c in ["window_id", "feeder_id"] if c in m.columns]
    m = m.drop_duplicates(gk + ["ts"])
    m = m.merge(feeders[["feeder_id", "capacity_mw"]], on="feeder_id", how="left")
    kw = m.load > 20 * m.capacity_mw                          # kW -> MW
    m.loc[kw, "load"] = m.loc[kw, "load"] / 1000
    m["kw_fixed"] = kw
    sh = shed_hours(shed)
    out = []
    for key, g in m.groupby(gk):
        key = key if isinstance(key, tuple) else (key,)
        g = g.set_index("ts").sort_index()
        idx = pd.date_range(g.index.min(), g.index.max(), freq="h")
        load = g.load.reindex(idx); volt = g.voltage_kv.reindex(idx)
        q = sh
        for k, v in zip(gk, key): q = q[q[k] == v]
        shf = pd.Series(idx.isin(q.ts), index=idx).values
        ok = (load.values > 0) & (volt.values > 0) & ~shf
        dem = np.where(ok, load.values, np.nan)
        # pick-up correction: shed ke baad wale pehle ghantay ka load zyada hota hai
        run = 0
        for i in range(len(idx)):
            if shf[i]: run += 1
            else:
                if run > 0 and ok[i]:
                    dem[i] = load.values[i] / (1 + 0.12 * min(run, 3))
                run = 0
        status = np.where(shf, "shed", np.where(load.isna(), "missing",
                 np.where((load.values <= 0) | (volt.values <= 0), "outage", "ok")))
        df = pd.DataFrame({"ts": idx, "load": load.values, "voltage_kv": volt.values,
                           "shed": shf.astype(int), "demand": dem, "status": status})
        for k, v in zip(gk, key): df[k] = v
        out.append(df)
    return pd.concat(out, ignore_index=True)

def despike(H, feeders):
    H = H.merge(feeders[["feeder_id","capacity_mw"]], on="feeder_id", how="left", suffixes=("","_f"))
    cap = H["capacity_mw_f"]
    H = H.sort_values([c for c in ["window_id","feeder_id","ts"] if c in H.columns]).reset_index(drop=True)
    gk = [c for c in ["window_id","feeder_id"] if c in H.columns]
    cap = H["capacity_mw_f"]
    med = H.groupby(gk).demand.transform(lambda s: s.rolling(25, center=True, min_periods=5).median())
    bad = (H.demand > 3*med) | (H.demand > 3*cap)
    H.loc[bad, "demand"] = np.nan
    H["spike"] = bad.fillna(False)
    return H.drop(columns=["capacity_mw_f"])

def despike(H, feeders):
    H = H.drop(columns=[c for c in ["capacity_mw", "spike"] if c in H.columns])
    H = H.merge(feeders[["feeder_id", "capacity_mw"]], on="feeder_id", how="left")
    gk = [c for c in ["window_id", "feeder_id"] if c in H.columns]
    H = H.sort_values(gk + ["ts"]).reset_index(drop=True)
    med = H.groupby(gk).demand.transform(lambda s: s.rolling(25, center=True, min_periods=5).median())
    bad = ((H.demand > 3 * med) | (H.demand > 3 * H.capacity_mw)).fillna(False)
    H.loc[bad, "demand"] = np.nan
    H["spike"] = bad
    return H.drop(columns=["capacity_mw"])

def despike(H, feeders):
    H = H.drop(columns=[c for c in ["capacity_mw", "spike", "hr_"] if c in H.columns])
    H = H.merge(feeders[["feeder_id", "capacity_mw"]], on="feeder_id", how="left")
    gk = [c for c in ["window_id", "feeder_id"] if c in H.columns]
    H = H.sort_values(gk + ["ts"]).reset_index(drop=True)
    H["hr_"] = H.ts.dt.hour
    med = H.groupby(gk + ["hr_"]).demand.transform(
        lambda s: s.rolling(15, center=True, min_periods=3).median())
    bad = ((H.demand > 1.5 * H.capacity_mw) | (H.demand > 6 * med)).fillna(False)
    H.loc[bad, "demand"] = np.nan
    H["spike"] = bad
    return H.drop(columns=["capacity_mw", "hr_"])
