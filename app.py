import os, sys, subprocess, base64, pandas as pd, streamlit as st, altair as alt
HERE = os.path.dirname(os.path.abspath(__file__))
def b64(p):
    return base64.b64encode(open(p, "rb").read()).decode() if p and os.path.exists(p) else ""
LOGO = next((p for p in ["/content/lesco_logo.jpeg", os.path.join(HERE, "lesco_logo.jpeg")] if os.path.exists(p)), None)
HERO = next((p for p in ["/content/hero.jpg", os.path.join(HERE, "hero.jpg")] if os.path.exists(p)), None)
GAL = next((p for p in ["/content/gallery.jpg", os.path.join(HERE, "gallery.jpg")] if os.path.exists(p)), None)
icon, logo_b64 = "⚡", ""
if LOGO:
    from PIL import Image
    icon = Image.open(LOGO); logo_b64 = b64(LOGO)
hero_b64, gal_b64 = b64(HERO), b64(GAL)
st.set_page_config(page_title="FEEDER-24 | The AI Duo", page_icon=icon, layout="wide", initial_sidebar_state="auto")
LOGO_SRC = f"data:image/jpeg;base64,{logo_b64}" if logo_b64 else ""
ICONS = {
 "zap": '<polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"/>',
 "clock": '<circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/>',
 "power": '<path d="M18.36 6.64a9 9 0 1 1-12.73 0"/><line x1="12" y1="2" x2="12" y2="12"/>',
 "alert": '<path d="M10.29 3.86L1.82 18a2 2 0 0 0 1.71 3h16.94a2 2 0 0 0 1.71-3L13.71 3.86a2 2 0 0 0-3.42 0z"/><line x1="12" y1="9" x2="12" y2="13"/><line x1="12" y1="17" x2="12.01" y2="17"/>',
 "folder": '<path d="M22 19a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h5l2 3h9a2 2 0 0 1 2 2z"/>',
 "cpu": '<rect x="4" y="4" width="16" height="16" rx="2"/><rect x="9" y="9" width="6" height="6"/><line x1="9" y1="1" x2="9" y2="4"/><line x1="15" y1="1" x2="15" y2="4"/><line x1="9" y1="20" x2="9" y2="23"/><line x1="15" y1="20" x2="15" y2="23"/><line x1="20" y1="9" x2="23" y2="9"/><line x1="20" y1="14" x2="23" y2="14"/><line x1="1" y1="9" x2="4" y2="9"/><line x1="1" y1="14" x2="4" y2="14"/>',
 "target": '<circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="6"/><circle cx="12" cy="12" r="2"/>',
 "trend": '<polyline points="23 6 13.5 15.5 8.5 10.5 1 18"/><polyline points="17 6 23 6 23 12"/>',
 "dl": '<path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/>',
 "img": '<rect x="3" y="3" width="18" height="18" rx="2"/><circle cx="8.5" cy="8.5" r="1.5"/><polyline points="21 15 16 10 5 21"/>',
}
def ic(n, s=20):
    return (f'<svg class="ic" width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            f'stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{ICONS[n]}</svg>')

with st.sidebar:
    if logo_b64:
        st.markdown(f'<img src="{LOGO_SRC}" class="slogo">', unsafe_allow_html=True)
    st.markdown('<div class="brand">FEEDER-24<br><span style="color:var(--amber)">Control Room</span></div>'
                '<div style="text-align:center;font-family:\'Noto Nastaliq Urdu\',serif;color:var(--sand);font-size:15px;margin-top:6px;direction:rtl">روشن لاہور، ہر گھر کے لیے</div>'
                '<div style="text-align:center;font-size:12px;color:var(--muted);margin-top:4px">AI demand forecast · trip risk · fair shedding</div>', unsafe_allow_html=True)
    st.caption("Team: The AI Duo")
    dark = st.toggle("Dark mode", value=False, key="dark")
    herop = True
    st.markdown("---")
    st.markdown(f'<div class="sh">{ic("folder",18)} Input</div>', unsafe_allow_html=True)
    data = st.text_input("Data folder", os.path.join(HERE, "data"))
    st.caption("Same layout as data/ (feeders.csv, calendar.csv, test/).")
    run = st.button("Run AI Models", use_container_width=True)
    st.markdown("---")
    st.markdown(f'<div class="sh">{ic("cpu",18)} Models</div>', unsafe_allow_html=True)
    st.caption("**Task A** · Trip risk (LightGBM)\n\n**Task B** · Demand forecast (LightGBM)\n\n**Task C** · Fair shedding plan, safety margin 1.05")

LIGHT = ("--blue:#0B3C73;--amber:#F5A800;--sand:#C2512F;--bg1:#FBF6EC;--bg2:#F4EAD7;--card:#FFFFFF;--card2:#F7EEDB;"
         "--ink:#1B2A41;--muted:#6B7A90;--bd:#EADFC8;--side:#F1E5CB;--sidebd:#E2D2AE;--h1:#0B3C73;--h2:#1565A8;"
         "--b1:#0B3C73;--b2:#1565A8;--th:#0B3C73;--sweep:.22;--shadow:rgba(27,42,65,.10);--ovl:rgba(251,246,236,.82);"
         "--shed:#F5A800;--shedink:#1B2A41;--glow:rgba(0,0,0,0);--ok:#2E8B57;--hov:#F7EEDB;--ho1:rgba(8,38,78,.90);--ho2:rgba(11,60,115,.62);")
DARK = ("--blue:#7DB8FF;--amber:#F2B33D;--sand:#F08A63;--bg1:#0C1320;--bg2:#101A2B;--card:#16223A;--card2:#1C2A46;"
        "--ink:#EAF0F8;--muted:#A4B3C9;--bd:#2A3B5C;--side:#09101B;--sidebd:#1E2D49;--h1:#12294A;--h2:#1D4673;"
        "--b1:#2B5C97;--b2:#3F7BC0;--th:#24477A;--sweep:.14;--shadow:rgba(0,0,0,.45);--ovl:rgba(9,16,27,.88);"
        "--shed:#F2B33D;--shedink:#0C1320;--glow:rgba(242,179,61,.35);--ok:#4FD08A;--hov:#1F3254;--ho1:rgba(6,14,28,.94);--ho2:rgba(14,36,66,.72);")
CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;600;800&family=Noto+Nastaliq+Urdu&display=swap');
@property --num {syntax:'<integer>'; initial-value:0; inherits:false;}
:root{/*VARS*/}
html, body, [class*="css"] {font-family:'Poppins',sans-serif;}
.stApp {background:linear-gradient(180deg,var(--bg1) 0%,var(--bg2) 100%);}
.block-container {padding-top:1rem; max-width:1250px;}
header[data-testid="stHeader"] {background:transparent;}
[data-testid="stToolbar"] *, [data-testid="stHeader"] button {color:var(--ink) !important; fill:var(--ink) !important;}
h1,h2,h3,h4,p,span,label {color:var(--ink);}
[data-testid="stWidgetLabel"] p, [data-testid="stSidebar"] p, [data-testid="stSidebar"] label, [data-testid="stToggle"] p {color:var(--ink) !important;}
[data-testid="stCaptionContainer"], [data-testid="stCaptionContainer"] p {color:var(--muted) !important;}
div[data-baseweb="select"] div, div[data-baseweb="select"] input {background-color:var(--card) !important; color:var(--ink) !important;}
div[data-baseweb="select"] > div {border:1px solid var(--bd) !important; border-radius:10px !important; transition:.25s;}
div[data-baseweb="select"] > div:hover {border-color:var(--amber) !important; box-shadow:0 0 0 3px var(--glow);}
div[data-baseweb="select"] svg {fill:var(--ink) !important; color:var(--ink) !important;}
div[data-baseweb="popover"], div[data-baseweb="popover"] > div, div[data-baseweb="popover"] ul, div[data-baseweb="menu"] {background:var(--card) !important; border:1px solid var(--bd);}
li[role="option"], li[role="option"] * {background:var(--card) !important; color:var(--ink) !important;}
li[role="option"]:hover, li[role="option"]:hover *, li[aria-selected="true"], li[aria-selected="true"] * {background:var(--hov) !important;}
.stTextInput input {background:var(--card) !important; color:var(--ink) !important; border:1px solid var(--bd) !important; border-radius:10px !important; transition:.25s;}
.stTextInput input:focus {border-color:var(--amber) !important; box-shadow:0 0 0 3px var(--glow) !important;}
[data-testid="stTextInput"] div[data-baseweb="input"], [data-testid="stTextInput"] div[data-baseweb="base-input"] {background:var(--card) !important; border-color:var(--bd) !important;}
div[data-testid="stAlert"], div[data-testid="stAlert"] > div, [data-testid="stAlertContainer"] {background:var(--card) !important; color:var(--ink) !important; border-radius:12px;}
div[data-testid="stAlert"] {border:1px solid var(--bd) !important; border-left:6px solid var(--ok) !important; animation:rise .6s ease both;}
div[data-testid="stAlert"] p, div[data-testid="stAlert"] div, div[data-testid="stAlert"] span {color:var(--ink) !important;}
div[data-testid="stAlert"] svg {fill:var(--ok) !important; color:var(--ok) !important;}
section[data-testid="stSidebar"] {background:var(--side); border-right:1px solid var(--sidebd);}
hr {border-color:var(--sidebd) !important;}
.ic {vertical-align:-4px; margin-right:6px;}
.slogo {width:92px; height:92px; border-radius:50%; display:block; margin:6px auto 4px; box-shadow:0 0 18px var(--glow),0 6px 16px var(--shadow); animation:breathe 4s ease-in-out infinite;}
.brand {text-align:center; font-weight:800; font-size:20px; color:var(--ink);}
.sh {font-weight:700; font-size:16px; color:var(--ink); margin:6px 0;}
.sh .ic {color:var(--amber);}
@keyframes breathe {0%,100%{box-shadow:0 0 8px var(--glow),0 6px 16px var(--shadow)}50%{box-shadow:0 0 26px var(--glow),0 6px 16px var(--shadow)}}
.hero {position:relative; overflow:hidden; border-radius:22px; padding:34px 42px; margin-bottom:20px; display:flex; gap:26px; align-items:center;
  background:linear-gradient(120deg,var(--h1),var(--h2),var(--h1)); background-size:200% 200%; animation:flow 14s ease infinite;
  box-shadow:0 12px 32px var(--shadow); border:1px solid rgba(255,255,255,.06);}
.hero.photo {background-size:cover; background-position:center 62%; animation:none;}
@keyframes flow {0%{background-position:0% 50%}50%{background-position:100% 50%}100%{background-position:0% 50%}}
.hero:before {content:""; position:absolute; top:0; left:-60%; width:35%; height:100%;
  background:linear-gradient(100deg,transparent,rgba(245,168,0,var(--sweep)),transparent); animation:sweep 7s linear infinite;}
@keyframes sweep {to{left:130%}}
.hero:after {content:""; position:absolute; left:0; right:0; bottom:0; height:6px; background:linear-gradient(90deg,#F2B33D,#F08A63,#F2B33D);}
.hero > * {position:relative; z-index:1;}
.hlogo {width:118px; height:118px; border-radius:50%; flex:none; border:4px solid rgba(255,255,255,.92); box-shadow:0 0 22px var(--glow),0 6px 18px rgba(0,0,0,.35); animation:breathe 4s ease-in-out infinite;}
.tag {display:inline-block; padding:4px 14px; border-radius:99px; font-size:12px; letter-spacing:2px; color:#FFE3A1;
  border:1px solid rgba(255,227,161,.55); background:rgba(245,168,0,.10); margin-bottom:10px;}
.hero h1 {margin:0; font-size:44px; font-weight:800; color:#fff; line-height:1.1; text-shadow:0 2px 12px rgba(0,0,0,.35);}
.hero h1 span {color:#F5B72A;}
.urdu {font-family:'Noto Nastaliq Urdu',serif; color:#FFE3A1; font-size:21px; margin:10px 0 2px; direction:rtl; text-align:left;}
.hero p, .hero b {color:#E6F0FB;}
.hero p {font-size:15px; margin:6px 0 0; max-width:760px;}
.team {margin-top:16px; display:flex; flex-wrap:wrap; gap:10px; align-items:center;}
.team .tn {color:#F5B72A; font-weight:800; letter-spacing:1px; margin-right:6px;}
.chip {padding:6px 16px; border-radius:99px; background:rgba(255,255,255,.14); border:1px solid rgba(255,255,255,.30); color:#fff; font-size:14px; transition:.25s;}
.chip:hover {transform:translateY(-3px); background:rgba(245,168,0,.26); border-color:#F5B72A;}
.strip {display:grid; grid-template-columns:repeat(auto-fit,minmax(280px,1fr)); gap:16px; margin:0 0 22px;}
.sc {position:relative; height:190px; border-radius:18px; overflow:hidden; box-shadow:0 8px 22px var(--shadow); animation:rise .8s ease both;}
.sc img {width:100%; height:100%; object-fit:cover; display:block; transition:.7s;}
.sc:hover img {transform:scale(1.07);}
.sc:after {content:""; position:absolute; inset:0; background:linear-gradient(0deg,rgba(6,14,28,.80),transparent 58%);}
.scp {position:absolute; left:18px; bottom:12px; z-index:2; display:flex; flex-direction:column;}
.scp b {font-size:16px; color:#fff;}
.scp span {font-size:12px; color:#DCE9F7;}
.mc {display:flex; gap:14px; align-items:center; background:var(--card); border:1px solid var(--bd); border-left:6px solid var(--amber);
  border-radius:14px; padding:16px 18px; box-shadow:0 4px 12px var(--shadow); transition:.3s; animation:rise .7s ease both;}
.mc:hover {transform:translateY(-4px); box-shadow:0 10px 24px var(--shadow),0 0 18px var(--glow);}
.mi {width:44px; height:44px; border-radius:12px; display:flex; align-items:center; justify-content:center; background:rgba(242,179,61,.16); color:var(--amber); flex:none;}
.mi .ic {margin:0;}
.ml {color:var(--muted); font-size:13px;}
.mv {color:var(--blue); font-weight:800; font-size:30px; line-height:1.1;}
.mv small {font-size:14px; font-weight:600; margin-left:4px; color:var(--muted);}
@keyframes rise {from{opacity:0; transform:translateY(16px)} to{opacity:1; transform:none}}
.stTabs [data-baseweb="tab-list"] {gap:8px;}
.stTabs [data-baseweb="tab-border"] {background:var(--bd) !important;}
.stTabs [data-baseweb="tab"] {background:var(--card) !important; border:1px solid var(--bd) !important; border-radius:12px 12px 0 0 !important; padding:10px 22px !important; transition:.25s;}
.stTabs [data-baseweb="tab"], .stTabs [data-baseweb="tab"] p, .stTabs [data-baseweb="tab"] div, .stTabs [data-baseweb="tab"] span {color:var(--ink) !important; font-weight:600;}
.stTabs [data-baseweb="tab"]:hover {background:var(--hov) !important; transform:translateY(-2px);}
.stTabs [data-baseweb="tab"]:hover p {color:var(--amber) !important;}
.stTabs [aria-selected="true"] {background:var(--b1) !important; border-color:var(--b1) !important;}
.stTabs [aria-selected="true"], .stTabs [aria-selected="true"] p, .stTabs [aria-selected="true"] div {color:#fff !important;}
.stTabs [data-baseweb="tab-highlight"] {background:var(--amber) !important; height:3px !important;}
.stButton>button, .stDownloadButton>button {background:linear-gradient(90deg,var(--b1),var(--b2)) !important; color:#fff !important; border:0 !important; border-radius:12px; font-weight:600; padding:.6rem 1rem; transition:.25s;}
.stButton>button p, .stDownloadButton>button p {color:#fff !important;}
.stButton>button:hover, .stDownloadButton>button:hover {transform:translateY(-2px); box-shadow:0 8px 20px var(--shadow),0 0 16px var(--glow);}
.sec {font-size:21px; font-weight:700; color:var(--ink); margin:8px 0 4px;}
.sec span {color:var(--sand);}
.sec .ic {color:var(--amber);}
.note {background:rgba(242,179,61,.12); border-left:5px solid var(--amber); padding:10px 14px; border-radius:8px; color:var(--ink); font-size:14px; margin-top:8px;}
.tw {overflow-x:auto; border:1px solid var(--bd); border-radius:12px; background:var(--card); animation:rise .6s ease both;}
.tbl {border-collapse:collapse; width:100%; font-size:13px; color:var(--ink);}
.tbl th {background:var(--th); color:#fff; padding:7px 10px; text-align:center; font-weight:600;}
.tbl th.row_heading {background:var(--card2); color:var(--ink); text-align:left;}
.tbl td {padding:7px 10px; text-align:center; border:1px solid var(--bd); transition:.2s;}
.tbl tr:hover td {filter:brightness(1.15);}
.gal {display:grid; grid-template-columns:repeat(auto-fit,minmax(300px,1fr)); gap:18px; margin-top:10px;}
.gc {background:var(--card); border:1px solid var(--bd); border-radius:16px; overflow:hidden; box-shadow:0 4px 14px var(--shadow); transition:.35s; animation:rise .7s ease both;}
.gc:hover {transform:translateY(-6px); box-shadow:0 14px 30px var(--shadow),0 0 18px var(--glow);}
.gc .im {overflow:hidden; height:260px;}
.gc img {width:100%; height:100%; object-fit:cover; display:block; transition:.6s;}
.gc:hover img {transform:scale(1.06);}
.gc .cp {padding:12px 16px; color:var(--ink); font-weight:600; font-size:14px;}
.gc .cp small {display:block; color:var(--muted); font-weight:400; margin-top:2px;}
.foot {text-align:center; color:var(--muted); font-size:13px; margin-top:30px; padding:14px; border-top:1px solid var(--sidebd);}
.foot b {color:var(--blue);}
.ldr {display:none; position:fixed; inset:0; z-index:999999; flex-direction:column; align-items:center; justify-content:center;
  background:var(--ovl); backdrop-filter:blur(6px); -webkit-backdrop-filter:blur(6px); animation:fin .25s ease .18s both;}
.stApp:has([data-testid="stStatusWidget"]) .ldr, .stApp[data-test-script-state="running"] .ldr {display:flex;}
@keyframes fin {from{opacity:0} to{opacity:1}}
.ldr .stage, .splash .stage {position:relative; width:170px; height:170px; display:flex; align-items:center; justify-content:center; animation:bob 2.2s ease-in-out infinite;}
.ldr .ring, .splash .ring {position:absolute; inset:0; border-radius:50%; background:conic-gradient(from 0deg,transparent 0 55%,#F5A800 85%,#C2512F 100%);
  -webkit-mask:radial-gradient(farthest-side,transparent calc(100% - 7px),#000 calc(100% - 6px)); mask:radial-gradient(farthest-side,transparent calc(100% - 7px),#000 calc(100% - 6px)); animation:spin 1.3s linear infinite;}
.ldr img, .splash img {width:128px; height:128px; border-radius:50%; box-shadow:0 8px 24px rgba(0,0,0,.3); animation:coin 2.4s ease-in-out infinite;}
.ldr .lt {margin-top:22px; font-weight:700; font-size:17px; color:var(--ink);}
.ldr .ls {margin-top:4px; font-size:13px; color:var(--muted);}
.ldr .lt:after {content:""; animation:dots 1.4s steps(4,end) infinite;}
.splash {position:fixed; inset:0; z-index:99999999; display:flex; flex-direction:column; align-items:center; justify-content:center;
  background:radial-gradient(circle at 50% 35%,#16376a 0%,#0a1b36 60%,#060f1f 100%); animation:sout .7s ease 3.3s forwards;}
@keyframes sout {to{opacity:0; visibility:hidden}}
.splash .pct {margin-top:26px; font-size:68px; font-weight:800; line-height:1; color:#fff; counter-reset:num var(--num); animation:cnt 3.1s cubic-bezier(.4,0,.2,1) forwards;}
.splash .pct:after {content:counter(num) "%";}
@keyframes cnt {from{--num:0} to{--num:100}}
.splash .bar {width:300px; height:6px; border-radius:99px; background:rgba(255,255,255,.16); overflow:hidden; margin-top:16px;}
.splash .bf {height:100%; width:0; border-radius:99px; background:linear-gradient(90deg,#F5A800,#C2512F); animation:fill 3.1s cubic-bezier(.4,0,.2,1) forwards;}
@keyframes fill {to{width:100%}}
.splash .st1 {margin-top:18px; font-weight:800; font-size:20px; color:#fff; letter-spacing:1px;}
.splash .st2 {margin-top:4px; font-size:13px; color:#A9C4DE;}
@keyframes spin {to{transform:rotate(360deg)}}
@keyframes coin {0%{transform:rotateY(0)}50%{transform:rotateY(180deg) scale(1.06)}100%{transform:rotateY(360deg)}}
@keyframes bob {0%,100%{transform:translateY(0)}50%{transform:translateY(-10px)}}
@keyframes dots {0%{content:""}25%{content:"."}50%{content:".."}75%{content:"..."}}
[data-testid="stStatusWidget"] {display:none !important;}
</style>
"""
st.markdown(CSS.replace("/*VARS*/", DARK if dark else LIGHT), unsafe_allow_html=True)
sp_img = f'<img src="{LOGO_SRC}">' if logo_b64 else ""
st.markdown('<div class="splash"><div class="stage"><div class="ring"></div>' + sp_img + '</div>'
            '<div class="pct"></div><div class="bar"><div class="bf"></div></div>'
            '<div class="st1">FEEDER-24 Control Room</div><div class="st2">Models aur dashboard load ho rahe hain</div></div>', unsafe_allow_html=True)
st.markdown('<div class="ldr"><div class="stage"><div class="ring"></div>' + sp_img + '</div>'
            '<div class="lt">Working on it</div><div class="ls">Dashboard update ho raha hai</div></div>', unsafe_allow_html=True)

# BGPATCH
from io import BytesIO
@st.cache_data(show_spinner=False)
def _bg(path):
    if not path or not os.path.exists(path): return ""
    from PIL import Image
    im = Image.open(path).convert("RGB"); im.thumbnail((1800, 1800))
    buf = BytesIO(); im.save(buf, "JPEG", quality=74)
    return base64.b64encode(buf.getvalue()).decode()
_b1, _b2 = _bg(GAL), _bg(HERO)
if not _b1: _b1, _b2 = _b2, ""
_layers = ""
if _b1: _layers += f'<div class="bgl b1" style="background-image:url(data:image/jpeg;base64,{_b1})"></div>'
if _b2: _layers += f'<div class="bgl b2" style="background-image:url(data:image/jpeg;base64,{_b2})"></div>'
_solo = "" if _b2 else " solo"
COMMON = """<style>
html,body{background:var(--bg1) !important}
.stApp,[data-testid="stAppViewContainer"],[data-testid="stMain"],[data-testid="stHeader"],[data-testid="stBottom"]{background:transparent !important}
.bgwrap{position:fixed;inset:0;z-index:-1;pointer-events:none;overflow:hidden}
.bgl{position:absolute;inset:-4%;background-size:cover;background-position:center;opacity:0;animation:bgx 30s ease-in-out infinite,kb 30s ease-in-out infinite alternate}
.bgl.b2{animation-delay:-15s,-15s}
.bgwrap.solo .bgl{opacity:1;animation:kb 30s ease-in-out infinite alternate}
@keyframes bgx{0%{opacity:1}40%{opacity:1}50%{opacity:0}90%{opacity:0}100%{opacity:1}}
@keyframes kb{from{transform:scale(1)}to{transform:scale(1.08) translate(-1.2%,-1%)}}
.bgv{position:absolute;inset:0}
.mc,.tw,.gc{backdrop-filter:blur(14px) saturate(1.2);-webkit-backdrop-filter:blur(14px) saturate(1.2)}
[data-testid*="VegaLite"]{background:var(--glass);border:1px solid var(--bd);border-radius:16px;padding:10px;backdrop-filter:blur(14px);-webkit-backdrop-filter:blur(14px)}
section[data-testid="stSidebar"]{backdrop-filter:blur(18px);-webkit-backdrop-filter:blur(18px)}
.ldr{display:none !important}
.ldr2{display:none;position:fixed;inset:0;z-index:999999;flex-direction:column;align-items:center;justify-content:center;background:var(--ovl);backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px);animation:fin .25s ease .15s both}
.stApp:has([data-testid="stStatusWidget"]) .ldr2,.stApp[data-test-script-state="running"] .ldr2{display:flex}
.ldr2 .stg{position:relative;width:200px;height:200px;display:flex;align-items:center;justify-content:center;perspective:700px;animation:bob 2.4s ease-in-out infinite}
.ldr2 .r1{position:absolute;inset:0;border-radius:50%;background:conic-gradient(from 0deg,transparent 0 50%,var(--amber) 90%,var(--sand) 100%);-webkit-mask:radial-gradient(farthest-side,transparent calc(100% - 6px),#000 calc(100% - 5px));mask:radial-gradient(farthest-side,transparent calc(100% - 6px),#000 calc(100% - 5px));animation:spin 1.2s linear infinite}
.ldr2 .r2{position:absolute;inset:16px;border-radius:50%;border:1.5px dashed var(--amber);opacity:.5;animation:spin 7s linear infinite reverse}
.ldr2 .orb{position:absolute;inset:0;animation:spin 2.4s linear infinite}
.ldr2 .orb i{position:absolute;top:-6px;left:50%;width:12px;height:12px;margin-left:-6px;border-radius:50%;background:var(--amber);box-shadow:0 0 16px var(--amber)}
.ldr2 img{width:128px;height:128px;border-radius:50%;object-fit:cover;box-shadow:0 10px 30px rgba(0,0,0,.35);animation:coin 2.2s ease-in-out infinite}
.ldr2 .lt{margin-top:26px;font-weight:700;font-size:18px;color:var(--ink);letter-spacing:.5px}
.ldr2 .lt:after{content:"";animation:dots 1.4s steps(4,end) infinite}
.ldr2 .ls{margin-top:4px;font-size:13px;color:var(--muted)}
"""
LTC = """<style>
:root{--glass:rgba(255,255,255,.70)}
.bgv{background:linear-gradient(180deg,rgba(251,246,236,.50) 0%,rgba(244,234,215,.72) 55%,rgba(244,234,215,.88) 100%)}
.mc,.tw,.gc{background:rgba(255,255,255,.72) !important}
section[data-testid="stSidebar"]{background:rgba(241,229,203,.82) !important}
</style>"""
DKC = """<style>
:root{--blue:#E8C77A;--amber:#D4A24C;--sand:#E58B66;--bg1:#0A0B0E;--bg2:#0E1014;--card:#15181D;--card2:#1B1E24;--ink:#F2EFE8;--muted:#9A9AA2;--bd:rgba(255,255,255,.09);--side:#0A0B0E;--sidebd:rgba(255,255,255,.07);--h1:#15171C;--h2:#1D2027;--b1:#C99A3E;--b2:#E8C77A;--th:#1D2027;--shadow:rgba(0,0,0,.55);--ovl:rgba(8,9,12,.88);--shed:#D4A24C;--shedink:#0A0B0E;--glow:rgba(212,162,76,.20);--ok:#5BC48A;--hov:rgba(255,255,255,.07);--ho1:rgba(8,9,12,.92);--ho2:rgba(20,22,27,.70);--glass:rgba(21,24,29,.62)}
.bgv{background:linear-gradient(180deg,rgba(8,9,12,.60) 0%,rgba(8,9,12,.80) 50%,rgba(6,7,9,.93) 100%)}
.mc,.tw,.gc{background:rgba(21,24,29,.62) !important}
.mc{border-left:3px solid var(--amber)}
.mi{background:rgba(212,162,76,.12)}
section[data-testid="stSidebar"]{background:rgba(10,11,14,.80) !important}
.hero{background:linear-gradient(135deg,rgba(20,22,27,.92),rgba(30,33,41,.88) 60%,rgba(20,22,27,.92));animation:none;border:1px solid rgba(212,162,76,.28)}
.hero:after{height:2px;background:linear-gradient(90deg,transparent,#D4A24C,transparent)}
.hero h1 span,.team .tn,.urdu{color:#E8C77A}
.tag{color:#E8C77A;border-color:rgba(232,199,122,.40);background:rgba(212,162,76,.08)}
.chip{background:rgba(255,255,255,.06);border-color:rgba(255,255,255,.14)}
.chip:hover{background:rgba(212,162,76,.18);border-color:#D4A24C}
.stButton>button,.stDownloadButton>button{background:linear-gradient(135deg,#C99A3E,#E8C77A) !important;color:#14100A !important}
.stButton>button p,.stDownloadButton>button p{color:#14100A !important}
.stTabs [data-baseweb="tab"]{background:rgba(21,24,29,.60) !important}
.stTabs [aria-selected="true"]{background:linear-gradient(135deg,#C99A3E,#E8C77A) !important;border-color:#D4A24C !important}
.stTabs [aria-selected="true"],.stTabs [aria-selected="true"] p,.stTabs [aria-selected="true"] div{color:#14100A !important}
.tbl th{background:#1D2027;color:#E8C77A}
.splash{background:radial-gradient(circle at 50% 35%,#1c1912 0%,#0b0c0f 60%,#050506 100%) !important}
.splash .bf{background:linear-gradient(90deg,#B8892F,#E8C77A)}
</style>"""
st.markdown(COMMON + "</style>" + (DKC if dark else LTC), unsafe_allow_html=True)
st.markdown(f'<div class="bgwrap{_solo}">{_layers}<div class="bgv"></div></div>', unsafe_allow_html=True)
if st.session_state.get("booted"): st.markdown('<div class="ldr2"><div class="stg"><div class="r1"></div><div class="r2"></div><div class="orb"><i></i></div><img src="' + LOGO_SRC + '"></div>'
            '<div class="lt">Running AI models</div><div class="ls">Forecast, trip risk aur shedding plan ban raha hai</div></div>', unsafe_allow_html=True)

# SBPATCH
_SBBG = ("linear-gradient(180deg,#15171C 0%,#0E1014 60%,#090A0D 100%)" if dark else "linear-gradient(180deg,#0F3866 0%,#0A2547 55%,#071A33 100%)")
_SBLN = "rgba(212,162,76,.28)" if dark else "rgba(255,255,255,.10)"
st.markdown("""<style>
body section[data-testid="stSidebar"]{background:__BG__ !important;border-right:1px solid __LN__;box-shadow:6px 0 28px rgba(0,0,0,.18)}
body section[data-testid="stSidebar"] > div{background:transparent !important}
body section[data-testid="stSidebar"] [data-testid="stSidebarUserContent"]{padding-top:.6rem}
section[data-testid="stSidebar"] p,section[data-testid="stSidebar"] label,section[data-testid="stSidebar"] span,section[data-testid="stSidebar"] [data-testid="stWidgetLabel"] p,section[data-testid="stSidebar"] [data-testid="stToggle"] p{color:#EAF0F8 !important}
section[data-testid="stSidebar"] [data-testid="stCaptionContainer"],section[data-testid="stSidebar"] [data-testid="stCaptionContainer"] p{color:#A9B8CC !important;font-size:12.5px}
section[data-testid="stSidebar"] [data-testid="stCaptionContainer"] strong{color:#F5C65A !important}
section[data-testid="stSidebar"] .brand{color:#fff !important;font-size:21px;line-height:1.2;letter-spacing:.4px}
section[data-testid="stSidebar"] .brand span{color:#F5B72A !important}
section[data-testid="stSidebar"] .slogo{border:3px solid rgba(255,255,255,.92);width:96px;height:96px}
section[data-testid="stSidebar"] hr{border-color:rgba(255,255,255,.12) !important;margin:14px 0}
section[data-testid="stSidebar"] .sh{font-size:11.5px;font-weight:700;letter-spacing:1.6px;text-transform:uppercase;color:#C9D6E8 !important;margin:4px 0 10px}
section[data-testid="stSidebar"] .sh .ic{color:#F5B72A}
section[data-testid="stSidebar"] [data-testid="stToggle"]{background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.10);border-radius:10px;padding:8px 12px;margin-bottom:8px;transition:.25s}
section[data-testid="stSidebar"] [data-testid="stToggle"]:hover{background:rgba(255,255,255,.10);border-color:rgba(245,183,42,.55)}
section[data-testid="stSidebar"] .stTextInput input{background:rgba(255,255,255,.08) !important;color:#fff !important;border:1px solid rgba(255,255,255,.18) !important}
section[data-testid="stSidebar"] [data-testid="stTextInput"] div[data-baseweb="input"],section[data-testid="stSidebar"] [data-testid="stTextInput"] div[data-baseweb="base-input"]{background:rgba(255,255,255,.08) !important;border-color:rgba(255,255,255,.18) !important}
section[data-testid="stSidebar"] .stButton>button{background:linear-gradient(135deg,#F5A800,#FFCE5C) !important;color:#10243F !important;font-weight:700;border-radius:12px;box-shadow:0 6px 18px rgba(0,0,0,.28)}
section[data-testid="stSidebar"] .stButton>button p{color:#10243F !important;font-weight:700}
section[data-testid="stSidebar"] .stButton>button:hover{transform:translateY(-2px);box-shadow:0 10px 24px rgba(245,168,0,.35)}
[data-testid="stSidebarCollapseButton"] *,[data-testid="stSidebarHeader"] button *{color:#fff !important;fill:#fff !important}
</style>""".replace("__BG__", _SBBG).replace("__LN__", _SBLN), unsafe_allow_html=True)

# FIXPATCH
_inp = "#1B1F27" if dark else "#0A2142"
st.markdown("""<style>
section[data-testid="stSidebar"] [data-baseweb="input"],section[data-testid="stSidebar"] [data-baseweb="base-input"],section[data-testid="stSidebar"] .stTextInput input{background:__INP__ !important;color:#FFFFFF !important;-webkit-text-fill-color:#FFFFFF !important;font-size:14px !important;font-weight:600 !important;opacity:1 !important}
section[data-testid="stSidebar"] [data-baseweb="input"]{border:1px solid rgba(245,183,42,.55) !important;border-radius:10px !important}
section[data-testid="stSidebar"] .stTextInput input::placeholder{color:#C9D6E8 !important;-webkit-text-fill-color:#C9D6E8 !important}
</style>""".replace("__INP__", _inp), unsafe_allow_html=True)

st.session_state["booted"] = True  # BOOTPATCH
# SLIDEPATCH
import glob
from io import BytesIO
@st.cache_data(show_spinner=False)
def _bg2(path):
    from PIL import Image
    im = Image.open(path).convert("RGB"); im.thumbnail((1400, 1400))
    buf = BytesIO(); im.save(buf, "JPEG", quality=70)
    return base64.b64encode(buf.getvalue()).decode()
_paths = sorted(glob.glob(os.path.join(HERE, "gallery", "*.jpg")))
for _x in [os.path.join(HERE, "gallery.jpg"), os.path.join(HERE, "hero.jpg")]:
    if os.path.exists(_x): _paths.append(_x)
_imgs = [_bg2(_x) for _x in _paths]
if _imgs:
    _N, _D = len(_imgs), 6                      # _D = har pic ke second
    _T = _N * _D
    _vis = 100 / _N
    _lay = "".join(
        f'<div class="bgs" style="background-image:url(data:image/jpeg;base64,{b});animation-delay:{i*_D}s,{i*_D}s"></div>'
        for i, b in enumerate(_imgs))
    _ov = ("linear-gradient(180deg,rgba(8,9,12,.60) 0%,rgba(8,9,12,.80) 50%,rgba(6,7,9,.93) 100%)" if dark else
           "linear-gradient(180deg,rgba(251,246,236,.50) 0%,rgba(244,234,215,.72) 55%,rgba(244,234,215,.88) 100%)")
    st.markdown(f"""<style>
.bgwrap{{display:none !important}}
.bgshow{{position:fixed;inset:0;z-index:-1;pointer-events:none;overflow:hidden}}
.bgs{{position:absolute;inset:-4%;background-size:cover;background-position:center;opacity:0;
  animation:slidex {_T}s linear infinite, kbx {_T}s ease-in-out infinite alternate}}
.bgov{{position:absolute;inset:0;background:{_ov}}}
@keyframes slidex{{0%{{opacity:0}}5%{{opacity:1}}{_vis:.2f}%{{opacity:1}}{_vis+5:.2f}%{{opacity:0}}100%{{opacity:0}}}}
@keyframes kbx{{from{{transform:scale(1)}}to{{transform:scale(1.09) translate(-1.2%,-1%)}}}}
</style><div class="bgshow">{_lay}<div class="bgov"></div></div>""", unsafe_allow_html=True)

# RESPPATCH
st.markdown("""<style>
@media (max-width:900px){
 .block-container{padding:.6rem .9rem !important}
 .strip{grid-template-columns:1fr}
}
@media (max-width:768px){
 .hero{flex-direction:column;text-align:center;padding:22px 16px;gap:14px}
 .hlogo{width:84px;height:84px}
 .hero h1{font-size:28px}
 .urdu{text-align:center;font-size:18px}
 .hero p{font-size:13.5px}
 .team{justify-content:center}
 .tag{font-size:10px;letter-spacing:1px}
 .mv{font-size:24px}.mc{padding:12px 14px}
 .gal{grid-template-columns:1fr}.gc .im{height:200px}
 .stTabs [data-baseweb="tab-list"]{overflow-x:auto;flex-wrap:nowrap}
 .stTabs [data-baseweb="tab"]{padding:8px 14px !important;font-size:13px;white-space:nowrap}
 .tbl{font-size:11px}.tbl td,.tbl th{padding:5px 6px}
 .splash .pct{font-size:48px}.splash .bar{width:220px}
 .mc,.tw,.gc,[data-testid*="VegaLite"],section[data-testid="stSidebar"]{backdrop-filter:none !important;-webkit-backdrop-filter:none !important}
}
</style>""", unsafe_allow_html=True)

# MOBPATCH
st.markdown("""<style>
@media (max-width:768px){
 /* sidebar default band, kholne par overlay ban kar upar aaye */
 section[data-testid="stSidebar"]{min-width:0 !important}
 /* metric cards 2x2 */
 [data-testid="stHorizontalBlock"]{flex-wrap:wrap !important;gap:.6rem !important}
 [data-testid="stHorizontalBlock"] > [data-testid="stColumn"],
 [data-testid="stHorizontalBlock"] > div[data-testid="column"]{
   flex:1 1 calc(50% - .6rem) !important;min-width:calc(50% - .6rem) !important;width:auto !important}
 .mc{flex-direction:column;align-items:flex-start;gap:8px;padding:12px}
 .mi{width:36px;height:36px}
 .ml{font-size:12px}
 .mv{font-size:22px}
 /* chart wapas dikhao */
 [data-testid="stVegaLiteChart"],[data-testid*="VegaLite"],[data-testid="stArrowVegaLiteChart"]{
   background:var(--card) !important;border:1px solid var(--bd);border-radius:12px;padding:6px;
   min-height:300px;width:100% !important;overflow-x:auto;backdrop-filter:none !important}
 [data-testid*="VegaLite"] canvas,[data-testid*="VegaLite"] svg{max-width:100% !important}
 .hero h1{font-size:24px}
}
</style>""", unsafe_allow_html=True)

logo_tag = f'<img class="hlogo" src="{LOGO_SRC}">' if logo_b64 else ""
hero_cls, hero_style = "hero", ""
if herop and hero_b64:
    hero_cls = "hero photo"
    hero_style = (f'style="background-image:linear-gradient(105deg,var(--ho1),var(--ho2)),'
                  f'url(data:image/jpeg;base64,{hero_b64});"')
st.markdown(f"""
<div class="{hero_cls}" {hero_style}>{logo_tag}
  <div>
    <div class="tag">TECHNOVERSE 5.0 · MACHINE LEARNING</div>
    <h1>FEEDER-24 <span>Control Room</span></h1>
    <div class="urdu">روشن لاہور، ہر گھر کے لیے</div>
    <p>Lahore ke har ghar, bazaar aur factory tak bijli pohanchane ke liye: next-day <b>demand forecast</b>,
    <b>trip-risk</b> aur <b>fair load-shedding plan</b> (40 feeders, 5 grid stations).</p>
    <div class="team"><span class="tn">TEAM · THE AI DUO</span>
      <span class="chip">Abdullah Javid</span><span class="chip">Arhum Amir</span><span class="chip">Hussain Haider</span></div>
  </div>
</div>""", unsafe_allow_html=True)

strip = ""
if gal_b64:
    strip += (f'<div class="sc"><img src="data:image/jpeg;base64,{gal_b64}"><div class="scp"><b>Grid station</b>'
              '<span>Transformers aur transmission towers</span></div></div>')
if hero_b64:
    strip += (f'<div class="sc"><img src="data:image/jpeg;base64,{hero_b64}"><div class="scp"><b>Transmission lines</b>'
              '<span>Shehar tak bijli ka rasta</span></div></div>')
if False and strip:
    st.markdown(f'<div class="strip">{strip}</div>', unsafe_allow_html=True)

out = os.path.join(HERE, "app_outputs")
if run:
    r = subprocess.run([sys.executable, os.path.join(HERE, "predict.py"), "--data", data, "--out", out],
                       capture_output=True, text=True)
    if r.returncode: st.error(r.stderr[-1500:])
    else: st.success("Models ran successfully. Forecast, trip risk and shedding plan are ready.")

if not os.path.exists(f"{out}/report_data.csv"):
    st.info("Sidebar mein data folder dein aur **Run AI Models** dabayein."); st.stop()

R = pd.read_csv(f"{out}/report_data.csv", parse_dates=["date"])
A = pd.read_csv(f"{out}/submission_a.csv")
ra = pd.read_csv(os.path.join(data, "test", "task_a_rows.csv"), parse_dates=["date"]).merge(A, on="row_id")
sup_all = pd.read_csv(os.path.join(data, "test", "station_supply.csv"), parse_dates=["date"])

st.markdown(f'<div class="sec">{ic("target",22)} Select <span>scenario</span></div>', unsafe_allow_html=True)
c1, c2, c3 = st.columns(3)
w = c1.selectbox("Window", sorted(R.window_id.unique()))
d = c2.selectbox("Day", sorted(R[R.window_id == w].date.dt.date.unique()))
s = c3.selectbox("Grid station", sorted(R.grid_station.unique()))

g = R[(R.window_id == w) & (R.date.dt.date == d) & (R.grid_station == s)]
sup = sup_all[(sup_all.window_id == w) & (sup_all.date.dt.date == d) & (sup_all.grid_station == s)].set_index("hour").available_mw
tot = g.groupby("hour").demand_mw.sum()
a = ra[(ra.window_id == w) & (ra.date.dt.date == d) & (ra.feeder_id.isin(g.feeder_id.unique()))]

def card(col, i, label, val, unit=""):
    col.markdown(f'<div class="mc"><div class="mi">{ic(i,22)}</div><div><div class="ml">{label}</div>'
                 f'<div class="mv">{val}<small>{unit}</small></div></div></div>', unsafe_allow_html=True)
m1, m2, m3, m4 = st.columns(4)
card(m1, "zap", "Peak forecast demand", f"{tot.max():.1f}", "MW")
card(m2, "clock", "Hours short of supply", int((tot > sup.reindex(tot.index)).sum()), "h")
card(m3, "power", "Feeder-hours shed", int(g.shed.sum()))
card(m4, "alert", "High-risk trip blocks", int((a.trip_flag == 1).sum()))
st.write("")

def show(styler):
    html = styler.set_table_attributes('class="tbl"').to_html().replace("\n", "")
    st.markdown('<div class="tw">' + html + '</div>', unsafe_allow_html=True)
def smap(sty, fn): return (sty.map if hasattr(sty, "map") else sty.applymap)(fn)

t1, t2, t3, t4, t5 = st.tabs(["Forecast", "Shedding plan", "Trip risk", "Gallery", "Downloads"])
with t1:
    st.markdown(f'<div class="sec">{ic("trend",22)} {s} · demand vs <span>available power</span></div>', unsafe_allow_html=True)
    cd, cs = ("#E8C77A", "#6FC3B2") if dark else ("#C2512F", "#1565A8")
    mu, ink, grid = ("#9A9AA2", "#F2EFE8", "#2A2D34") if dark else ("#6B7A90", "#1B2A41", "#EADFC8")
    df = pd.DataFrame({"Hour": tot.index, "Forecast demand": tot.values,
                       "Available power": sup.reindex(tot.index).values}).melt("Hour", var_name="Series", value_name="MW")
    ch = (alt.Chart(df).mark_line(strokeWidth=3, point=alt.OverlayMarkDef(size=45)).encode(
            x=alt.X("Hour:Q", scale=alt.Scale(domain=[0, 23]), axis=alt.Axis(tickMinStep=1, title="Hour of day")),
            y=alt.Y("MW:Q", title="MW"),
            color=alt.Color("Series:N", scale=alt.Scale(domain=["Forecast demand", "Available power"], range=[cd, cs]),
                            legend=alt.Legend(orient="bottom", title=None)),
            tooltip=["Hour", "Series", alt.Tooltip("MW:Q", format=".1f")])
          .properties(height=380).configure(background="transparent")
          .configure_axis(labelColor=mu, titleColor=mu, gridColor=grid, domainColor=grid)
          .configure_legend(labelColor=ink).configure_view(strokeWidth=0))
    st.altair_chart(ch, use_container_width=True, theme=None)
    st.markdown('<div class="note">Jahan demand line supply se upar jaye, wahan shedding zaroori hai.</div>', unsafe_allow_html=True)
with t2:
    st.markdown(f'<div class="sec">{ic("power",22)} Fair <span>shedding plan</span> (1 = feeder off)</div>', unsafe_allow_html=True)
    sh = g.pivot(index="feeder_id", columns="hour", values="shed").rename_axis(None, axis=1).rename_axis(None, axis=0)
    show(smap(sh.style, lambda v: "background:var(--shed);color:var(--shedink);font-weight:700" if v == 1 else "color:var(--muted)"))
    st.markdown('<div class="note">Critical feeders (hospital jaise) kabhi shed nahi hotay. Max 2 ghantay lagatar, 6 ghantay daily.</div>', unsafe_allow_html=True)
with t3:
    st.markdown(f'<div class="sec">{ic("alert",22)} Trip <span>probability</span> by feeder and block</div>', unsafe_allow_html=True)
    st.caption("Blocks: 0 = 00-06, 1 = 06-12, 2 = 12-18, 3 = 18-24")
    tp = a.pivot(index="feeder_id", columns="block", values="trip_prob").round(3).rename_axis(None, axis=1).rename_axis(None, axis=0)
    tc = "240,138,99" if dark else "194,81,47"
    def shade(v):
        al = min(1, max(0, v / 0.6))
        return f"background:rgba({tc},{al*0.85:.2f});color:{'#fff' if al > 0.45 else 'var(--ink)'};font-weight:600"
    show(smap(tp.style, shade).format("{:.3f}"))
with t4:
    st.markdown(f'<div class="sec">{ic("img",22)} Power <span>network</span> gallery</div>', unsafe_allow_html=True)
    cards = ""
    if gal_b64:
        cards += (f'<div class="gc"><div class="im"><img src="data:image/jpeg;base64,{gal_b64}"></div>'
                  '<div class="cp">Grid station<small>Transformers aur transmission towers</small></div></div>')
    if hero_b64:
        cards += (f'<div class="gc"><div class="im"><img src="data:image/jpeg;base64,{hero_b64}"></div>'
                  '<div class="cp">Transmission lines<small>Shehar tak bijli ka rasta</small></div></div>')
    import glob
    _caps = ["Grid substation", "Switchgear and equipment", "Right-of-way site", "Towers at sunset", "Linemen at work"]
    for _i, _fp in enumerate(sorted(glob.glob(os.path.join(HERE, "gallery", "*.jpg")))):
        _c = _caps[_i] if _i < len(_caps) else "Power network"
        cards += (f'<div class="gc"><div class="im"><img src="data:image/jpeg;base64,{_bg(_fp)}"></div>'
                  f'<div class="cp">{_c}<small>LESCO power network</small></div></div>')
    if cards: st.markdown(f'<div class="gal">{cards}</div>', unsafe_allow_html=True)
    else: st.info("Pics nahi mili. Upload cell chalao.")
with t5:
    st.markdown(f'<div class="sec">{ic("dl",22)} Submission <span>files</span></div>', unsafe_allow_html=True)
    cols = st.columns(3)
    for col, x, n in zip(cols, "abc", ["Trip risk", "Demand forecast", "Shedding plan"]):
        with open(f"{out}/submission_{x}.csv", "rb") as fh:
            col.download_button(f"submission_{x}.csv ({n})", fh, f"submission_{x}.csv", use_container_width=True)

st.markdown('<div class="foot">Built by <b>The AI Duo</b> · Abdullah Javid · Arhum Amir · Hussain Haider · Technoverse 5.0 · CUI Lahore<br>'
            'Hackathon prototype. LESCO logo belongs to LESCO; this is not an official LESCO product. Images for demo purposes only.</div>', unsafe_allow_html=True)
