<div align="center">

<!-- Animated banner — clickable -->
<a href="https://YOUR-APP-NAME.streamlit.app">
<img src="assets/banner.svg" width="100%" alt="FEEDER-24 Control Room — Built by The AI Duo"/>
</a>

<br/>

<!-- Animated typing subtitle -->
<a href="https://feeder24-control-room.streamlit.app/">
<img src="https://readme-typing-svg.demolab.com?font=Outfit&weight=700&size=18&pause=800&color=F5B72A&center=true&vCenter=true&width=700&lines=Next-day+demand+forecast+for+40+feeders;Trip+risk+for+every+6-hour+block;Fair+load-shedding+plan+with+peak-first+logic;LightGBM+models+under+3+MB+in+total;Runs+on+any+folder+with+the+test+layout;Desktop+%7C+Tablet+%7C+Phone+ready" alt="Features"/>
</a>

<br/><br/>

<!-- Play button badge -->
<a href="https://YOUR-APP-NAME.streamlit.app">
<img src="https://img.shields.io/badge/▶%20%20O%20P%20E%20N%20%20D%20A%20S%20H%20B%20O%20A%20R%20D-F5A800?style=for-the-badge&logo=streamlit&logoColor=white&labelColor=0B3C73" height="55" alt="Open Dashboard"/>
</a>

<br/><br/>

<!-- Stat badges row 1 -->
<a href="#-results"><img src="https://img.shields.io/badge/Task%20A%20AUC-0.79-3B82F6?style=for-the-badge&labelColor=0f172a"/></a>
&nbsp;
<a href="#-results"><img src="https://img.shields.io/badge/Task%20B%20RMSE-0.656%20MW-8B5CF6?style=for-the-badge&labelColor=0f172a"/></a>
&nbsp;
<a href="#-results"><img src="https://img.shields.io/badge/Task%20B%20R%C2%B2-0.88-EC4899?style=for-the-badge&labelColor=0f172a"/></a>
&nbsp;
<a href="#-license"><img src="https://img.shields.io/badge/License-All%20Rights%20Reserved-DC2626?style=for-the-badge&labelColor=0f172a"/></a>

<br/><br/>

<!-- Stat badges row 2 -->
<a href="#-tech-stack"><img src="https://img.shields.io/badge/Models-3%20MB%20total-F59E0B?style=for-the-badge&labelColor=0f172a"/></a>
&nbsp;
<a href="#-tech-stack"><img src="https://img.shields.io/badge/Full%20run-~30%20s-34D399?style=for-the-badge&labelColor=0f172a"/></a>
&nbsp;
<a href="#-features"><img src="https://img.shields.io/badge/Feeders-40-3B82F6?style=for-the-badge&labelColor=0f172a"/></a>
&nbsp;
<a href="#-features"><img src="https://img.shields.io/badge/Grid%20Stations-5-F5A800?style=for-the-badge&labelColor=0f172a"/></a>
&nbsp;
<a href="#-features"><img src="https://img.shields.io/badge/Mobile-Ready-34D399?style=for-the-badge&labelColor=0f172a"/></a>

</div>

---

<img src="https://user-images.githubusercontent.com/73097560/115834477-dbab4500-a447-11eb-908a-139a6edaec5c.gif" width="100%"/>

<br/>

<div align="center">

## 🤖 AI PIPELINE ARCHITECTURE

```
╔════════════════════════════════════════════════════════════════════╗
║                     FEEDER-24 AI PIPELINE                          ║
╠════════════════════════════════════════════════════════════════════╣
║                                                                    ║
║ INPUT: data/ folder  (feeders.csv, calendar.csv, test/ windows)    ║
║    │                                                               ║
║    ▼                                                               ║
║ ┌────────────────────────────────────────────────────┐             ║
║ │  clean.py                                          │             ║
║ │  • UTC → PKT, duplicate hours dropped              │             ║
║ │  • kW / MW meter reconfiguration fixed             │             ║
║ │  • Shed hours, outages = unknown demand, not zero  │             ║
║ │  • Pick-up correction after shedding               │             ║
║ │  • Spike removal                                   │             ║
║ └────────────────────────────────────────────────────┘             ║
║    │                                                               ║
║    ▼                                                               ║
║ ┌────────────────────────────────────────────────────┐             ║
║ │  features.py  (7-day lags, level, weather, calendar)│            ║
║ └────────────────────────────────────────────────────┘             ║
║    │                                                               ║
║    ├──► TASK B  LightGBM regressor   ──► demand_mw  (feeder × hour) ║
║    │                                                               ║
║    ├──► TASK A  LightGBM classifier  ──► trip_prob + trip_flag (≥ 0.16) ║
║    │                                                               ║
║    └──► TASK C  Peak-first planner   ──► shed 0/1  (safety margin 1.05) ║
║             • worst-deficit hours are fixed first                  ║
║             • critical feeders never shed                          ║
║             • max 2 h in a row, max 6 h per day                    ║
║    │                                                               ║
║    ▼                                                               ║
║ OUTPUT: submission_a.csv · submission_b.csv · submission_c.csv     ║
║                                                                    ║
║ ⚡ Trained models only — NO retraining when you press Run AI Models ║
╚════════════════════════════════════════════════════════════════════╝
```

