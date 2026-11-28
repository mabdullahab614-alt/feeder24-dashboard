import numpy as np, pandas as pd, warnings
warnings.filterwarnings("ignore")

def _key(k): return k if isinstance(k, tuple) else (k,)

def make(H, targets, W, cal, F):
    H = H.copy(); H["date"] = H.ts.dt.normalize(); H["hour"] = H.ts.dt.hour
    gk = [c for c in ["window_id", "feeder_id"] if c in H.columns]
    rows = []
    for k, g in H.groupby(gk):
        k = _key(k)
        P = g.pivot_table(index="date", columns="hour", values="demand", aggfunc="mean").reindex(columns=range(24))
        idx = P.index[1:] if targets is None else targets[k]
        full = P.reindex(pd.date_range(min(P.index.min(), idx.min()) - pd.Timedelta(days=7),
                                       max(P.index.max(), idx.max())))
        L = np.stack([full.shift(j).reindex(idx).values for j in range(1, 8)])   # 7 x n x 24
        n = len(idx)
        d = pd.DataFrame({
            "date": np.repeat(idx.values, 24), "hour": np.tile(np.arange(24), n),
            "m7": np.nanmean(L, 0).ravel(), "m3": np.nanmean(L[:3], 0).ravel(),
            "md7": np.nanmedian(L, 0).ravel(), "sd7": np.nanstd(L, 0).ravel(),
            "l1": L[0].ravel(), "l2": L[1].ravel(), "l7": L[6].ravel(),
            "lvl": np.repeat(np.nanmean(L, axis=(0, 2)), 24),
            "nvalid": np.repeat(np.isfinite(L).sum((0, 2)), 24),
            "y": full.reindex(idx).values.ravel()})
        for c, v in zip(gk, k): d[c] = v
        rows.append(d)
    X = pd.concat(rows, ignore_index=True)
    Fm = F.copy()
    for c in ["category", "loss_band", "grid_station"]:
        Fm[c + "_c"] = Fm[c].astype("category").cat.codes
    X = X.merge(Fm[["feeder_id", "capacity_mw", "critical", "transformer_age_years", "priority_weight",
                    "category_c", "loss_band_c", "grid_station_c"]], on="feeder_id", how="left")
    c2 = cal.copy(); c2["date"] = pd.to_datetime(c2.date)
    X = X.merge(c2, on="date", how="left")
    w = W.copy(); t = pd.to_datetime(w.ts_local)
    w["date"] = t.dt.normalize(); w["hour"] = t.dt.hour
    wk = [c for c in ["window_id", "date", "hour"] if c in X.columns and c in w.columns]
    w = w[wk + ["temp_c", "humidity", "wind_kmh", "rain_mm", "cloud_pct"]].drop_duplicates(wk)
    X = X.merge(w, on=wk, how="left")
    X["dow"] = X.date.dt.dayofweek
    X["lvl_f"] = X.lvl.fillna(X.capacity_mw * 0.4)
    X["r_m7"] = X.m7 / X.lvl_f; X["r_m3"] = X.m3 / X.lvl_f; X["r_l1"] = X.l1 / X.lvl_f
    X["r_l7"] = X.l7 / X.lvl_f; X["r_sd"] = X.sd7 / X.lvl_f; X["lvl_cap"] = X.lvl_f / X.capacity_mw
    return X

FEATS = ["hour", "dow", "r_m7", "r_m3", "r_l1", "r_l7", "r_sd", "lvl_cap", "lvl_f", "nvalid",
         "capacity_mw", "critical", "transformer_age_years", "priority_weight",
         "category_c", "loss_band_c", "grid_station_c", "is_holiday", "ramadan",
         "temp_c", "humidity", "wind_kmh", "rain_mm", "cloud_pct"]
