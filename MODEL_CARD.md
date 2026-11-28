# MODEL_CARD: FEEDER-24 (Team The AI Duo)

## Data preparation
- Meter timestamps converted UTC -> PKT; duplicate (feeder, hour) rows dropped.
- kW/MW reconfiguration fixed: readings above 20x feeder capacity divided by 1000.
- Shedding log (hand-typed, overnight windows fixed) expanded to shed hours; those hours, outages (load or voltage <= 0) and missing hours are treated as unknown demand, not zero.
- Pick-up correction: first hour after a shed run is divided by (1 + 0.12 * min(k, 3)) to recover true demand.
- Spike removal: demand > 1.5x capacity or > 6x its same-hour rolling median set to missing.
- Task A: complaints_24h is NOT used. In training it is from the complaints archive and leaks the same-block trip (AUC 0.88 alone); the test snapshot at 00:00 does not. We verified this on the data.

## Validation
Time-based hold-out: last 60 days of training data, trained only on earlier days.
- Task B (demand): RMSE 0.656 MW, R2 0.880. Naive 7-day same-hour mean: RMSE 0.994 MW. About 34% better.
- Task A (trip risk): ROC-AUC about 0.79, best F1 about 0.36 (best threshold about 0.18).

## Models
- Task A: LightGBM classifier. Features: 7-day trip history (trips7, trips1, trips3), block, day of week, feeder attributes, holiday/Ramadan, block weather.
- Task B: LightGBM regressor predicting demand / recent level. Features: 7-day lags and statistics per hour, feeder attributes, calendar, weather forecast.
- Task C: rule-based plan on forecast demand, see below.

## Classification cut-off
trip_flag = 1 if trip_prob >= 0.16. Chosen from validation before seeing any test score.

## Shedding plan (Task C) and safety margin
Forecast demand is multiplied by a safety margin of 1.05. For each hour and grid station, if forecast load (with pick-up) exceeds available_mw, feeders are shed in order of lowest priority_weight (then largest demand) until the load fits. Shed hours are placed peak-first: the hours with the largest forecast deficit are fixed first, so the 6-hour daily budget is not spent on small early deficits. On a 40-day simulated replay (noisy demand) the average cost was 1746 versus 1955 for the earlier hour-by-hour greedy plan (margin 1.05, better on 70% of days). Critical feeders are never shed, no feeder is off more than 2 hours in a row or 6 hours per day. On the test set this plan satisfies all rules.

## Size and speed
- model_a.joblib: 0.58 MB, model_b.joblib: 2.47 MB.
- Full run on all 15 test windows (cleaning, features, A, B, C): 30 seconds on Colab.

## MVP
Streamlit dashboard (app.py) runs predict.py on any folder with the data/test layout, shows forecast, shedding plan and trip risk per grid station and day, and offers the three CSVs for download. No retraining and no hand-editing.