</div>

---

<img src="https://user-images.githubusercontent.com/73097560/115834477-dbab4500-a447-11eb-908a-139a6edaec5c.gif" width="100%"/>

## ✨ Features

<table>
<tr>
<td width="50%">

### 🤖 Intelligence
- ✅ **Task A:** trip probability for every feeder × 6-hour block
- ✅ **Task B:** hourly demand forecast per feeder
- ✅ **Task C:** fair load-shedding plan, **peak-first**
- ✅ **Cleaning pipeline** for raw field data (UTC, kW/MW, hand-typed logs, spikes)
- ✅ **No leakage:** archive-only `complaints_24h` is not used
- ✅ **Time-based validation** (last 60 days held out)

### ⚙️ Rules built in
- ✅ Critical feeders are **never shed**
- ✅ Max **2 hours in a row**, **6 hours per day**
- ✅ Pick-up load after an outage is modelled
- ✅ Safety margin **1.05** on forecast demand

</td>
<td width="50%">

### 📊 Dashboard
- ✅ **Forecast vs available power** chart per grid station
- ✅ **Shedding plan** table (1 = feeder off)
- ✅ **Trip-risk heatmap** per feeder and block
- ✅ **Live metric cards** (peak MW, short hours, feeder-hours shed)
- ✅ **CSV downloads** for all three submissions
- ✅ Pick any **window, day and grid station**

### 🎨 Experience
- ✅ Animated **splash and loading** screens
- ✅ **Sliding photo background**
- ✅ **Dark mode** toggle
- ✅ **Responsive** layout for phone and tablet
- ✅ Power-network **gallery** tab

</td>
</tr>
</table>

---

<img src="https://user-images.githubusercontent.com/73097560/115834477-dbab4500-a447-11eb-908a-139a6edaec5c.gif" width="100%"/>

## 🚀 Live Demo

<div align="center">

### 🌐 [https://YOUR-APP-NAME.streamlit.app](https://YOUR-APP-NAME.streamlit.app)

*Open in browser, pick the data folder, press **Run AI Models***

</div>

---

## 📈 Results

Time-based hold-out: the last 60 days of training data, models trained only on earlier days.

<div align="center">

| Task | Metric | Result | Baseline / note |
|------|--------|--------|-----------------|
| **B** Demand forecast | RMSE | **0.656 MW** (R² 0.88) | 7-day same-hour mean: 0.994 MW, about **34% better** |
| **A** Trip risk | ROC-AUC | **≈ 0.79** | best F1 ≈ 0.36, `trip_flag` cut-off **0.16** |
| **C** Shedding plan | Replay cost | **1746** | earlier hour-by-hour greedy plan: 1955 (**better on 70% of days**) |

</div>

> Task C numbers come from a 40-day simulated replay with noisy demand, not from the hidden test windows.

---

## 🛠 Tech Stack

<div align="center">

|  | Technology | Purpose |
|--|-----------|---------|
| 🧠 | **LightGBM** | Task A classifier and Task B regressor |
| 🐼 | **pandas / NumPy** | Cleaning, features, shedding planner |
| 📐 | **scikit-learn** | Validation metrics |
| 🖥️ | **Streamlit** | Dashboard (MVP) |
| 📊 | **Altair** | Forecast chart |
| 💾 | **joblib** | Trained model files (0.58 MB + 2.47 MB) |
| 🎨 | **Custom CSS** | Animations, dark mode, responsive layout |

</div>

---

## ⚡ Run Locally

```bash
# Clone
git clone https://github.com/mabdullahab614-alt/feeder24-dashboard.git
cd feeder24-dashboard

# Install
pip install -r requirements.txt

# Run the dashboard
streamlit run app.py
# → http://localhost:8501
```

Or use the command line only (no UI):

```bash
python predict.py --data data --out outputs
# writes submission_a.csv, submission_b.csv, submission_c.csv
```

The data folder must have this layout:

```
data/
├── feeders.csv
├── calendar.csv
└── test/
    ├── task_a_rows.csv
    ├── task_b_rows.csv
    ├── meter_readings.csv
    ├── shedding_log.csv
    ├── station_supply.csv
    ├── trip_log.csv
    └── weather.csv
```

---

## 📁 Project Structure

```
feeder24-dashboard/
├── app.py            # Streamlit dashboard
├── predict.py        # Runs cleaning, features, Task A/B/C
├── clean.py          # Raw field data cleaning
├── features.py       # 7-day lag features
├── model_a.joblib    # Trip-risk model
├── model_b.joblib    # Demand model
├── MODEL_CARD.md     # Validation, cut-off, margin, size, speed
├── assets/banner.svg
├── gallery/          # Dashboard photos
└── data/             # Test windows only (training data not included)
```

---

## 👥 Team

<div align="center">

**The AI Duo** · Technoverse 5.0 · Machine Learning · CUI Lahore

| Abdullah Javid | Arhum Amir | Hussain Haider |
|:--:|:--:|:--:|

</div>

---

## 📜 License

**All Rights Reserved © 2026 The AI Duo (Abdullah Javid, Arhum Amir, Hussain Haider)**

This repository is publicly visible **for portfolio and demonstration purposes only**.

**No part of this repository may be copied, modified, distributed, sublicensed, or used** without explicit prior written permission from the authors. Forking or cloning does **not** grant any rights.

The LESCO logo belongs to LESCO. This is a hackathon prototype and not an official LESCO product. Images are for demo purposes only.

For permission, contact:

📧 **Email:** mabdullah.ab614@gmail.com
🔗 **GitHub:** [github.com/mabdullahab614-alt](https://github.com/mabdullahab614-alt)
💼 **LinkedIn:** [linkedin.com/in/abdullah-javid-b217a2384](https://www.linkedin.com/in/abdullah-javid-b217a2384/)

---

<img src="https://user-images.githubusercontent.com/73097560/115834477-dbab4500-a447-11eb-908a-139a6edaec5c.gif" width="100%"/>

<div align="center">

<a href="https://YOUR-APP-NAME.streamlit.app">
<img src="https://readme-typing-svg.demolab.com?font=Outfit&weight=700&size=20&pause=1000&color=F5B72A&center=true&vCenter=true&width=600&lines=Built+with+%E2%99%A5+by+The+AI+Duo;Roshan+Lahore%2C+har+ghar+ke+liye+%E2%9A%A1;Star+%E2%AD%90+if+you+liked+it!" alt="Footer"/>
</a>

<br/><br/>

<a href="https://github.com/mabdullahab614-alt"><img src="https://img.shields.io/badge/GitHub-mabdullahab614--alt-181717?style=for-the-badge&logo=github"/></a>
&nbsp;
<a href="mailto:mabdullah.ab614@gmail.com"><img src="https://img.shields.io/badge/Email-mabdullah.ab614%40gmail.com-ff2d2d?style=for-the-badge&logo=gmail&logoColor=white"/></a>
&nbsp;
<a href="https://www.linkedin.com/in/abdullah-javid-b217a2384/"><img src="https://img.shields.io/badge/LinkedIn-Abdullah%20Javid-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white"/></a>
&nbsp;
<a href="https://YOUR-APP-NAME.streamlit.app"><img src="https://img.shields.io/badge/%F0%9F%8C%90%20Open%20Dashboard-F5A800?style=for-the-badge"/></a>
&nbsp;
<a href="https://github.com/mabdullahab614-alt/feeder24-dashboard/stargazers"><img src="https://img.shields.io/github/stars/mabdullahab614-alt/feeder24-dashboard?style=for-the-badge&logo=github&color=FFD700&labelColor=0f172a"/></a>

<br/>

**⭐ Star this repo if you liked it!**

</div>
