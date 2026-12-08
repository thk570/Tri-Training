import json

WEEKS = json.load(open("plan_data.json"))

NUTRITION = [
    {"name": "Rice Energy Bars", "recipe": "2 cups cooked white rice (~400g), 3 tbsp honey (~60g), 1/4 tsp salt, optional banana", "use": "During rides, pre-run", "pros": "Highly digestible, compact", "cons": "Prep needed", "carbs": "~22g per bar (makes 4)"},
    {"name": "Banana Oat Balls", "recipe": "2 bananas (~240g), 1 cup oats (~80g), 1 tbsp honey, salt", "use": "Pre-training", "pros": "Balanced energy", "cons": "Can bloat", "carbs": "~25g per ball (makes ~4)"},
    {"name": "Salted Potatoes", "recipe": "300g potatoes, 1/2 tsp salt", "use": "Long rides", "pros": "Sustained carbs", "cons": "Bulky", "carbs": "~50g per portion"},
    {"name": "Jam Sandwich", "recipe": "2 slices white bread (~70g), 2 tbsp jam (~40g)", "use": "Bike fuel", "pros": "Cheap", "cons": "Low nutrients", "carbs": "~45g per sandwich"},
    {"name": "Quick Honey Gel", "recipe": "1 tbsp honey, salt, water", "use": "Quick energy", "pros": "Fast", "cons": "Short lasting", "carbs": "~17g per serving"},
    {"name": "Rice Water Drink", "recipe": "500ml rice water, 1 tbsp honey", "use": "Sensitive gut", "pros": "Very gentle", "cons": "Low density", "carbs": "~15-20g per bottle"},
    {"name": "Mixed Carb Drink", "recipe": "500ml water, 1 tbsp sugar, 1 tbsp honey, salt", "use": "Hard sessions", "pros": "High delivery", "cons": "GI risk", "carbs": "~30-32g per bottle"},
    {"name": "Honey Drink", "recipe": "500ml water, 1 tbsp honey, salt, lemon", "use": "General", "pros": "Fast absorption", "cons": "Lower carbs", "carbs": "~17g per bottle"},
    {"name": "Isotonic Mix", "recipe": "500ml water, 25g sugar/honey, salt", "use": "Long sessions", "pros": "Balanced fuel", "cons": "Needs correct mix", "carbs": "~25g per bottle"},
    {"name": "Diluted Juice", "recipe": "200ml juice, 300ml water, salt", "use": "Mid sessions", "pros": "Good absorption", "cons": "Acidic", "carbs": "~18-22g per bottle"},
]

DAY_ORDER = ["Mon", "Tue_am", "Tue_pm", "Tue_eve", "Wed", "Thu_lunch", "Thu_eve", "Fri", "Sat", "Sat_eve", "Sun", "Sun_eve"]
DAY_LABELS = {
    "Mon": ("Mon", "Lunch"), "Tue_am": ("Tue", "AM"), "Tue_pm": ("Tue", "PM"), "Tue_eve": ("Tue", "Evening"),
    "Wed": ("Wed", "Lunch"), "Thu_lunch": ("Thu", "Lunch"), "Thu_eve": ("Thu", "Evening"),
    "Fri": ("Fri", "Lunch"), "Sat": ("Sat", "Morning"), "Sat_eve": ("Sat", "Evening"),
    "Sun": ("Sun", "Day"), "Sun_eve": ("Sun", "Evening"),
}

PHASE_NAMES = {1: "Foundation", 2: "Build", 3: "Specific / Peak", 4: "Half-Marathon Focus"}
PHASE_WEEKS = {1: (1,4), 2: (5,8), 3: (9,12), 4: (13,16)}

payload = {
    "weeks": WEEKS,
    "dayOrder": DAY_ORDER,
    "dayLabels": DAY_LABELS,
    "phaseNames": PHASE_NAMES,
    "phaseWeeks": PHASE_WEEKS,
    "nutrition": NUTRITION,
}

DATA_JSON = json.dumps(payload)

# Supabase project this build syncs through. The anon key is meant to be
# public — it's safe to ship in client-side code — access is controlled by
# the row-level security policy on the training_state table, not by keeping
# this key secret. Never put the service_role key here.
SUPABASE_URL = "https://wdbmghwhgpgsvqgryywn.supabase.co"
SUPABASE_ANON_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6IndkYm1naHdoZ3Bnc3ZxZ3J5eXduIiwicm9sZSI6ImFub24iLCJpYXQiOjE3ODk1NTg2MDEsImV4cCI6MjEwNTEzNDYwMX0.VSRz8mKzRbsEuttSwF5br_oq5kl2hHiYL2qg7ZoZ8oE"

html = r"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Tri &amp; Half Rotation</title>
<script src="https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2"></script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Big+Shoulders+Display:wght@600;700;800&family=Source+Sans+3:ital,wght@0,400;0,500;0,600;0,700;1,400&family=IBM+Plex+Mono:wght@500;600&display=swap" rel="stylesheet">
<style>
:root{
  --bg:#EEF1EC; --surface:#FFFFFF; --surface-2:#E3E8E0; --raised:#FFFFFF;
  --ink:#1C2420; --ink-dim:#5B655D; --ink-faint:#8A9189;
  --line:#D2D9CE; --line-strong:#B7C0B1;
  --accent:#0E7C86; --accent-ink:#FFFFFF; --accent-soft:#DCEEEF;
  --run:#C24E23; --run-soft:#F6E2D8;
  --bike:#B07A0C; --bike-soft:#F3E6C9;
  --swim:#0E7C86; --swim-soft:#D9EDEE;
  --sc:#6B4E9E; --sc-soft:#E7E0F4;
  --brick:#2F5AA0; --brick-soft:#DEE6F4;
  --rest:#8A9189; --rest-soft:#E7EAE4;
  --race:#B0281F; --race-soft:#F6DAD6;
  --shadow: 0 1px 2px rgba(28,36,32,.06), 0 8px 24px -12px rgba(28,36,32,.18);
}
@media (prefers-color-scheme: dark){
  :root:not([data-theme="light"]){
    --bg:#131917; --surface:#1B2320; --surface-2:#222B27; --raised:#1F2926;
    --ink:#ECEFEA; --ink-dim:#9FAB9F; --ink-faint:#6E7A70;
    --line:#2B3531; --line-strong:#3A4640;
    --accent:#49CBD6; --accent-ink:#0B1614; --accent-soft:#1B3A3C;
    --run:#EC8759; --run-soft:#3A2A20;
    --bike:#E4B94E; --bike-soft:#3A3018;
    --swim:#49CBD6; --swim-soft:#173537;
    --sc:#B39AF0; --sc-soft:#2E2647;
    --brick:#7FA3E6; --brick-soft:#1E2A3E;
    --rest:#8A9891; --rest-soft:#232B27;
    --race:#F0776A; --race-soft:#3C201C;
    --shadow: 0 1px 2px rgba(0,0,0,.3), 0 12px 28px -14px rgba(0,0,0,.55);
  }
}
:root[data-theme="dark"]{
  --bg:#131917; --surface:#1B2320; --surface-2:#222B27; --raised:#1F2926;
  --ink:#ECEFEA; --ink-dim:#9FAB9F; --ink-faint:#6E7A70;
  --line:#2B3531; --line-strong:#3A4640;
  --accent:#49CBD6; --accent-ink:#0B1614; --accent-soft:#1B3A3C;
  --run:#EC8759; --run-soft:#3A2A20;
  --bike:#E4B94E; --bike-soft:#3A3018;
  --swim:#49CBD6; --swim-soft:#173537;
  --sc:#B39AF0; --sc-soft:#2E2647;
  --brick:#7FA3E6; --brick-soft:#1E2A3E;
  --rest:#8A9891; --rest-soft:#232B27;
  --race:#F0776A; --race-soft:#3C201C;
  --shadow: 0 1px 2px rgba(0,0,0,.3), 0 12px 28px -14px rgba(0,0,0,.55);
}
html{ -webkit-text-size-adjust:100%; text-size-adjust:100%; }
*{box-sizing:border-box;}
body{
  margin:0; background:var(--bg); color:var(--ink);
  font-family:"Source Sans 3",-apple-system,BlinkMacSystemFont,sans-serif;
  -webkit-font-smoothing:antialiased;
}
h1,h2,h3,.display{ font-family:"Big Shoulders Display",system-ui,sans-serif; font-weight:800; letter-spacing:.01em; text-wrap:balance; }
.mono{ font-family:"IBM Plex Mono", ui-monospace, monospace; font-variant-numeric:tabular-nums; }
a{color:inherit;}
button{font:inherit;}

.wrap{ max-width:760px; margin:0 auto; padding:0 18px 64px; }

/* Top bar */
.topbar{
  position:sticky; top:0; z-index:20; background:var(--bg);
  border-bottom:1px solid var(--line);
  padding-top: max(14px, env(safe-area-inset-top));
}
.topbar-inner{ max-width:760px; margin:0 auto; padding:0 18px 12px; display:flex; align-items:baseline; justify-content:space-between; gap:10px; flex-wrap:wrap; }
.brand{ display:flex; flex-direction:column; gap:1px; }
.brand .kicker{ font-size:11px; letter-spacing:.12em; text-transform:uppercase; color:var(--ink-faint); font-weight:600; }
.brand h1{ margin:0; font-size:26px; line-height:1; color:var(--ink); }
.tabs{ display:flex; gap:4px; background:var(--surface-2); padding:3px; border-radius:10px; flex-wrap:wrap; }
.tab-btn{ border:none; background:transparent; color:var(--ink-dim); padding:7px 12px; border-radius:8px; font-weight:600; font-size:13px; cursor:pointer; }
.tab-btn.active{ background:var(--surface); color:var(--ink); box-shadow:var(--shadow); }
.tab-btn:focus-visible{ outline:2px solid var(--accent); outline-offset:2px; }

/* Week rail */
.rail-section{ padding:14px 0 4px; }
.rail{ display:flex; gap:7px; overflow-x:auto; padding:2px 0 10px; scrollbar-width:thin; }
.rail::-webkit-scrollbar{ height:5px; }
.rail::-webkit-scrollbar-thumb{ background:var(--line-strong); border-radius:4px; }
.pill{
  flex:0 0 auto; width:46px; height:52px; border-radius:12px; border:1px solid var(--line);
  background:var(--surface); display:flex; flex-direction:column; align-items:center; justify-content:center;
  cursor:pointer; gap:2px; position:relative;
}
.pill .pn{ font-family:"Big Shoulders Display"; font-weight:800; font-size:19px; line-height:1; }
.pill .pl{ font-size:9px; text-transform:uppercase; letter-spacing:.06em; color:var(--ink-faint); font-weight:600; }
.pill.active{ background:var(--accent); border-color:var(--accent); }
.pill.active .pn, .pill.active .pl{ color:var(--accent-ink); }
.pill.race::after{ content:"🏁"; position:absolute; top:-7px; right:-4px; font-size:12px; }
.pill:focus-visible{ outline:2px solid var(--accent); outline-offset:2px; }
.phase-strip{ display:flex; gap:6px; margin-top:2px; }
.phase-chip{ flex:1; text-align:center; font-size:10px; padding:5px 4px; border-radius:7px; font-weight:600; letter-spacing:.02em; color:var(--ink-faint); background:var(--surface-2); }
.phase-chip.on{ color:var(--accent-ink); }

/* Week header */
.week-head{ padding:18px 0 6px; }
.week-head .wk-phase{ font-size:11px; text-transform:uppercase; letter-spacing:.1em; color:var(--accent); font-weight:700; }
.week-head h2{ margin:2px 0 2px; font-size:30px; }
.week-head .wk-dates{ font-size:12.5px; color:var(--ink-faint); margin-bottom:8px; }
.week-head p{ margin:0 0 12px; color:var(--ink-dim); font-size:14.5px; line-height:1.5; max-width:60ch; }
.progress-row{ display:flex; align-items:center; gap:10px; margin-bottom:4px; }
.progress-track{ flex:1; height:7px; border-radius:5px; background:var(--surface-2); overflow:hidden; }
.progress-fill{ height:100%; background:var(--accent); border-radius:5px; transition:width .25s ease; }
.progress-label{ font-size:12px; color:var(--ink-dim); white-space:nowrap; }

/* Day cards */
.day-list{ display:flex; flex-direction:column; gap:10px; margin-top:14px; }
.day-card{
  display:flex; gap:12px; background:var(--surface); border:1px solid var(--line); border-radius:14px;
  padding:13px 14px; box-shadow:var(--shadow); position:relative; overflow:hidden;
}
.day-card::before{ content:""; position:absolute; left:0; top:0; bottom:0; width:4px; background:var(--bar-color,var(--ink-faint)); }
.day-card.done, .day-card.skipped{ opacity:.62; }
.day-card.optional{ border-style:dashed; box-shadow:none; }
.day-meta{ flex:0 0 54px; display:flex; flex-direction:column; align-items:flex-start; gap:2px; padding-left:6px; }
.day-meta .dname{ font-family:"Big Shoulders Display"; font-weight:700; font-size:16px; line-height:1.1; }
.day-meta .dwhen{ font-size:10px; color:var(--ink-faint); text-transform:uppercase; letter-spacing:.05em; }
.day-body{ flex:1; min-width:0; padding-left:6px; }
.day-toprow{ display:flex; align-items:flex-start; justify-content:space-between; gap:10px; }
.badge{ display:inline-flex; align-items:center; gap:5px; font-size:10.5px; font-weight:700; text-transform:uppercase; letter-spacing:.05em; padding:3px 8px; border-radius:99px; color:var(--badge-fg); background:var(--badge-bg); margin-bottom:5px; }
.day-title{ margin:0 0 4px; font-size:16.5px; font-weight:700; line-height:1.3; overflow-wrap:anywhere; }
.day-title.race{ color:var(--race); }
.day-body > .day-detail{ margin-top:2px; }
.day-detail{ margin:0; font-size:14px; color:var(--ink-dim); line-height:1.5; overflow-wrap:anywhere; }
.day-dur{ font-size:12px; color:var(--ink-faint); flex:0 0 auto; max-width:92px; text-align:right; line-height:1.3; padding-top:1px; font-family:inherit; text-wrap:balance; }

/* Session structure table */
/* The table sits full-width under the card's header row (not beside the
   duration/tick column) and every cell wraps, so nothing is clipped. One
   font size / line height everywhere; the stacked layout below takes over
   on phones. */
.session-table{ width:100%; margin-top:10px; border-collapse:collapse; font-size:13px; line-height:1.45; }
table.session-table.mono{ font-family:inherit; font-variant-numeric:tabular-nums; }
.session-table th{ text-align:left; font-size:10px; text-transform:uppercase; letter-spacing:.05em; color:var(--ink-faint); font-weight:700; padding:0 10px 5px 0; border-bottom:1px solid var(--line); }
.session-table td{ padding:6px 10px 6px 0; vertical-align:top; color:var(--ink-dim); border-bottom:1px solid var(--line); white-space:normal; overflow-wrap:anywhere; }
.session-table tr:last-child td{ border-bottom:none; }
.session-table td:first-child, .session-table th:first-child{ color:var(--ink); font-weight:600; }
.session-table td:nth-child(2){ color:var(--ink); font-weight:600; }
@media (max-width:560px){
  .day-body .rpe-row{ flex-direction:column; align-items:flex-start; gap:5px; }
  .day-body .rpe-pills{ display:grid; grid-template-columns:repeat(10,1fr); gap:3px; width:100%; }
  .day-body .rpe-pill{ width:100%; height:28px; font-size:11px; }
  .session-table thead{ display:none; }
  .session-table, .session-table tbody{ display:block; }
  .session-table tr{ display:block; padding:8px 0; border-bottom:1px solid var(--line); }
  .session-table tr:last-child{ border-bottom:none; padding-bottom:0; }
  .session-table td{ display:block; padding:0; border:none; }
  .session-table td + td{ margin-top:1px; }
  .session-table td.empty{ display:none; }
  .session-table td:nth-child(1){ color:var(--ink); font-weight:700; }
  .session-table td:nth-child(3)::before, .session-table td:nth-child(4)::before{
    content:attr(data-label); display:inline-block; min-width:62px; margin-right:6px;
    font-size:10px; font-weight:700; letter-spacing:.05em; text-transform:uppercase; color:var(--ink-faint);
  }
}
.check{
  appearance:none; -webkit-appearance:none; width:24px; height:24px; border-radius:7px; border:2px solid var(--line-strong);
  background:var(--surface); cursor:pointer; flex:0 0 auto; display:grid; place-items:center; margin-top:1px;
}
.check:checked{ background:var(--accent); border-color:var(--accent); }
.check:checked::after{ content:"✓"; color:var(--accent-ink); font-size:14px; font-weight:800; }
.check:focus-visible{ outline:2px solid var(--accent); outline-offset:2px; }
.opt-tag{ font-size:10.5px; color:var(--ink-faint); font-style:italic; }

/* Effort (RPE) picker */
.rpe-row{ display:flex; align-items:center; gap:7px; margin-top:10px; flex-wrap:wrap; }
.rpe-label{ font-size:10px; color:var(--ink-faint); text-transform:uppercase; letter-spacing:.06em; font-weight:700; flex:0 0 auto; }
.rpe-pills{ display:flex; gap:3px; flex-wrap:wrap; }
.rpe-pill{
  width:21px; height:21px; border-radius:5px; border:1px solid var(--line-strong); background:var(--bg);
  font-size:10px; font-weight:700; color:var(--ink-faint); cursor:pointer; display:grid; place-items:center;
  font-family:"IBM Plex Mono", monospace; padding:0;
}
.rpe-pill.active{ background:var(--accent); border-color:var(--accent); color:var(--accent-ink); }
.rpe-pill:focus-visible{ outline:2px solid var(--accent); outline-offset:1px; }

/* legend */
.legend{ display:flex; flex-wrap:wrap; gap:10px 16px; margin:18px 0 4px; font-size:12px; color:var(--ink-dim); }
.legend span{ display:inline-flex; align-items:center; gap:5px; }
.legend i{ width:9px; height:9px; border-radius:3px; background:var(--dot); display:inline-block; }

/* collapsibles */
details.panel{ margin-top:22px; border:1px solid var(--line); border-radius:14px; background:var(--surface); overflow:hidden; }
details.panel summary{ cursor:pointer; padding:14px 16px; font-weight:700; font-size:15px; list-style:none; display:flex; align-items:center; justify-content:space-between; }
details.panel summary::-webkit-details-marker{ display:none; }
details.panel summary::after{ content:"+"; font-size:20px; color:var(--ink-faint); font-weight:400; }
details.panel[open] summary::after{ content:"–"; }
.panel-body{ padding:0 16px 16px; color:var(--ink-dim); font-size:14px; line-height:1.6; }
.panel-body h4{ margin:14px 0 4px; color:var(--ink); font-size:13.5px; }
.panel-body p{ margin:0 0 8px; }
.phase-overview{ display:grid; grid-template-columns:1fr 1fr; gap:10px; margin-top:6px; }
@media (max-width:480px){ .phase-overview{ grid-template-columns:1fr; } }
.phase-card{ border:1px solid var(--line); border-radius:10px; padding:10px 12px; background:var(--surface-2); }
.phase-card .pf-name{ font-weight:700; color:var(--ink); font-size:13.5px; }
.phase-card .pf-weeks{ font-size:11px; color:var(--ink-faint); margin-bottom:4px; }

/* nutrition tab */
.nut-list{ display:flex; flex-direction:column; gap:10px; margin-top:16px; }
.nut-card{ border:1px solid var(--line); border-radius:12px; background:var(--surface); padding:12px 14px; box-shadow:var(--shadow); }
.nut-card h3{ margin:0 0 4px; font-size:16px; }
.nut-card .nut-recipe{ font-size:13px; color:var(--ink-dim); margin:0 0 8px; line-height:1.5; }
.nut-row{ display:flex; flex-wrap:wrap; gap:6px 14px; font-size:12px; }
.nut-row span b{ color:var(--ink-dim); font-weight:600; }
.nut-carbs{ font-size:12px; }
.intro-note{ margin:16px 0 0; padding:12px 14px; border:1px solid var(--line); border-radius:12px; background:var(--surface-2); font-size:13px; color:var(--ink-dim); line-height:1.55; }

/* coach tab */
.coach-card{ border:1px solid var(--line); border-radius:14px; background:var(--surface); padding:16px; box-shadow:var(--shadow); margin-top:16px; }
.coach-card h3{ margin:0 0 4px; font-size:19px; }
.coach-card .sub{ font-size:13px; color:var(--ink-dim); margin:0 0 14px; line-height:1.5; }
.toggle-row{ display:flex; align-items:center; justify-content:space-between; gap:10px; padding:2px 0 12px; }
.toggle-row .tlabel{ font-size:14px; font-weight:600; }
.switch{ position:relative; width:42px; height:24px; flex:0 0 auto; display:inline-block; }
.switch input{ opacity:0; width:100%; height:100%; margin:0; position:absolute; inset:0; cursor:pointer; z-index:1; }
.switch .track{ position:absolute; inset:0; background:var(--surface-2); border-radius:99px; border:1px solid var(--line-strong); transition:background .15s, border-color .15s; }
.switch .thumb{ position:absolute; top:1px; left:1px; width:18px; height:18px; border-radius:50%; background:var(--ink-faint); transition:transform .15s, background .15s; }
.switch input:checked ~ .track{ background:var(--accent); border-color:var(--accent); }
.switch input:checked ~ .track .thumb{ transform:translateX(18px); background:var(--accent-ink); }
.field-row{ display:flex; flex-direction:column; gap:6px; margin-bottom:12px; }
.field-row:last-child{ margin-bottom:0; }
.field-row label{ font-size:12px; font-weight:600; color:var(--ink-dim); }
.field-row input[type=date], .field-row select{
  font:inherit; padding:9px 10px; border-radius:9px; border:1px solid var(--line-strong); background:var(--bg); color:var(--ink); font-size:14px;
}
.event-banner{ padding:12px 14px; border-radius:12px; background:var(--accent-soft); color:var(--ink); font-size:13.5px; line-height:1.5; border:1px solid var(--accent); margin-top:16px; }
.review-stats{ display:grid; grid-template-columns:1fr 1fr; gap:10px; margin:4px 0 18px; }
@media (max-width:480px){ .review-stats{ grid-template-columns:1fr; } }
.stat-tile{ border:1px solid var(--line); border-radius:10px; padding:10px 12px; background:var(--surface-2); }
.stat-tile .stat-num{ font-family:"Big Shoulders Display"; font-weight:800; font-size:28px; line-height:1; }
.stat-tile .stat-label{ font-size:11px; color:var(--ink-faint); text-transform:uppercase; letter-spacing:.04em; margin-top:3px; }
.phase-bars{ display:flex; flex-direction:column; gap:9px; margin:0 0 16px; }
.phase-bar-row{ display:flex; align-items:center; gap:10px; font-size:12.5px; }
.phase-bar-row .pbr-name{ flex:0 0 100px; color:var(--ink-dim); font-weight:600; }
.phase-bar-track{ flex:1; height:8px; border-radius:5px; background:var(--surface-2); overflow:hidden; display:block; }
.phase-bar-fill{ height:100%; background:var(--accent); border-radius:5px; display:block; }
.phase-bar-rpe{ flex:0 0 46px; text-align:right; color:var(--ink-faint); }
.recommend-box{ padding:14px; border-radius:12px; background:var(--surface-2); border-left:4px solid var(--accent); font-size:13.5px; line-height:1.6; color:var(--ink); }
.recommend-box b{ color:var(--ink); }

/* ---- Custom workout tab ---- */
.cw-slot-card{ border:1px solid var(--line); border-radius:12px; padding:12px 14px; background:var(--surface-2); margin-bottom:16px; }
.cw-slot-card .cw-slot-head{ font-size:11px; text-transform:uppercase; letter-spacing:.05em; font-weight:700; color:var(--ink-faint); margin-bottom:4px; }
.cw-slot-card .cw-slot-main{ font-family:"Big Shoulders Display"; font-weight:700; font-size:17px; }
.cw-slot-card .cw-slot-sub{ font-size:12px; color:var(--ink-dim); margin-top:2px; }
.cw-slot-pick{ margin-top:10px; }
.cw-slot-pick select{ width:100%; box-sizing:border-box; padding:8px 10px; border-radius:8px; border:1px solid var(--line-strong); background:var(--bg); color:var(--ink); font-size:13px; font-family:inherit; }
.cw-existing{ margin-top:10px; padding-top:10px; border-top:1px dashed var(--line-strong); font-size:12px; color:var(--ink-dim); }
.cw-existing b{ color:var(--ink); }
.cw-remove-btn{ margin-top:8px; background:none; border:none; color:var(--race); text-decoration:underline; cursor:pointer; font-size:12px; font-family:inherit; padding:0; }

.cw-field-label{ display:block; font-size:10.5px; text-transform:uppercase; letter-spacing:.05em; color:var(--ink-faint); font-weight:700; margin:14px 0 7px; }
.cw-field-label.first{ margin-top:0; }
.cw-ftp-note{ font-size:11.5px; color:var(--ink-faint); margin:6px 0 0; line-height:1.4; }

.cw-pill-row{ display:flex; flex-wrap:wrap; gap:6px; }
.cw-pill{
  appearance:none; border:1px solid var(--line-strong); background:var(--surface); color:var(--ink-dim);
  border-radius:999px; padding:7px 13px; font-size:12.5px; font-weight:600; font-family:inherit; cursor:pointer;
}
.cw-pill.active{ background:var(--accent); border-color:var(--accent); color:var(--accent-ink); }
.cw-pill:disabled{ opacity:.35; cursor:not-allowed; }

.cw-target-row{ display:flex; gap:8px; align-items:center; }
.cw-seg{ display:flex; border:1px solid var(--line-strong); border-radius:9px; overflow:hidden; flex:0 0 auto; }
.cw-seg button{
  appearance:none; border:none; background:var(--surface); color:var(--ink-dim); padding:9px 12px; font-size:12.5px;
  font-weight:600; font-family:inherit; cursor:pointer;
}
.cw-seg button.active{ background:var(--accent); color:var(--accent-ink); }
.cw-seg button:disabled{ opacity:.35; cursor:not-allowed; }
.cw-num-input{ flex:1; display:flex; align-items:stretch; border:1px solid var(--line-strong); border-radius:9px; overflow:hidden; }
.cw-num-input input{
  flex:1; min-width:0; border:none; padding:9px 10px; font-family:"IBM Plex Mono"; font-size:14px; background:var(--bg); color:var(--ink);
}
.cw-num-input input:focus{ outline:none; }
.cw-num-input .cw-unit{ padding:9px 11px; background:var(--surface-2); color:var(--ink-faint); font-size:11.5px; font-weight:600; display:flex; align-items:center; }

.cw-gen-btn{
  width:100%; margin-top:18px; padding:11px; border-radius:9px; border:none; background:var(--accent); color:var(--accent-ink);
  font-weight:700; font-size:14px; cursor:pointer; font-family:inherit;
}
.cw-gen-btn:hover{ filter:brightness(1.06); }

.cw-preview{ margin-top:18px; border-top:1px dashed var(--line-strong); padding-top:16px; }
.cw-preview[hidden]{ display:none; }
.cw-preview-head{ display:flex; align-items:flex-start; justify-content:space-between; gap:10px; }
.cw-preview-title{ font-family:"Big Shoulders Display"; font-weight:700; font-size:15px; margin:0 0 2px; }
.cw-preview-sub{ color:var(--ink-faint); font-size:11.5px; margin:0 0 12px; }
.cw-reroll-btn{
  flex:0 0 auto; appearance:none; border:1px solid var(--line-strong); background:var(--surface); color:var(--ink-dim);
  border-radius:8px; padding:6px 11px; font-size:12px; font-weight:600; font-family:inherit; cursor:pointer; white-space:nowrap;
}
.cw-reroll-btn:hover{ border-color:var(--accent); color:var(--accent); }
/* #cwSessTable holds a real .session-table (buildSessionTable()'s own
   markup) so a generated session prints identically to a built-in one —
   no separate cw-specific table styling needed here. */
.cw-focus-tag{
  display:inline-block; font-size:10px; font-weight:700; letter-spacing:.03em; padding:2px 8px; border-radius:999px;
  background:var(--bike-soft); color:var(--bike); margin-left:6px; vertical-align:1px;
}
.cw-focus-tag.hot{ background:var(--race-soft); color:var(--race); }

.cw-save-panel{ margin-top:18px; border-top:1px solid var(--line); padding-top:16px; }
.cw-choice-row{ display:flex; flex-direction:column; gap:8px; margin-top:8px; }
.cw-choice{ display:flex; gap:10px; align-items:flex-start; border:1px solid var(--line-strong); border-radius:10px; padding:11px 12px; cursor:pointer; }
.cw-choice.active{ border-color:var(--accent); background:var(--accent-soft); }
.cw-choice input{ margin-top:3px; accent-color:var(--accent); }
.cw-choice .cw-ct{ font-weight:600; font-size:13px; }
.cw-choice .cw-cs{ font-size:11.5px; color:var(--ink-faint); margin-top:1px; }
.cw-save-actions{ display:flex; gap:8px; margin-top:16px; }
.cw-btn{ flex:1; padding:11px; border-radius:9px; border:none; font-weight:700; font-size:13.5px; cursor:pointer; font-family:inherit; }
.cw-btn.primary{ background:var(--accent); color:var(--accent-ink); }
.cw-btn.ghost{ background:none; border:1px solid var(--line-strong); color:var(--ink-dim); }

.cw-toast{
  position:fixed; left:50%; bottom:24px; transform:translate(-50%,0); background:var(--ink); color:var(--bg);
  padding:11px 18px; border-radius:999px; font-size:12.5px; font-weight:600; box-shadow:var(--shadow);
  opacity:0; pointer-events:none; transition:opacity .25s, transform .25s; z-index:50;
}
.cw-toast.show{ opacity:1; transform:translate(-50%,-6px); }

footer{ margin-top:30px; padding-top:14px; border-top:1px solid var(--line); font-size:11.5px; color:var(--ink-faint); }
.footer-signout{ background:none; border:none; color:var(--ink-faint); text-decoration:underline; cursor:pointer; font-size:11.5px; padding:0; font-family:inherit; }

/* Auth gate */
#authGate{
  position:fixed; inset:0; z-index:100; background:var(--bg);
  align-items:center; justify-content:center; padding:24px;
}
/* #authGate's own display:flex would otherwise outrank the browser's
   default [hidden]{display:none} rule (an ID selector beats an attribute
   selector), so setting authGateEl.hidden = true in JS would silently do
   nothing and the overlay would stay on screen forever. Scoping display:flex
   to the *not*-hidden state avoids that fight entirely. */
#authGate:not([hidden]){ display:flex; }
.auth-card{
  width:100%; max-width:360px; background:var(--surface); border:1px solid var(--line);
  border-radius:16px; padding:28px 24px; box-shadow:var(--shadow);
}
.auth-card h1{ font-family:"Big Shoulders Display"; font-size:26px; margin:0 0 4px; }
.auth-card p.sub{ margin:0 0 20px; color:var(--ink-dim); font-size:13px; line-height:1.5; }
.auth-field{ margin-bottom:12px; }
.auth-field label{ display:block; font-size:11px; text-transform:uppercase; letter-spacing:.05em; color:var(--ink-faint); font-weight:700; margin-bottom:5px; }
.auth-field input{
  width:100%; box-sizing:border-box; padding:10px 12px; border-radius:9px; border:1px solid var(--line-strong);
  background:var(--bg); color:var(--ink); font-size:14.5px; font-family:inherit;
}
.auth-field input:focus{ outline:2px solid var(--accent); outline-offset:1px; }
.link-btn{
  background:none; border:none; padding:0; margin:-6px 0 4px; color:var(--accent); font-size:12.5px;
  text-decoration:underline; cursor:pointer; font-family:inherit; display:block;
}
.auth-actions{ display:flex; flex-direction:column; gap:8px; margin-top:18px; }
.auth-btn{
  padding:11px; border-radius:9px; border:none; font-size:14px; font-weight:700; cursor:pointer; font-family:inherit;
}
.auth-btn.primary{ background:var(--accent); color:var(--accent-ink); }
.auth-btn.secondary{ background:transparent; color:var(--ink-dim); border:1px solid var(--line-strong); }
.auth-msg{ margin:12px 0 0; font-size:12.5px; line-height:1.5; min-height:1em; }
.auth-msg.error{ color:var(--race); }
.auth-msg.info{ color:var(--ink-dim); }

/* ---- Schedule tab (dated plans imported from JSON) ---- */
.sch-nav{ display:flex; gap:8px; margin:10px 0 2px; }
.sch-btn{ border:1px solid var(--line-strong); background:var(--surface); color:var(--ink); padding:8px 14px; border-radius:9px; font-weight:600; font-size:13.5px; cursor:pointer; }
.sch-btn.primary{ background:var(--accent); border-color:var(--accent); color:var(--accent-ink); }
.sch-btn.danger{ color:var(--race); }
.sch-btn:disabled{ opacity:.45; cursor:default; }
.sch-btn:focus-visible{ outline:2px solid var(--accent); outline-offset:2px; }
.sch-day-h{ display:flex; align-items:baseline; gap:8px; margin:18px 0 6px; font-family:"Big Shoulders Display",system-ui,sans-serif; font-weight:700; font-size:18px; }
.sch-day-h.today{ color:var(--accent); }
.sch-day-h .sch-today-tag{ font-family:"Source Sans 3",sans-serif; font-size:10.5px; letter-spacing:.08em; text-transform:uppercase; }
.sch-empty{ font-size:13px; color:var(--ink-faint); margin:0 0 4px; }
#schPaste{ width:100%; margin:10px 0 8px; padding:10px; border:1px solid var(--line-strong); border-radius:9px; background:var(--bg); color:var(--ink); font:12px "IBM Plex Mono", monospace; }
.sch-preview{ margin-top:14px; padding:12px 14px; border:1px solid var(--line-strong); border-radius:12px; background:var(--surface-2); color:var(--ink); font-size:14px; }
.sch-preview.error{ border-color:var(--race); }
.sch-counts{ font-weight:700; margin:0 0 6px; }
.sch-preview ul{ margin:4px 0 8px 18px; padding:0; font-size:13px; color:var(--ink-dim); }
.sch-warn{ color:var(--race); font-size:13px; margin:6px 0; }
.sch-actions{ display:flex; gap:8px; margin-top:10px; flex-wrap:wrap; }
.sch-log{ font-size:12px; color:var(--ink-faint); margin-top:12px; }

/* ---- session / day notes + export ---- */
.sch-notes{ margin-top:10px; }
.sch-notes-toggle{ border:none; background:none; padding:6px 0; color:var(--accent); font-weight:600; font-size:13.5px; cursor:pointer; }
.sch-notes-toggle:focus-visible{ outline:2px solid var(--accent); outline-offset:2px; }
.sch-chip-label{ font-size:10px; text-transform:uppercase; letter-spacing:.06em; color:var(--ink-faint); font-weight:700; margin:8px 0 4px; }
.sch-chips{ display:flex; flex-wrap:wrap; gap:6px; }
.sch-chip{ border:1px solid var(--line-strong); background:var(--bg); color:var(--ink-dim); border-radius:99px; padding:6px 12px; font-size:13px; font-weight:600; cursor:pointer; }
.sch-chip.active{ background:var(--accent); border-color:var(--accent); color:var(--accent-ink); }
.sch-chip:focus-visible{ outline:2px solid var(--accent); outline-offset:2px; }
.sch-note-input{ display:block; width:100%; min-height:88px; margin-top:10px; padding:10px; border:1px solid var(--line-strong); border-radius:9px; background:var(--bg); color:var(--ink); font:16px/1.4 "Source Sans 3",-apple-system,sans-serif; resize:vertical; }
.sch-note-text{ margin:4px 0 0; font-size:14px; line-height:1.5; color:var(--ink); white-space:pre-wrap; overflow-wrap:anywhere; }
.sch-tags{ margin:6px 0 0; font-size:12.5px; color:var(--ink-faint); }
.badge-row{ display:flex; align-items:center; flex-wrap:wrap; gap:6px; margin-bottom:5px; }
.badge-row .badge{ margin-bottom:0; }
.sch-status{ display:inline-flex; align-items:center; font-size:10.5px; font-weight:700; text-transform:uppercase; letter-spacing:.05em; padding:3px 8px; border-radius:99px; }
.sch-status.st-skipped{ background:var(--race-soft); color:var(--race); }
.sch-status.st-partial, .sch-status.st-swapped{ background:var(--bike-soft); color:var(--bike); }
.sch-daynote{ margin:2px 0 0; }
.sch-dates{ display:flex; gap:10px; flex-wrap:wrap; margin:10px 0 4px; }
.sch-dates label{ display:flex; flex-direction:column; gap:3px; font-size:12px; color:var(--ink-faint); font-weight:600; }
.sch-dates input{ font:16px "Source Sans 3",-apple-system,sans-serif; padding:7px 9px; border:1px solid var(--line-strong); border-radius:9px; background:var(--bg); color:var(--ink); }
/* iOS Safari zooms the whole page when a form control with a font size under
   16px is focused, and stays zoomed after the form is gone (e.g. after sign-in).
   Keep every text control at 16px on touch screens and narrow windows. */
@media (pointer:coarse), (max-width:820px){
  input:not([type=checkbox]):not([type=radio]), select, textarea{ font-size:16px !important; }
}
.sch-export-text{ display:block; width:100%; min-height:260px; max-height:70vh; margin-top:10px; padding:10px; border:1px solid var(--line-strong); border-radius:9px; background:var(--bg); color:var(--ink); font:12.5px/1.5 "IBM Plex Mono", ui-monospace, monospace; resize:vertical; }
</style>

</head>
<body>

<div id="authGate">
  <div class="auth-card">
    <h1>Tri &amp; Half Plan</h1>
    <p class="sub" id="authSub">Sign in to sync your training log across devices.</p>
    <form id="authForm">
      <div class="auth-field" id="authEmailField">
        <label for="authEmail">Email</label>
        <input id="authEmail" type="email" autocomplete="email" required>
      </div>
      <div class="auth-field" id="authPasswordField">
        <label for="authPassword" id="authPasswordLabel">Password</label>
        <input id="authPassword" type="password" autocomplete="current-password" required minlength="6">
      </div>
      <button type="button" class="link-btn" id="forgotBtn">Forgot password?</button>
      <div class="auth-actions">
        <button type="submit" class="auth-btn primary" id="authSubmitBtn">Sign in</button>
        <button type="button" class="auth-btn secondary" id="authToggleBtn">First time here? Create an account</button>
        <button type="button" class="auth-btn secondary" id="authBackBtn" hidden>Back to sign in</button>
      </div>
      <p class="auth-msg" id="authMsg"></p>
    </form>
  </div>
</div>

<div class="topbar">
  <div class="topbar-inner">
    <div class="brand">
      <span class="kicker">16-week rotation</span>
      <h1>Tri &amp; Half Plan</h1>
    </div>
    <div class="tabs" role="tablist">
      <button class="tab-btn" data-tab="plan" role="tab" aria-selected="false">Plan</button>
      <button class="tab-btn active" data-tab="sched" role="tab" aria-selected="true">Schedule</button>
      <button class="tab-btn" data-tab="custom" role="tab" aria-selected="false">Custom</button>
      <button class="tab-btn" data-tab="fuel" role="tab" aria-selected="false">Fuelling</button>
      <button class="tab-btn" data-tab="coach" role="tab" aria-selected="false">Coach</button>
    </div>
  </div>
</div>

<div class="wrap">

  <section id="tab-plan" hidden>
    <div class="rail-section">
      <div class="rail" id="rail"></div>
    </div>

    <div class="week-head">
      <div class="wk-phase" id="wkPhase"></div>
      <h2 id="wkLabel"></h2>
      <div class="wk-dates mono" id="wkDates"></div>
      <p id="wkNote"></p>
      <div class="progress-row">
        <div class="progress-track"><div class="progress-fill" id="wkFill"></div></div>
        <div class="progress-label mono" id="wkFillLabel">0/10</div>
      </div>
    </div>

    <div class="day-list" id="dayList"></div>

    <div class="legend" id="legend"></div>

    <details class="panel">
      <summary>The four phases</summary>
      <div class="panel-body">
        <p>Three build weeks, one deload, on repeat — the classic 3:1 loading pattern — with the whole plan aimed at an Olympic-distance triathlon at the end of Week 12 and a half marathon at the end of Week 16.</p>
        <div class="phase-overview" id="phaseOverview"></div>
      </div>
    </details>

    <details class="panel">
      <summary>How the constraints shape the week</summary>
      <div class="panel-body">
        <p>Every week follows the same skeleton, so the routine becomes automatic rather than something to plan each Sunday:</p>
        <p><b>Lunchtimes (Mon–Fri):</b> only two carry a session at all — Monday (45min, the week's main quality run) and Friday (30min, easy). Tue, Wed, Thu stay free, since swimming isn't an option at lunch.</p>
        <p><b>Swimming</b> now sits on Thursday evening and Sunday evening — two sessions a week, split by purpose rather than just repeated: Thursday carries technique and race-pace work (progressing with the phase you're in), Sunday evening is a longer continuous aerobic swim, building from the 1.5k you're already comfortable with toward open-water distance for the tri. Sunday's swim comes after that day's ride, so it's kept easy — the point is time in the water, not effort.</p>
        <p><b>Tuesday:</b> your 33km-each-way commute is fixed and is, on its own, the week's biggest single training stimulus — roughly 2.5 hours of riding across the day. This follows the habit you already had before this plan: steady out in the morning (nothing to protect, but no reason to arrive at work gassed either), then the structured interval work on the way home, where emptying the tank is followed only by recovery, not a workday. No power meter, so every interval is RPE/feel-based — described as effort-out-of-10 and how much you can talk through it, progressing from 4x4min to 3x10min-style sets across the block. S&amp;C follows in the evening once you're home — one fixed 20–25 minute slot, always the same night, rotating through four short circuits so it never gets stale. A fixed slot beats a floating one when a routine hasn't stuck before, and it's short enough to survive a big riding day.</p>
        <p><b>Saturday:</b> parkrun plus extra is the long-run engine — the "extra" after parkrun grows steadily from 15 minutes in Week 1 to a 45–50 minute half-marathon-pace finish by Week 15.</p>
        <p><b>Sunday:</b> the long ride, building toward the full Olympic bike distance by Week 10, then easing to maintenance once the run takes priority for the half marathon.</p>
      </div>
    </details>

    <details class="panel">
      <summary>What's next — extending the rotation</summary>
      <div class="panel-body">
        <p>This 16-week block is built as a repeatable rotation, not a one-off. After Week 16:</p>
        <h4>Loop it again</h4>
        <p>Start back at Week 1 for your next Olympic tri / half-marathon pair — Weeks 1–4 will feel easy given the fitness you're carrying, so feel free to compress the Foundation phase to 2–3 weeks on a repeat cycle. Check the Coach tab first — your effort ratings from this block shape exactly how to adjust the next one.</p>
        <h4>Step up to a 70.3</h4>
        <p>The base is already pointed that way, and your commute is doing more of the work than you might expect: two 33km legs every Tuesday is around 66km of riding before Sunday's ride even starts. For a 70.3-build repeat, use the occasional free Sunday you mentioned to push that ride out toward 2.5–3 hours (Week 10's ~40k Olympic-distance ride is the template — just keep extending it), and let the Sunday-evening swim keep growing past 2.2k toward continuous 3k+, since that's now your dedicated endurance swim slot. Keep the weekday structure identical; only the Saturday parkrun-extra and the occasional long Sunday ride and swim need to keep progressing past where this block caps them.</p>
        <h4>Step up to a marathon</h4>
        <p>Saturday's parkrun-plus-extra already reaches a 15–16k long run by Week 15. For a marathon repeat, let that keep climbing in 1–2k increments each build week toward 29–32k at peak, and add a second easy run in the free Thursday lunch slot — you're still holding to two <i>quality</i> lunchtime runs (Monday, Friday), this is a third easy one purely for volume. Give yourself a proper 3-week taper into race day rather than the 1-week taper used here for the half.</p>
        <h4>Keep it sustainable</h4>
        <p>The S&amp;C and Saturday-evening mobility slots are marked optional for a reason — missing one is not a failed week. The plan is designed to survive you skipping them without anything else needing to change.</p>
      </div>
    </details>

  </section>

  <section id="tab-sched">
    <div class="week-head">
      <div class="wk-phase" id="schKicker">Dated schedule</div>
      <h2 id="schTitle">No plan imported</h2>
      <div class="wk-dates" id="schDates"></div>
      <div class="progress-row" id="schProgressRow" hidden>
        <div class="progress-track"><div class="progress-fill" id="schFill"></div></div>
        <span class="progress-label mono" id="schFillLabel"></span>
      </div>
      <div class="sch-nav" id="schNav" hidden>
        <button type="button" class="sch-btn" id="schPrev">‹ Prev</button>
        <button type="button" class="sch-btn" id="schToday">Today</button>
        <button type="button" class="sch-btn" id="schNext">Next ›</button>
      </div>
    </div>
    <div class="day-list" id="schList" style="display:block"></div>

    <details class="panel" id="schExportPanel">
      <summary>Export notes for PT</summary>
      <div class="panel-body">
        <p>Copy this text into the PT chat (or download it) alongside your Strava <b>activities.csv</b>. It lists every planned session in the date range with its status, effort, tags and notes.</p>
        <div class="sch-dates">
          <label>From<input type="date" id="schExFrom"></label>
          <label>To<input type="date" id="schExTo"></label>
        </div>
        <div class="sch-actions">
          <button type="button" class="sch-btn" id="schExWhole">Whole plan to date</button>
          <button type="button" class="sch-btn" id="schEx7">Last 7 days</button>
          <button type="button" class="sch-btn" id="schEx28">Last 4 weeks</button>
        </div>
        <textarea id="schExText" class="sch-export-text" readonly spellcheck="false" aria-label="Notes export preview"></textarea>
        <div class="sch-actions">
          <button type="button" class="sch-btn primary" id="schExCopy">Copy all</button>
          <button type="button" class="sch-btn" id="schExDl">Download .md</button>
        </div>
        <div class="sch-log" id="schExMsg"></div>
      </div>
    </details>

    <details class="panel" id="schImportPanel">
      <summary>Import plan</summary>
      <div class="panel-body">
        <p>Choose a <b>plan_YYYY-MM.json</b> file, or paste its contents. You'll see a preview before anything is saved. Re-importing an updated file merges by session id and keeps your ticks and effort ratings.</p>
        <input type="file" id="schFile" accept=".json,application/json">
        <textarea id="schPaste" rows="5" placeholder="…or paste plan JSON here" spellcheck="false"></textarea>
        <div class="sch-actions"><button type="button" class="sch-btn" id="schPasteBtn">Preview pasted plan</button></div>
        <div id="schPreview" hidden></div>
        <div class="sch-log" id="schLog"></div>
        <div class="sch-actions"><button type="button" class="sch-btn danger" id="schClearBtn">Clear imported schedule</button></div>
      </div>
    </details>
  </section>

  <section id="tab-custom" hidden>
    <div class="intro-note">Build a one-off session — swim, bike, run, brick or S&amp;C — and drop it straight into today. It's always logged against today's date; there's no separate date field, since the day you build it is the day you did it.</div>

    <div class="cw-slot-card" id="cwSlotCard"></div>

    <span class="cw-field-label first">Activity</span>
    <div class="cw-pill-row" id="cwActivityPills">
      <button class="cw-pill" data-val="swim">Swim</button>
      <button class="cw-pill" data-val="bike-road">Bike · Road</button>
      <button class="cw-pill" data-val="bike-turbo">Bike · Turbo</button>
      <button class="cw-pill" data-val="run">Run</button>
      <button class="cw-pill" data-val="brick">Brick</button>
      <button class="cw-pill" data-val="sc">S&amp;C</button>
    </div>

    <div id="cwFtpField" hidden>
      <span class="cw-field-label">Your FTP</span>
      <div class="cw-num-input">
        <input type="number" id="cwFtpValue" min="50" step="1" inputmode="numeric" placeholder="e.g. 220">
        <span class="cw-unit">W</span>
      </div>
      <p class="cw-ftp-note">Turbo sessions have power, so this scales every zone to actual watts — the road commute stays RPE-based, no power meter there. Remembered for next time.</p>
    </div>

    <span class="cw-field-label">Focus</span>
    <div class="cw-pill-row" id="cwFocusPills"></div>

    <span class="cw-field-label">Target</span>
    <div class="cw-target-row">
      <div class="cw-seg" id="cwTargetSeg">
        <button class="active" data-val="time">Time</button>
        <button data-val="distance">Distance</button>
      </div>
      <div class="cw-num-input">
        <input type="number" id="cwTargetValue" min="1" value="45" inputmode="numeric">
        <span class="cw-unit" id="cwTargetUnit">min</span>
      </div>
    </div>

    <button class="cw-gen-btn" id="cwGenBtn">Generate session</button>

    <div class="cw-preview" id="cwPreview" hidden>
      <div class="cw-preview-head">
        <div>
          <p class="cw-preview-title" id="cwPreviewTitle">Session</p>
          <p class="cw-preview-sub" id="cwPreviewSub"></p>
        </div>
        <button class="cw-reroll-btn" id="cwRerollBtn" title="Generate a different take on the same brief">↻ Re-roll</button>
      </div>
      <div class="cw-sess-table" id="cwSessTable"></div>

      <div class="cw-save-panel">
        <span class="cw-field-label first">Save to today</span>
        <div class="cw-choice-row" id="cwSaveChoiceRow">
          <label class="cw-choice active" data-val="add">
            <input type="radio" name="cwSaveMode" value="add" checked>
            <div><div class="cw-ct">Add alongside today's planned session</div><div class="cw-cs">Keeps what's already there — you'll see both.</div></div>
          </label>
          <label class="cw-choice" data-val="overwrite">
            <input type="radio" name="cwSaveMode" value="overwrite">
            <div><div class="cw-ct">Overwrite today's planned session</div><div class="cw-cs">Replaces it entirely with this one, on the Plan tab.</div></div>
          </label>
        </div>
        <div class="cw-save-actions">
          <button class="cw-btn ghost" id="cwDiscardBtn">Discard</button>
          <button class="cw-btn primary" id="cwSaveBtn">Save to plan</button>
        </div>
      </div>
    </div>
  </section>

  <section id="tab-fuel" hidden>
    <div class="intro-note">Simple, low-cost fuelling options built around real food — useful for anything from a long Sunday ride to race-day nutrition. Carb figures are approximate; test anything new in training, never on race day.</div>
    <div class="nut-list" id="nutList"></div>
  </section>

  <section id="tab-coach" hidden>
    <div id="eventBanner"></div>

    <div class="coach-card">
      <h3>Next event</h3>
      <p class="sub">Tell me if this block is building toward a real race and I'll back-fill calendar dates onto every week, and let you know when it's time to start the next rotation.</p>
      <div class="toggle-row">
        <span class="tlabel">I have a target event</span>
        <label class="switch">
          <input type="checkbox" id="eventToggle">
          <span class="track"><span class="thumb"></span></span>
        </label>
      </div>
      <div id="eventFields" hidden>
        <div class="field-row">
          <label for="eventDate">Event date</label>
          <input type="date" id="eventDate">
        </div>
        <div class="field-row">
          <label for="eventType">Which race is this?</label>
          <select id="eventType">
            <option value="hm">End of Week 16 — Half Marathon</option>
            <option value="oly">End of Week 12 — Olympic Triathlon</option>
            <option value="custom">Other date — align to Week 16</option>
          </select>
        </div>
      </div>
      <div class="field-row" id="manualStartRow">
        <label for="manualStart">No event? Set a plan start date instead (optional)</label>
        <input type="date" id="manualStart">
      </div>
    </div>

    <div class="coach-card">
      <h3>Block review</h3>
      <p class="sub">Rate each session's effort out of 10 as you go, on the Plan tab — this fills in from those ratings, and it's what shapes the recommendation for your next 16-week block.</p>
      <div class="review-stats" id="reviewStats"></div>
      <div class="phase-bars" id="phaseBars"></div>
      <div class="recommend-box" id="recommendBox"></div>
    </div>
  </section>

  <footer>Built for Theo · rotate continuously · tap a session to check it off — synced across your devices via Supabase. <button type="button" class="footer-signout" id="signOutBtn">Sign out</button></footer>
</div>

<div class="cw-toast" id="cwToast"></div>

<script id="plan-data" type="application/json">__DATA_JSON__</script>
<script>
(function(){
  const DATA = JSON.parse(document.getElementById('plan-data').textContent);
  const { weeks, dayOrder, dayLabels, phaseNames, phaseWeeks, nutrition } = DATA;

  const DISC_LABEL = { run:"Run", bike:"Bike", swim:"Swim", sc:"S&C", brick:"Brick", rest:"Rest" };

  let currentWeek = 1;
  let checks = {}; // { "w{n}": { dayKey: {done, rpe} } }
  let settings = { eventEnabled:false, eventDate:null, eventType:'hm', manualStart:null, customSessions:{}, ftp:null, datedPlan:null };

  // ---------- Supabase: auth + sync ----------
  // Every checkbox tick and effort rating lives in one row per signed-in
  // user (table: training_state, one JSONB column holding {checks,
  // settings}). A realtime subscription pushes updates from other devices
  // in place of a page reload.
  const authGateEl = document.getElementById('authGate');
  const authFormEl = document.getElementById('authForm');
  const authEmailFieldEl = document.getElementById('authEmailField');
  const authEmailEl = document.getElementById('authEmail');
  const authPasswordFieldEl = document.getElementById('authPasswordField');
  const authPasswordEl = document.getElementById('authPassword');
  const authPasswordLabelEl = document.getElementById('authPasswordLabel');
  const authSubmitBtnEl = document.getElementById('authSubmitBtn');
  const authToggleBtnEl = document.getElementById('authToggleBtn');
  const authBackBtnEl = document.getElementById('authBackBtn');
  const forgotBtnEl = document.getElementById('forgotBtn');
  const authMsgEl = document.getElementById('authMsg');
  const authSubEl = document.getElementById('authSub');
  const signOutBtnEl = document.getElementById('signOutBtn');
  let authMode = 'signin'; // 'signin' | 'signup' | 'forgot' | 'reset'

  function setAuthMsg(text, kind){
    authMsgEl.textContent = text || '';
    authMsgEl.className = 'auth-msg' + (kind ? ' ' + kind : '');
  }

  const AUTH_COPY = {
    signin:  { submit: 'Sign in', sub: 'Sign in to sync your training log across devices.' },
    signup:  { submit: 'Create account', sub: 'One account, used on every device — phone and desktop stay in sync.' },
    forgot:  { submit: 'Send reset link', sub: "Enter your email and we'll send a link to reset your password." },
    reset:   { submit: 'Set new password', sub: 'Choose a new password for your account.' },
  };

  function applyAuthMode(){
    const copy = AUTH_COPY[authMode];
    authSubmitBtnEl.textContent = copy.submit;
    authSubEl.textContent = copy.sub;
    authEmailFieldEl.hidden = authMode === 'reset';
    authEmailEl.required = authMode !== 'reset';
    authPasswordFieldEl.hidden = authMode === 'forgot';
    authPasswordEl.required = authMode !== 'forgot';
    authPasswordEl.autocomplete = authMode === 'reset' ? 'new-password' : (authMode === 'signup' ? 'new-password' : 'current-password');
    authPasswordLabelEl.textContent = authMode === 'reset' ? 'New password' : 'Password';
    forgotBtnEl.hidden = authMode !== 'signin';
    authToggleBtnEl.hidden = authMode === 'forgot' || authMode === 'reset';
    authToggleBtnEl.textContent = authMode === 'signin' ? "First time here? Create an account" : 'Already have an account? Sign in';
    authBackBtnEl.hidden = authMode !== 'forgot';
    setAuthMsg('');
  }

  // The Supabase library loads from a CDN — if that failed (offline, an
  // ad/script blocker, the CDN having a bad moment), fail loudly with a
  // message the user can act on, rather than a silently broken page.
  let sb = null;
  let currentUser = null;
  let realtimeChannel = null;
  let saveTimer = null;
  try {
    sb = supabase.createClient('__SUPABASE_URL__', '__SUPABASE_ANON_KEY__');
  } catch (e) {
    setAuthMsg("Couldn't load the sync library — check your internet connection and reload the page.", 'error');
    authSubmitBtnEl.disabled = true;
    authToggleBtnEl.disabled = true;
    forgotBtnEl.disabled = true;
  }

  authToggleBtnEl.addEventListener('click', () => {
    authMode = authMode === 'signin' ? 'signup' : 'signin';
    applyAuthMode();
  });

  forgotBtnEl.addEventListener('click', () => {
    authMode = 'forgot';
    applyAuthMode();
  });

  authBackBtnEl.addEventListener('click', () => {
    authMode = 'signin';
    applyAuthMode();
  });

  authFormEl.addEventListener('submit', async (e) => {
    e.preventDefault();
    if (!sb) return;
    const email = authEmailEl.value.trim();
    const password = authPasswordEl.value;
    authSubmitBtnEl.disabled = true;
    setAuthMsg('Working on it…', 'info');
    try {
      if (authMode === 'signin') {
        const { data, error } = await sb.auth.signInWithPassword({ email, password });
        console.log('[auth] signInWithPassword result', { hasSession: !!data?.session, hasUser: !!data?.user, error });
        if (error) throw error;
        // onAuthStateChange picks up the new session and starts the app.
      } else if (authMode === 'signup') {
        const { data, error } = await sb.auth.signUp({ email, password });
        if (error) throw error;
        if (!data.session) {
          setAuthMsg('Account created — check your email to confirm, then sign in.', 'info');
          authSubmitBtnEl.disabled = false;
          return;
        }
        // onAuthStateChange picks up the new session and starts the app.
      } else if (authMode === 'forgot') {
        const { error } = await sb.auth.resetPasswordForEmail(email, {
          redirectTo: window.location.origin + window.location.pathname,
        });
        if (error) throw error;
        setAuthMsg('Check your email for a reset link.', 'info');
        authSubmitBtnEl.disabled = false;
        return;
      } else if (authMode === 'reset') {
        const { error } = await sb.auth.updateUser({ password });
        if (error) throw error;
        // The recovery session Supabase gave us is now a normal signed-in
        // session — go straight into the app rather than asking to sign in again.
        authMode = 'signin';
        applyAuthMode();
        setAuthMsg('Password updated.', 'info');
        const { data: { session } } = await sb.auth.getSession();
        if (session) await enterApp(session);
        return;
      }
    } catch (err) {
      setAuthMsg(err.message || 'Something went wrong — try again.', 'error');
      authSubmitBtnEl.disabled = false;
    }
  });

  signOutBtnEl.addEventListener('click', async () => {
    if (!sb) return;
    if (realtimeChannel) { sb.removeChannel(realtimeChannel); realtimeChannel = null; }
    await sb.auth.signOut();
  });

  async function loadRemoteState(userId){
    const { data, error } = await sb.from('training_state').select('data').eq('user_id', userId).maybeSingle();
    if (error) throw error;
    if (data && data.data) {
      checks = data.data.checks || {};
      settings = Object.assign(settings, data.data.settings || {});
    } else {
      // First sign-in on this account — seed the row so later writes have something to upsert onto.
      await sb.from('training_state').upsert({ user_id: userId, data: { checks, settings } });
    }
  }

  // Timestamps of this tab's own saves: the realtime channel echoes them back,
  // and applying an older echo over text typed since would lose it.
  const ownSaves = [];

  function subscribeRemoteState(userId){
    // Defensive: if a previous (e.g. racing) call already opened a channel,
    // tear it down before opening another — a channel can only be
    // subscribed to once, and re-using the same topic name throws.
    if (realtimeChannel) { sb.removeChannel(realtimeChannel); realtimeChannel = null; }
    realtimeChannel = sb.channel('training_state:' + userId)
      .on('postgres_changes', { event: '*', schema: 'public', table: 'training_state', filter: 'user_id=eq.' + userId },
        (payload) => {
          if (!payload.new || !payload.new.data) return;
          if (payload.new.updated_at && ownSaves.includes(Date.parse(payload.new.updated_at))) return;
          checks = payload.new.data.checks || {};
          settings = Object.assign(settings, payload.new.data.settings || {});
          const ae = document.activeElement;
          const typing = !!(ae && ae.classList && ae.classList.contains('sch-note-input'));
          renderWeek(); renderCoach(); buildRail();
          if (!typing) renderSchedule();
        })
      .subscribe();
  }

  function saveRemoteState(){
    if (!currentUser) return;
    clearTimeout(saveTimer);
    // Small debounce: rapid taps (e.g. changing an RPE rating) collapse into one write.
    saveTimer = setTimeout(async () => {
      try {
        const stamp = new Date().toISOString();
        ownSaves.push(Date.parse(stamp)); if (ownSaves.length > 20) ownSaves.shift();
        await sb.from('training_state').upsert({ user_id: currentUser.id, data: { checks, settings }, updated_at: stamp });
      } catch (e) { /* offline — the next successful save carries the latest state anyway */ }
    }, 400);
  }

  const railEl = document.getElementById('rail');
  const dayListEl = document.getElementById('dayList');
  const wkPhaseEl = document.getElementById('wkPhase');
  const wkLabelEl = document.getElementById('wkLabel');
  const wkDatesEl = document.getElementById('wkDates');
  const wkNoteEl = document.getElementById('wkNote');
  const wkFillEl = document.getElementById('wkFill');
  const wkFillLabelEl = document.getElementById('wkFillLabel');
  const legendEl = document.getElementById('legend');
  const phaseOverviewEl = document.getElementById('phaseOverview');
  const nutListEl = document.getElementById('nutList');
  const eventBannerEl = document.getElementById('eventBanner');
  const eventToggleEl = document.getElementById('eventToggle');
  const eventFieldsEl = document.getElementById('eventFields');
  const eventDateEl = document.getElementById('eventDate');
  const eventTypeEl = document.getElementById('eventType');
  const manualStartEl = document.getElementById('manualStart');
  const reviewStatsEl = document.getElementById('reviewStats');
  const phaseBarsEl = document.getElementById('phaseBars');
  const recommendBoxEl = document.getElementById('recommendBox');

  function weekByN(n){ return weeks.find(w => w.n === n); }

  function normalizeEntry(v){
    if (v && typeof v === 'object') return { done: !!v.done, rpe: (typeof v.rpe === 'number' ? v.rpe : null) };
    return { done: !!v, rpe: null };
  }

  function ensureWeekChecks(n){
    const key = 'w' + n;
    if (!checks[key]) checks[key] = {};
    return checks[key];
  }

  function getEntry(n, dayKey){
    const wc = checks['w' + n] || {};
    return normalizeEntry(wc[dayKey]);
  }

  // ---------- date / event helpers ----------
  function weeksToEventFor(type){ return type === 'oly' ? 12 : 16; }
  function parseDate(s){ if (!s) return null; const d = new Date(s + 'T00:00:00'); return isNaN(d.getTime()) ? null : d; }
  function addDays(d, n){ const r = new Date(d); r.setDate(r.getDate() + n); return r; }
  function fmtDate(d){ return d.toLocaleDateString(undefined, { day:'numeric', month:'short' }); }

  function computeStartDate(){
    if (settings.eventEnabled && settings.eventDate) {
      const evt = parseDate(settings.eventDate);
      if (evt) return addDays(evt, -(weeksToEventFor(settings.eventType) - 1) * 7);
    }
    if (settings.manualStart) {
      const d = parseDate(settings.manualStart);
      if (d) return d;
    }
    return null;
  }

  function weekDateRange(n){
    const start = computeStartDate();
    if (!start) return null;
    const ws = addDays(start, (n - 1) * 7);
    return { start: ws, end: addDays(ws, 6) };
  }

  function buildRail(){
    railEl.innerHTML = '';
    weeks.forEach(w => {
      const btn = document.createElement('button');
      btn.className = 'pill' + (w.n === currentWeek ? ' active' : '') + (w.label.indexOf('RACE') === 0 ? ' race' : '');
      btn.innerHTML = '<span class="pn">' + w.n + '</span><span class="pl">Wk</span>';
      const range = weekDateRange(w.n);
      btn.setAttribute('aria-label', 'Week ' + w.n + (range ? (', ' + fmtDate(range.start) + ' to ' + fmtDate(range.end)) : ''));
      if (range) btn.title = fmtDate(range.start) + ' – ' + fmtDate(range.end);
      btn.addEventListener('click', () => selectWeek(w.n));
      railEl.appendChild(btn);
    });
  }

  function buildLegend(){
    legendEl.innerHTML = '';
    Object.keys(DISC_LABEL).forEach(k => {
      const span = document.createElement('span');
      span.innerHTML = '<i style="--dot:var(--' + k + ')"></i>' + DISC_LABEL[k];
      legendEl.appendChild(span);
    });
  }

  function buildPhaseOverview(){
    phaseOverviewEl.innerHTML = '';
    Object.keys(phaseNames).forEach(p => {
      const rng = phaseWeeks[p];
      const card = document.createElement('div');
      card.className = 'phase-card';
      card.innerHTML = '<div class="pf-name">' + phaseNames[p] + '</div><div class="pf-weeks">Weeks ' + rng[0] + '–' + rng[1] + '</div>';
      phaseOverviewEl.appendChild(card);
    });
  }

  function buildSessionTable(rows){
    const table = document.createElement('table');
    table.className = 'session-table mono';
    const thead = document.createElement('thead');
    thead.innerHTML = '<tr><th>Set</th><th>Work</th><th>Effort</th><th>Recovery</th></tr>';
    table.appendChild(thead);
    const tbody = document.createElement('tbody');
    const LABELS = ['Set', 'Work', 'Effort', 'Rest'];
    rows.forEach(r => {
      const tr = document.createElement('tr');
      [r.set, r.work, r.effort, r.recovery].forEach((v, i) => {
        const td = document.createElement('td');
        const txt = (v === undefined || v === null || String(v).trim() === '') ? '–' : String(v);
        td.textContent = txt;
        td.setAttribute('data-label', LABELS[i]);
        if (txt === '–' && i > 1) td.className = 'empty';
        tr.appendChild(td);
      });
      tbody.appendChild(tr);
    });
    table.appendChild(tbody);
    return table;
  }

  function renderWeek(){
    const w = weekByN(currentWeek);
    wkPhaseEl.textContent = phaseNames[w.phase] + ' · Phase ' + w.phase + ' of 4';
    wkLabelEl.textContent = w.label;
    const range = weekDateRange(currentWeek);
    wkDatesEl.textContent = range ? (fmtDate(range.start) + ' – ' + fmtDate(range.end)) : '';
    wkNoteEl.textContent = w.note || '';

    dayListEl.innerHTML = '';
    let doneCount = 0, total = 0;

    dayOrder.forEach(key => {
      const d = w.days[key];
      if (!d) return;
      const custom = getCustom(currentWeek, key);
      // An 'overwrite' custom session takes over everything this day-slot
      // displays; an 'add' one renders alongside via buildCustomBlock() below.
      const dEff = (custom && custom.mode === 'overwrite') ? customToDaySlotShape(custom) : d;
      const [dname, dwhen] = dayLabels[key];
      const isOptional = !!d.optional;
      const entry = getEntry(currentWeek, key);
      const isDone = entry.done;
      if (!isOptional) { total++; if (isDone) doneCount++; }

      const card = document.createElement('div');
      card.className = 'day-card' + (isDone ? ' done' : '') + (isOptional ? ' optional' : '');
      card.style.setProperty('--bar-color', 'var(--' + dEff.discipline + ')');

      const meta = document.createElement('div');
      meta.className = 'day-meta';
      meta.innerHTML = '<span class="dname">' + dname + '</span><span class="dwhen">' + dwhen + '</span>';

      const body = document.createElement('div');
      body.className = 'day-body';
      const top = document.createElement('div');
      top.className = 'day-toprow';
      const left = document.createElement('div');
      left.style.minWidth = '0';
      const badge = document.createElement('span');
      badge.className = 'badge';
      badge.style.setProperty('--badge-bg', 'var(--' + dEff.discipline + '-soft)');
      badge.style.setProperty('--badge-fg', 'var(--' + dEff.discipline + ')');
      badge.textContent = DISC_LABEL[dEff.discipline] + (isOptional ? ' · optional' : '') + (custom && custom.mode === 'overwrite' ? ' · custom' : '');
      const title = document.createElement('p');
      title.className = 'day-title' + (dEff.tag === 'race' ? ' race' : '');
      title.textContent = dEff.title;
      const detail = document.createElement('p');
      detail.className = 'day-detail';
      detail.textContent = dEff.detail;
      left.appendChild(badge); left.appendChild(title);

      const right = document.createElement('div');
      right.style.cssText = 'display:flex;flex-direction:column;align-items:flex-end;gap:8px;flex:0 0 auto;';
      const dur = document.createElement('div');
      dur.className = 'day-dur mono';
      dur.textContent = dEff.duration;
      const cb = document.createElement('input');
      cb.type = 'checkbox'; cb.className = 'check';
      cb.checked = isDone;
      cb.id = 'chk-' + currentWeek + '-' + key;
      cb.addEventListener('change', () => toggleDay(key, cb.checked));
      right.appendChild(dur); right.appendChild(cb);

      top.appendChild(left); top.appendChild(right);
      body.appendChild(top);
      if (dEff.detail) body.appendChild(detail);
      if (dEff.table && dEff.table.length) body.appendChild(buildSessionTable(dEff.table));

      if (dEff.discipline !== 'rest') {
        const rpeRow = document.createElement('div');
        rpeRow.className = 'rpe-row';
        const label = document.createElement('span');
        label.className = 'rpe-label';
        label.textContent = 'Effort';
        const pills = document.createElement('div');
        pills.className = 'rpe-pills';
        for (let i = 1; i <= 10; i++) {
          const b = document.createElement('button');
          b.type = 'button';
          b.className = 'rpe-pill' + (entry.rpe === i ? ' active' : '');
          b.textContent = String(i);
          b.setAttribute('aria-label', 'Effort ' + i + ' out of 10');
          b.addEventListener('click', () => setRpe(key, entry.rpe === i ? null : i));
          pills.appendChild(b);
        }
        rpeRow.appendChild(label);
        rpeRow.appendChild(pills);
        body.appendChild(rpeRow);
      }

      if (custom && custom.mode === 'add') body.appendChild(buildCustomBlock(custom));

      card.appendChild(meta); card.appendChild(body);
      dayListEl.appendChild(card);
    });

    wkFillEl.style.width = (total ? (doneCount/total*100) : 0) + '%';
    wkFillLabelEl.textContent = doneCount + '/' + total;

    [...railEl.children].forEach((el, i) => el.classList.toggle('active', weeks[i].n === currentWeek));
  }

  function selectWeek(n){
    currentWeek = n;
    renderWeek();
  }

  function persistWeek(n){
    saveRemoteState();
  }

  function toggleDay(dayKey, val){
    const wc = ensureWeekChecks(currentWeek);
    const entry = normalizeEntry(wc[dayKey]);
    entry.done = val;
    wc[dayKey] = entry;
    renderWeek();
    renderCoach();
    persistWeek(currentWeek);
  }

  function setRpe(dayKey, val){
    const wc = ensureWeekChecks(currentWeek);
    const entry = normalizeEntry(wc[dayKey]);
    entry.rpe = val;
    wc[dayKey] = entry;
    renderWeek();
    renderCoach();
    persistWeek(currentWeek);
  }

  // ---------- settings persistence ----------
  function persistSettings(){
    saveRemoteState();
  }

  // ---------- custom workout tab ----------
  // A custom session is stored in settings.customSessions, keyed 'w{n}-{dayKey}',
  // and either replaces (mode:'overwrite') or supplements (mode:'add') the plan's
  // built-in content for that day-slot when renderWeek() draws it. It's saved
  // via the same settings sync as everything else, so no schema change needed.
  const ACTIVITY_ICON = { swim:'🏊', 'bike-road':'🚴', 'bike-turbo':'🚴', run:'🏃', brick:'🔁', sc:'🏋️' };
  const ACTIVITY_LABEL = { swim:'Swim', 'bike-road':'Bike (Road)', 'bike-turbo':'Bike (Turbo)', run:'Run', brick:'Brick', sc:'S&C' };
  const ACTIVITY_DISC = { swim:'swim', 'bike-road':'bike', 'bike-turbo':'bike', run:'run', brick:'brick', sc:'sc' };
  const FOCUS_BY_ACTIVITY = {
    'swim':      ['recovery','endurance','tempo','vo2max','anaerobic'],
    'bike-road': ['recovery','endurance','tempo','vo2max','anaerobic'],
    'bike-turbo':['recovery','endurance','tempo','vo2max','anaerobic'],
    'run':       ['recovery','endurance','tempo','vo2max','anaerobic'],
    'brick':     ['endurance','tempo','vo2max'],
    'sc':        ['strength'],
  };
  const FOCUS_LABEL = {
    recovery:'Recovery', endurance:'Aerobic / Endurance', tempo:'Tempo / Threshold',
    vo2max:'VO2 Max', anaerobic:'Anaerobic', strength:'Strength',
  };

  function slotKeyStr(n, key){ return 'w' + n + '-' + key; }
  function getCustom(n, key){ return (settings.customSessions || {})[slotKeyStr(n, key)] || null; }

  function keysForWeekday(shortName){ return dayOrder.filter(k => dayLabels[k][0] === shortName); }

  function resolveTodaySlot(){
    const WD = ['Sun','Mon','Tue','Wed','Thu','Fri','Sat'];
    const now = new Date();
    const shortName = WD[now.getDay()];
    const start = computeStartDate();
    let weekN = currentWeek, usingCalendar = false;
    if (start) {
      const startD = new Date(start); startD.setHours(0,0,0,0);
      const todayD = new Date(now); todayD.setHours(0,0,0,0);
      const diffDays = Math.round((todayD - startD) / 86400000);
      if (diffDays >= 0) {
        const wn = Math.min(16, Math.floor(diffDays / 7) + 1);
        if (weekByN(wn)) { weekN = wn; usingCalendar = true; }
      }
    }
    const w = weekByN(weekN);
    const candidates = keysForWeekday(shortName).filter(k => w && w.days[k]);
    return { weekN, weekday: shortName, candidates, usingCalendar, week: w };
  }

  // A generated (or saved) custom session's `table` is already in the exact
  // {set, work, effort, recovery} row shape the plan's own sessions use, so
  // it renders through the same buildSessionTable() as everything else —
  // no separate custom-workout table format to keep in sync.
  function customToDaySlotShape(custom){
    const s = custom.session;
    return {
      discipline: ACTIVITY_DISC[s.activity],
      title: ACTIVITY_LABEL[s.activity] + ' — ' + FOCUS_LABEL[s.focus] + ' (custom)',
      detail: 'Custom session · target ' + s.targetValue + (s.targetType==='time' ? ' mins' : (s.activity==='swim'?'m':'km')),
      duration: s.targetType==='time' ? (s.targetValue + ' min') : '—',
      table: s.table,
      optional: false,
    };
  }

  function buildCustomBlock(custom){
    const s = custom.session;
    const wrap = document.createElement('div');
    wrap.className = 'day-body';
    wrap.style.cssText = 'margin-top:10px; padding-top:10px; border-top:1px dashed var(--line-strong);';
    const badge = document.createElement('span');
    badge.className = 'badge';
    badge.style.setProperty('--badge-bg', 'var(--' + ACTIVITY_DISC[s.activity] + '-soft)');
    badge.style.setProperty('--badge-fg', 'var(--' + ACTIVITY_DISC[s.activity] + ')');
    badge.textContent = ACTIVITY_LABEL[s.activity] + ' · custom';
    const title = document.createElement('p');
    title.className = 'day-title';
    title.textContent = FOCUS_LABEL[s.focus] + ' — target ' + s.targetValue + (s.targetType==='time' ? ' mins' : (s.activity==='swim'?'m':'km'));
    wrap.appendChild(badge); wrap.appendChild(title);
    wrap.appendChild(buildSessionTable(s.table));
    return wrap;
  }

  // -- generation (illustrative templates; tune the actual pace/rep formulas
  //    once the interaction itself feels right). Each function returns an
  //    array of {set, work, effort, recovery} rows — the plan's own table
  //    schema (see e.g. Tue_pm's bike intervals in plan_data.json) — so a
  //    generated session prints identically to a built-in one. --
  function fmtMin(m){ return m + (m===1?' min':' mins'); }
  function pick(seed, arr){ return arr[seed % arr.length]; }
  function jitter(seed, base, spread){
    const offsets = [0, spread, -spread, Math.ceil(spread/2)];
    return Math.max(1, base + offsets[seed % offsets.length]);
  }

  function generateRun(focus, type, val, seed){
    if (focus === 'recovery'){
      const mins = type==='time' ? val : Math.round(val*7);
      return [
        { set:'1', work: fmtMin(jitter(seed,mins,3)), effort:'continuous easy jog — recovery effort', recovery:'–' },
      ];
    }
    if (focus === 'endurance'){
      const mins = type==='time' ? val : Math.round(val*6);
      return [
        { set:'1', work: pick(seed,['8 min','10 min','6 min']), effort:'easy jog warm-up' + (seed%2 ? ', drills' : ''), recovery:'–' },
        { set:'1', work: fmtMin(jitter(seed,mins-13,4)), effort:'steady continuous run — Zone 2 effort', recovery:'–' },
        { set:'1', work:'5 min', effort:'easy jog cool-down', recovery:'–' },
      ];
    }
    if (focus === 'tempo'){
      const work = pick(seed,[6,5,8]), rec = pick(seed,[2,1.5,3]);
      const avail = (type==='time' ? val : Math.round(val*5)) - 13;
      const reps = Math.max(2, Math.round(avail/(work+rec)));
      return [
        { set:'1', work:'10 min', effort:'easy run, drills', recovery:'–' },
        { set: reps+'x', work: work+' min', effort:'tempo pace effort', recovery: rec+' min easy jog' },
        { set:'1', work:'5 min', effort:'easy jog cool-down', recovery:'–' },
      ];
    }
    if (focus === 'vo2max'){
      const work = pick(seed,[2,3,1.5]), label = pick(seed,['5k pace','3k pace','5k pace']);
      const avail = (type==='time' ? val : Math.round(val*4.5)) - 13;
      const reps = Math.max(4, Math.round(avail/(work*2)));
      return [
        { set:'1', work: pick(seed,['10 min','12 min']), effort:'easy run, strides x4', recovery:'–' },
        { set: reps+'x', work: work+' min', effort:'@ ' + label, recovery: work+' min easy jog' },
        { set:'1', work:'5 min', effort:'easy jog cool-down', recovery:'–' },
      ];
    }
    // anaerobic
    const work = pick(seed,[30,20,45]), rec = pick(seed,[90,120,75]);
    const avail = (type==='time' ? val : 0) || 20;
    const reps = Math.max(6, Math.round((avail-13)/((work+rec)/60)));
    return [
      { set:'1', work: pick(seed,['10 min','12 min']), effort:'easy run, strides', recovery:'–' },
      { set: reps+'x', work: work+' sec', effort:'max effort', recovery: rec+' sec walk-jog' },
      { set:'1', work:'5 min', effort:'easy jog cool-down', recovery:'–' },
    ];
  }

  function generateSwim(focus, type, val, seed){
    const meters = type==='distance' ? val : Math.round(val*35);
    const warmDist = pick(seed,['200m','300m','250m']);
    if (focus === 'recovery') return [
      { set:'1', work: warmDist, effort:'easy mixed warm-up', recovery:'–' },
      { set:'1', work: Math.max(400, jitter(seed,meters-300,100))+'m', effort:'continuous, easy — focus on form', recovery:'–' },
      { set:'1', work:'100m', effort:'easy cool-down kick', recovery:'–' },
    ];
    if (focus === 'endurance'){
      const repDist = pick(seed,[150,200,100]);
      return [
        { set:'1', work: warmDist, effort:'mixed warm-up, kick', recovery:'–' },
        { set: Math.max(4, Math.round((meters-400)/repDist))+'x', work: repDist+'m', effort:'Zone 2 effort', recovery:'20 sec' },
        { set:'1', work:'200m', effort:'easy cool-down', recovery:'–' },
      ];
    }
    if (focus === 'tempo'){
      const repDist = pick(seed,[100,150,75]);
      return [
        { set:'1', work: warmDist, effort:'mixed warm-up, kick', recovery:'–' },
        { set: Math.max(4, Math.round((meters-400)/repDist))+'x', work: repDist+'m', effort:'threshold effort', recovery:'20 sec' },
        { set:'1', work:'200m', effort:'easy cool-down', recovery:'–' },
      ];
    }
    if (focus === 'vo2max'){
      const repDist = pick(seed,[50,75,50]);
      return [
        { set:'1', work:'300m', effort:'mixed warm-up, 4x25 build', recovery:'–' },
        { set: Math.max(6, Math.round((meters-400)/repDist))+'x', work: repDist+'m', effort:'best effort', recovery:'30 sec' },
        { set:'1', work:'200m', effort:'easy cool-down', recovery:'–' },
      ];
    }
    const repDist = pick(seed,[25,25,50]);
    return [
      { set:'1', work:'300m', effort:'mixed warm-up, 4x25 build', recovery:'–' },
      { set: Math.max(8, Math.round((meters-400)/repDist))+'x', work: repDist+'m', effort:'sprint', recovery:'45 sec' },
      { set:'1', work:'200m', effort:'easy cool-down', recovery:'–' },
    ];
  }

  // Zone % ranges match the Coach tab's own power-zone table (LTHR/FTP
  // reference). Road rides stay RPE/feel-based by design (no power meter on
  // the commute), so `ftp` is only ever passed for turbo sessions.
  const ZONE_PCT = { 1:[0, 0.55], 2:[0.56, 0.75], 4:[0.91, 1.05], 5:[1.06, 1.20], 6:[1.21, null] };
  function zoneWatts(ftp, zone){
    if (!ftp) return '';
    const [lo, hi] = ZONE_PCT[zone];
    if (zone === 1) return ' — up to ' + Math.round(ftp*hi) + 'W';
    if (hi == null) return ' — ' + Math.round(ftp*lo) + 'W+';
    return ' — ' + Math.round(ftp*lo) + '–' + Math.round(ftp*hi) + 'W';
  }

  function generateBike(focus, type, val, turbo, seed, ftp){
    const mins = type==='time' ? val : Math.round(val * (focus==='recovery'?4:focus==='endurance'?2.2:focus==='tempo'?1.8:1.6));
    const warmMin = turbo ? '5 min' : '10 min';
    if (focus === 'recovery') return [
      { set:'1', work: warmMin, effort:'easy spin, single-leg drills', recovery:'–' },
      { set:'1', work: fmtMin(jitter(seed,mins-15,5)), effort:'Zone 1 easy spin (<55% FTP' + zoneWatts(ftp,1) + ')', recovery:'–' },
      { set:'1', work:'5 min', effort:'easy spin cool-down', recovery:'–' },
    ];
    if (focus === 'endurance') return [
      { set:'1', work: warmMin, effort:'easy spin, single-leg drills', recovery:'–' },
      { set:'1', work: fmtMin(jitter(seed,mins-15,5)), effort:'Zone 2 steady effort (56-75% FTP' + zoneWatts(ftp,2) + ')', recovery:'–' },
      { set:'1', work:'5 min', effort:'easy spin cool-down', recovery:'–' },
    ];
    if (focus === 'tempo'){
      const work = pick(seed,[8,10,6]), rec = pick(seed,[4,5,3]);
      const reps = Math.max(2, Math.round((mins-15)/(work+rec)));
      return [
        { set:'1', work: warmMin, effort:'easy spin, drills', recovery:'–' },
        { set: reps+'x', work: work+' min', effort:'Zone 4 (91-105% FTP' + zoneWatts(ftp,4) + ')', recovery: rec+' min Zone 1' },
        { set:'1', work:'5 min', effort:'easy spin cool-down', recovery:'–' },
      ];
    }
    if (focus === 'vo2max'){
      const work = pick(seed,[3,2,4]), rec = pick(seed,[3,2,4]);
      const reps = Math.max(4, Math.round((mins-15)/(work+rec)));
      return [
        { set:'1', work: warmMin, effort:'easy spin, drills', recovery:'–' },
        { set: reps+'x', work: work+' min', effort:'Zone 5 (106-120% FTP' + zoneWatts(ftp,5) + ')', recovery: rec+' min Zone 1' },
        { set:'1', work:'5 min', effort:'easy spin cool-down', recovery:'–' },
      ];
    }
    const work = pick(seed,[30,20,45]), rec = pick(seed,[4,5,3]);
    const reps = Math.max(6, Math.round((mins-15)/(rec+work/60)));
    return [
      { set:'1', work: warmMin, effort:'easy spin, drills', recovery:'–' },
      { set: reps+'x', work: work+' sec', effort:'Zone 6 max effort (>121% FTP' + zoneWatts(ftp,6) + ')', recovery: rec+' min easy spin' },
      { set:'1', work:'5 min', effort:'easy spin cool-down', recovery:'–' },
    ];
  }

  function generateSC(val, seed){
    const sets = Math.max(2, Math.round((val-10)/9));
    const blockA = pick(seed, ['8-10 squats, 10 each leg step-ups, 12 single-leg RDL', '10 goblet squats, 12 walking lunges each leg, 10 single-leg RDL']);
    const blockB = pick(seed, ['45 sec plank, 12 back extensions, 15 calf raises', '30 sec side plank each side, 12 back extensions, 15 calf raises']);
    return [
      { set:'1', work: pick(seed,['8 min','10 min']), effort:'mobility + activation (band walks, glute bridge)', recovery:'–' },
      { set: sets+'x', work: blockA, effort:'controlled tempo', recovery:'60 sec' },
      { set: sets+'x', work: blockB, effort:'controlled tempo', recovery:'60 sec' },
      { set:'1', work:'5 min', effort:'stretch — quads, hips, calves', recovery:'–' },
    ];
  }

  function generateBrick(focus, type, val, seed){
    const bikeMins = Math.round((type==='time'?val:val*3) * 0.65);
    const runMins = Math.round((type==='time'?val:val*3) * 0.35);
    const bikeRows = generateBike(focus==='endurance'?'endurance':focus, 'time', bikeMins, false, seed);
    const runRows = generateRun(focus==='endurance'?'endurance':'tempo', 'time', runMins, seed);
    const bikeMain = bikeRows[1] || bikeRows[0];
    const runMain = runRows[1] || runRows[0];
    return [
      { set:'Bike', work: bikeMain.work, effort: bikeMain.effort, recovery: bikeMain.recovery },
      { set:'T1', work:'–', effort:'quick transition — helmet off, shoes on', recovery:'–' },
      { set:'Run', work: runMain.work, effort: 'straight off the bike — ' + runMain.effort, recovery: runMain.recovery },
    ];
  }

  function generateSession(activity, focus, type, val, seed, ftp){
    if (activity === 'run') return generateRun(focus, type, val, seed);
    if (activity === 'swim') return generateSwim(focus, type, val, seed);
    if (activity === 'bike-road') return generateBike(focus, type, val, false, seed);
    if (activity === 'bike-turbo') return generateBike(focus, type, val, true, seed, ftp);
    if (activity === 'sc') return generateSC(val, seed);
    if (activity === 'brick') return generateBrick(focus, type, val, seed);
  }

  // -- state + DOM wiring --
  const cwState = { activity:null, focus:null, targetType:'time', targetValue:45, slotWeek:null, slotKey:null, rerollSeed:0, lastTable:null };

  const cwActivityPillsEl = document.getElementById('cwActivityPills');
  const cwFocusPillsEl = document.getElementById('cwFocusPills');
  const cwTargetSegEl = document.getElementById('cwTargetSeg');
  const cwTargetValueEl = document.getElementById('cwTargetValue');
  const cwTargetUnitEl = document.getElementById('cwTargetUnit');
  const cwGenBtnEl = document.getElementById('cwGenBtn');
  const cwPreviewEl = document.getElementById('cwPreview');
  const cwFtpFieldEl = document.getElementById('cwFtpField');
  const cwFtpValueEl = document.getElementById('cwFtpValue');

  cwFtpValueEl.addEventListener('input', () => {
    const v = Number(cwFtpValueEl.value) || null;
    settings.ftp = v;
    persistSettings();
  });

  function cwToast(msg){
    const t = document.getElementById('cwToast');
    t.textContent = msg;
    t.classList.add('show');
    clearTimeout(cwToast._t);
    cwToast._t = setTimeout(() => t.classList.remove('show'), 2200);
  }

  cwActivityPillsEl.querySelectorAll('.cw-pill').forEach(p => {
    p.addEventListener('click', () => {
      cwActivityPillsEl.querySelectorAll('.cw-pill').forEach(x => x.classList.remove('active'));
      p.classList.add('active');
      cwState.activity = p.dataset.val;
      cwState.focus = null;
      cwRenderFocusPills();
      cwUpdateTargetOptions();
      cwPreviewEl.hidden = true;
      cwFtpFieldEl.hidden = p.dataset.val !== 'bike-turbo';
      if (p.dataset.val === 'bike-turbo' && settings.ftp) cwFtpValueEl.value = settings.ftp;
    });
  });

  function cwRenderFocusPills(){
    cwFocusPillsEl.innerHTML = '';
    const opts = FOCUS_BY_ACTIVITY[cwState.activity] || [];
    opts.forEach((key, i) => {
      const b = document.createElement('button');
      b.className = 'cw-pill';
      b.dataset.val = key;
      b.textContent = FOCUS_LABEL[key];
      if (i === 0) { b.classList.add('active'); cwState.focus = key; }
      b.addEventListener('click', () => {
        cwFocusPillsEl.querySelectorAll('.cw-pill').forEach(x => x.classList.remove('active'));
        b.classList.add('active');
        cwState.focus = key;
      });
      cwFocusPillsEl.appendChild(b);
    });
  }

  function cwUpdateTargetOptions(){
    const distanceCapable = ['swim','bike-road','bike-turbo','run','brick'].includes(cwState.activity);
    const distBtn = cwTargetSegEl.querySelector('[data-val="distance"]');
    distBtn.disabled = !distanceCapable;
    if (!distanceCapable && cwState.targetType === 'distance') cwSetTargetType('time');
    cwUpdateUnit();
  }
  function cwSetTargetType(t){
    cwState.targetType = t;
    cwTargetSegEl.querySelectorAll('button').forEach(b => b.classList.toggle('active', b.dataset.val === t));
    cwUpdateUnit();
  }
  cwTargetSegEl.querySelectorAll('button').forEach(b => {
    b.addEventListener('click', () => { if (!b.disabled) cwSetTargetType(b.dataset.val); });
  });
  function cwUpdateUnit(){
    if (cwState.targetType === 'time') { cwTargetUnitEl.textContent = 'min'; return; }
    cwTargetUnitEl.textContent = cwState.activity === 'swim' ? 'm' : 'km';
  }
  cwTargetValueEl.addEventListener('input', () => { cwState.targetValue = Number(cwTargetValueEl.value) || 0; });

  function cwRenderPreview(seed){
    const ftpForGen = cwState.activity === 'bike-turbo' ? settings.ftp : null;
    const rows = generateSession(cwState.activity, cwState.focus, cwState.targetType, cwState.targetValue, seed, ftpForGen);
    cwState.lastTable = rows;
    document.getElementById('cwPreviewTitle').innerHTML =
      ACTIVITY_ICON[cwState.activity] + ' ' + ACTIVITY_LABEL[cwState.activity] +
      '<span class="cw-focus-tag' + (cwState.focus==='vo2max'||cwState.focus==='anaerobic'?' hot':'') + '">' + FOCUS_LABEL[cwState.focus] + '</span>';
    document.getElementById('cwPreviewSub').textContent =
      'Target: ' + cwState.targetValue + (cwState.targetType==='time' ? ' mins' : (cwState.activity==='swim'?'m':'km')) + ' — generated as a starting point, not prescriptive.';
    // Same buildSessionTable() the Plan tab uses for its own sessions, so a
    // generated session previews in exactly the same table shape it'll
    // actually appear in once saved.
    const host = document.getElementById('cwSessTable');
    host.innerHTML = '';
    host.appendChild(buildSessionTable(rows));
    cwPreviewEl.hidden = false;
  }

  cwGenBtnEl.addEventListener('click', () => {
    if (!cwState.activity) { cwToast('Pick an activity first'); return; }
    cwState.rerollSeed = 0;
    cwRenderPreview(cwState.rerollSeed);
    cwPreviewEl.scrollIntoView({ behavior:'smooth', block:'nearest' });
  });
  document.getElementById('cwRerollBtn').addEventListener('click', () => {
    cwState.rerollSeed += 1;
    cwRenderPreview(cwState.rerollSeed);
    cwToast('Re-rolled');
  });
  document.getElementById('cwDiscardBtn').addEventListener('click', () => {
    cwPreviewEl.hidden = true;
    cwToast('Discarded');
  });
  document.querySelectorAll('input[name="cwSaveMode"]').forEach(r => {
    r.addEventListener('change', () => {
      document.querySelectorAll('.cw-choice').forEach(c => c.classList.remove('active'));
      r.closest('.cw-choice').classList.add('active');
    });
  });
  document.getElementById('cwSaveBtn').addEventListener('click', () => {
    if (!cwState.lastTable || !cwState.slotKey) return;
    const mode = document.querySelector('input[name="cwSaveMode"]:checked').value;
    settings.customSessions = settings.customSessions || {};
    settings.customSessions[slotKeyStr(cwState.slotWeek, cwState.slotKey)] = {
      mode,
      session: {
        activity: cwState.activity, focus: cwState.focus,
        targetType: cwState.targetType, targetValue: cwState.targetValue,
        table: cwState.lastTable,
      },
      savedAt: new Date().toISOString(),
    };
    persistSettings();
    if (cwState.slotWeek === currentWeek) renderWeek();
    cwPreviewEl.hidden = true;
    renderCustomTab();
    cwToast(mode === 'overwrite' ? 'Saved — replaced today’s planned session' : 'Saved — added alongside today’s plan');
  });

  function renderCustomTab(){
    const slot = resolveTodaySlot();
    if (!cwState.slotKey || cwState.slotWeek !== slot.weekN || !slot.candidates.includes(cwState.slotKey)) {
      cwState.slotWeek = slot.weekN;
      cwState.slotKey = slot.candidates[0] || null;
    }
    const host = document.getElementById('cwSlotCard');
    if (!slot.candidates.length) {
      host.innerHTML = '<div class="cw-slot-head">Today</div><div class="cw-slot-main">No matching day found</div>' +
        '<div class="cw-slot-sub">Couldn’t match today’s weekday to Week ' + slot.weekN + ' of the plan.</div>';
      return;
    }
    const w = slot.week;
    const dl = dayLabels[cwState.slotKey];
    const custom = getCustom(slot.weekN, cwState.slotKey);
    const existing = w.days[cwState.slotKey];

    let html = '<div class="cw-slot-head">' + (slot.usingCalendar ? 'Today' : 'Today — no start date set, using currently viewed Week ' + slot.weekN) + '</div>';
    html += '<div class="cw-slot-main">Week ' + slot.weekN + ' · ' + dl[0] + (dl[1] ? ' (' + dl[1] + ')' : '') + '</div>';

    if (slot.candidates.length > 1) {
      html += '<div class="cw-slot-pick"><select id="cwSlotPick">' +
        slot.candidates.map(k => '<option value="'+k+'"' + (k===cwState.slotKey?' selected':'') + '>' + dayLabels[k][1] + '</option>').join('') +
        '</select></div>';
    }

    if (custom) {
      html += '<div class="cw-existing">' +
        (custom.mode==='overwrite' ? 'This slot is currently <b>overwritten</b> by a custom ' : 'A custom session is currently <b>added alongside</b> the planned ') +
        ACTIVITY_LABEL[custom.session.activity] + ' session.' +
        '<div><button type="button" class="cw-remove-btn" id="cwRemoveBtn">Remove custom session</button></div></div>';
    } else if (existing) {
      html += '<div class="cw-existing">Currently planned: <b>' + existing.title + '</b> (' + existing.duration + ')</div>';
    }

    host.innerHTML = html;

    const pickEl = document.getElementById('cwSlotPick');
    if (pickEl) pickEl.addEventListener('change', () => { cwState.slotKey = pickEl.value; renderCustomTab(); });
    const removeBtn = document.getElementById('cwRemoveBtn');
    if (removeBtn) removeBtn.addEventListener('click', () => {
      delete settings.customSessions[slotKeyStr(slot.weekN, cwState.slotKey)];
      persistSettings();
      if (slot.weekN === currentWeek) renderWeek();
      renderCustomTab();
      cwToast('Removed');
    });
  }

  // ---------- block review ----------
  function computeReview(){
    let total = 0, done = 0, rpeSum = 0, rpeCount = 0;
    const phases = {1:{total:0,done:0,rpeSum:0,rpeCount:0},2:{total:0,done:0,rpeSum:0,rpeCount:0},3:{total:0,done:0,rpeSum:0,rpeCount:0},4:{total:0,done:0,rpeSum:0,rpeCount:0}};
    weeks.forEach(w => {
      dayOrder.forEach(key => {
        const d = w.days[key];
        if (!d || d.optional || d.discipline === 'rest') return;
        const entry = getEntry(w.n, key);
        total++; phases[w.phase].total++;
        if (entry.done) { done++; phases[w.phase].done++; }
        if (typeof entry.rpe === 'number') {
          rpeSum += entry.rpe; rpeCount++;
          phases[w.phase].rpeSum += entry.rpe; phases[w.phase].rpeCount++;
        }
      });
    });
    return { completion: total ? done/total : 0, avgRpe: rpeCount ? rpeSum/rpeCount : null, rpeCount, phases };
  }

  function recommendationHTML(review){
    if (review.rpeCount < 6) {
      return `Not enough effort ratings yet — rate a handful of sessions on the Plan tab (tap a number 1–10 under any session) and a real recommendation will appear here, built from how this block actually felt.`;
    }
    const c = review.completion, r = review.avgRpe;
    if (c < 0.6) {
      return `<b>Adherence was the limiter, not fitness.</b> Only ${Math.round(c*100)}% of sessions were completed this block. Before changing intensity next time, simplify: lock in just the fixed anchors — the Tuesday commute, Thursday and Sunday swims, and Saturday parkrun — as the non-negotiable minimum, and treat everything else as a bonus.`;
    }
    if (r >= 8) {
      return `<b>This block ran hot</b> — average effort was ${r.toFixed(1)}/10. Next rotation: keep Foundation at the full 4 weeks rather than compressing it, and cap the top end a little short of where this block peaked (Saturday's long run and Sunday's ride/swim) rather than pushing further.`;
    }
    if (r <= 6.5 && c >= 0.85) {
      return `<b>You had headroom</b> — ${Math.round(c*100)}% completed at an average effort of ${r.toFixed(1)}/10. Next rotation: compress Foundation to 2–3 weeks, bring Week 10's Olympic-distance ride forward a couple of weeks, and grow the Sunday swim distance faster — you're ready to push the 70.3 base harder.`;
    }
    return `<b>This load suited you well</b> — ${Math.round(c*100)}% completed at an average effort of ${r.toFixed(1)}/10. Repeat the block close to as-is: a small nudge to Saturday's peak long run and the Sunday swim distance is enough progression for next time.`;
  }

  function renderCoach(){
    eventToggleEl.checked = settings.eventEnabled;
    eventFieldsEl.hidden = !settings.eventEnabled;
    eventDateEl.value = settings.eventDate || '';
    eventTypeEl.value = settings.eventType || 'hm';
    manualStartEl.value = settings.manualStart || '';

    eventBannerEl.innerHTML = '';
    if (settings.eventEnabled && settings.eventDate) {
      const wk = weeksToEventFor(settings.eventType);
      const raceRange = weekDateRange(wk);
      const w1 = weekDateRange(1);
      const banner = document.createElement('div');
      banner.className = 'event-banner';
      if (raceRange) {
        const today = new Date();
        const passed = today > addDays(raceRange.end, 1);
        if (passed) {
          banner.innerHTML = `<b>This block's race has passed</b> (${fmtDate(raceRange.start)}). Time to set your next event above and start a new rotation — the Block review below will help shape it.`;
        } else {
          banner.innerHTML = `Week 1 begins <b>${fmtDate(w1.start)}</b>, with race day landing on <b>${fmtDate(raceRange.start)}</b>. Calendar dates are now shown against every week on the Plan tab.`;
        }
        eventBannerEl.appendChild(banner);
      }
    } else {
      const w16 = weekByN(16);
      const relevantKeys = dayOrder.filter(k => w16.days[k] && !w16.days[k].optional);
      const doneCount = relevantKeys.filter(k => getEntry(16, k).done).length;
      if (relevantKeys.length && doneCount === relevantKeys.length) {
        const banner = document.createElement('div');
        banner.className = 'event-banner';
        banner.innerHTML = `<b>Week 16 is complete</b> — you've finished the rotation. Set your next event above, or just start back at Week 1 when you're ready.`;
        eventBannerEl.appendChild(banner);
      }
    }

    const review = computeReview();
    reviewStatsEl.innerHTML =
      '<div class="stat-tile"><div class="stat-num mono">' + Math.round(review.completion * 100) + '%</div><div class="stat-label">Sessions completed</div></div>' +
      '<div class="stat-tile"><div class="stat-num mono">' + (review.avgRpe != null ? review.avgRpe.toFixed(1) : '–') + '</div><div class="stat-label">Avg effort (' + review.rpeCount + ' rated)</div></div>';

    phaseBarsEl.innerHTML = '';
    Object.keys(phaseNames).forEach(p => {
      const ph = review.phases[p];
      const pct = ph.total ? Math.round(ph.done / ph.total * 100) : 0;
      const row = document.createElement('div');
      row.className = 'phase-bar-row';
      row.innerHTML =
        '<span class="pbr-name">' + phaseNames[p] + '</span>' +
        '<span class="phase-bar-track"><span class="phase-bar-fill" style="width:' + pct + '%"></span></span>' +
        '<span class="phase-bar-rpe mono">' + (ph.rpeCount ? (ph.rpeSum / ph.rpeCount).toFixed(1) : '–') + '</span>';
      phaseBarsEl.appendChild(row);
    });

    recommendBoxEl.innerHTML = recommendationHTML(review);
  }

  function buildNutrition(){
    nutListEl.innerHTML = '';
    nutrition.forEach(item => {
      const card = document.createElement('div');
      card.className = 'nut-card';
      card.innerHTML =
        '<h3>' + item.name + '</h3>' +
        '<p class="nut-recipe">' + item.recipe + '</p>' +
        '<div class="nut-row">' +
          '<span><b>Best for:</b> ' + item.use + '</span>' +
          '<span><b>Pros:</b> ' + item.pros + '</span>' +
          '<span><b>Cons:</b> ' + item.cons + '</span>' +
        '</div>' +
        '<div class="nut-carbs mono">' + item.carbs + '</div>';
      nutListEl.appendChild(card);
    });
  }

  // ---------- dated schedule (imported plan_YYYY-MM.json) ----------
  // Stored inside the existing JSONB blob as settings.datedPlan =
  //   { sessions: { [id]: session }, progress: { [id]: {done, rpe} }, imports: [...] }
  // so no Supabase schema change is needed. Progress is keyed by session id,
  // which is what lets a re-import update a session without losing its tick.
  // <<DATED-PURE-START>>
  const DATED_DISCS = ['run','bike','swim','sc','brick','rest'];
  function isoOf(d){ return d.getFullYear() + '-' + String(d.getMonth()+1).padStart(2,'0') + '-' + String(d.getDate()).padStart(2,'0'); }
  function validIso(s){
    if (typeof s !== 'string' || !/^\d{4}-\d{2}-\d{2}$/.test(s)) return false;
    const d = new Date(s + 'T00:00:00');
    return !isNaN(d.getTime()) && isoOf(d) === s;
  }
  function dstr(v, max){ return (v === undefined || v === null) ? '' : String(v).slice(0, max || 500); }
  function validateDatedPlan(raw){
    const errors = [], sessions = [];
    if (!raw || typeof raw !== 'object' || Array.isArray(raw)) return { errors:['File is not a plan object.'], sessions:[] };
    if (raw.schema !== 1) errors.push('Unsupported or missing "schema" (expected 1).');
    const list = Array.isArray(raw.sessions) ? raw.sessions : [];
    if (!list.length) errors.push('"sessions" must be a non-empty list.');
    const seen = new Set();
    list.forEach((s, i) => {
      const tag = 'Session ' + (i + 1) + (s && s.id ? ' (' + dstr(s.id, 60) + ')' : '');
      if (!s || typeof s !== 'object') { errors.push(tag + ': not an object.'); return; }
      const id = dstr(s.id, 100).trim();
      if (!id) errors.push(tag + ': missing id.');
      else if (seen.has(id)) errors.push(tag + ': duplicate id.');
      seen.add(id);
      if (!validIso(s.date)) errors.push(tag + ': date must be a real YYYY-MM-DD.');
      if (!DATED_DISCS.includes(s.discipline)) errors.push(tag + ': discipline must be one of ' + DATED_DISCS.join('/') + '.');
      if (!dstr(s.title).trim()) errors.push(tag + ': missing title.');
      let table = [];
      if (s.table !== undefined && s.table !== null) {
        if (!Array.isArray(s.table)) errors.push(tag + ': table must be a list.');
        else table = s.table.map(r => ({
          set: dstr(r && r.set, 60) || '–', work: dstr(r && r.work, 120) || '–',
          effort: dstr(r && r.effort, 200) || '–', recovery: dstr(r && r.recovery, 120) || '–',
        }));
      }
      sessions.push({
        id, date: s.date, slot: dstr(s.slot, 30), order: (typeof s.order === 'number' ? s.order : null),
        discipline: s.discipline, title: dstr(s.title, 200), detail: dstr(s.detail, 1000),
        duration: dstr(s.duration, 40) || '—', table, optional: !!s.optional, tag: s.tag === 'race' ? 'race' : '',
      });
    });
    let from = null, to = null;
    if (!errors.length) {
      const dates = sessions.map(s => s.date).sort();
      from = dates[0]; to = dates[dates.length - 1];
      const rg = raw.range;
      if (rg && typeof rg === 'object' && (rg.from !== undefined || rg.to !== undefined)) {
        if (!validIso(rg.from) || !validIso(rg.to) || rg.from > rg.to) errors.push('"range" needs valid from/to dates with from <= to.');
        else if (from < rg.from || to > rg.to) errors.push('Some sessions fall outside "range".');
        else { from = rg.from; to = rg.to; }
      }
    }
    return { errors, sessions, from, to, planId: dstr(raw.plan_id, 100), title: dstr(raw.title, 120) };
  }
  // Merge by id. Existing sessions dated inside [from, to] that are absent
  // from the file are removed (that is how dropped sessions disappear);
  // everything outside the range is left alone.
  function mergeDatedPlan(existing, v){
    const cur = (existing && existing.sessions) || {};
    const prog = (existing && existing.progress) || {};
    const next = {}, nextProg = {};
    const added = [], updated = [], unchanged = [], removed = [];
    const incoming = {};
    v.sessions.forEach(s => { incoming[s.id] = s; });
    Object.keys(cur).forEach(id => {
      if (incoming[id]) return;
      const s = cur[id];
      if (s.date >= v.from && s.date <= v.to) { removed.push(s); return; }
      next[id] = s;
      if (prog[id]) nextProg[id] = prog[id];
    });
    v.sessions.forEach(s => {
      const old = cur[s.id];
      if (!old) added.push(s);
      else if (JSON.stringify(old) !== JSON.stringify(s)) updated.push(s);
      else unchanged.push(s);
      next[s.id] = s;
      if (prog[s.id]) nextProg[s.id] = prog[s.id];
    });
    return { sessions: next, progress: nextProg, added, updated, removed, unchanged };
  }
  // <<DATED-PURE-END>>

  const SLOT_RANK = { morning:1, am:1, day:2, lunch:3, midday:3, pm:4, afternoon:4, evening:5, eve:5 };
  const schKickerEl = document.getElementById('schKicker');
  const schTitleEl = document.getElementById('schTitle');
  const schDatesEl = document.getElementById('schDates');
  const schProgressRowEl = document.getElementById('schProgressRow');
  const schFillEl = document.getElementById('schFill');
  const schFillLabelEl = document.getElementById('schFillLabel');
  const schNavEl = document.getElementById('schNav');
  const schListEl = document.getElementById('schList');
  const schPreviewEl = document.getElementById('schPreview');
  const schLogEl = document.getElementById('schLog');
  const schPanelEl = document.getElementById('schImportPanel');
  let schWeekStart = null;   // ISO date of the Monday being shown
  let schPending = null;     // { v, m } awaiting confirmation

  function getDated(){
    const p = settings.datedPlan;
    return (p && p.sessions) ? p : { sessions:{}, progress:{}, imports:[], dayNotes:{} };
  }
  function ensureDated(){
    if (!settings.datedPlan || !settings.datedPlan.sessions) settings.datedPlan = { sessions:{}, progress:{}, imports:[], dayNotes:{} };
    const dp = settings.datedPlan;
    dp.progress = dp.progress || {}; dp.dayNotes = dp.dayNotes || {}; dp.imports = dp.imports || [];
    return dp;
  }

  // Per-session log: { done, rpe, status, tags, note }. status/tags/note are the
  // free-text "notes for the PT" layer; everything is keyed by session id.
  const SCH_STATUSES = [['partial','Partial'], ['skipped','Skipped'], ['swapped','Swapped']];
  const SCH_TAGS = [['knee','Knee niggle'], ['tired','Tired / heavy legs'], ['sick','Unwell'], ['no-time','Short on time'], ['strong','Felt strong']];
  const SCH_TAG_LABEL = Object.fromEntries(SCH_TAGS);
  function normProg(v){
    const e = normalizeEntry(v);
    const o = (v && typeof v === 'object') ? v : {};
    e.status = SCH_STATUSES.some(x => x[0] === o.status) ? o.status : '';
    if (e.done && e.status === 'skipped') e.status = '';
    e.tags = Array.isArray(o.tags) ? o.tags.filter(t => SCH_TAG_LABEL[t]) : [];
    e.note = typeof o.note === 'string' ? o.note : '';
    return e;
  }
  function hasLog(v){ const e = normProg(v); return !!(e.done || e.rpe !== null || e.status || e.tags.length || e.note.trim()); }
  function mondayOf(iso){ const d = parseDate(iso); return isoOf(addDays(d, -((d.getDay() + 6) % 7))); }
  function datedRange(){
    const dates = Object.values(getDated().sessions).map(s => s.date).sort();
    return dates.length ? { first: dates[0], last: dates[dates.length - 1], count: dates.length } : null;
  }
  function defaultSchWeek(){
    const r = datedRange();
    if (!r) return null;
    const today = isoOf(new Date());
    return mondayOf(today < r.first ? r.first : (today > r.last ? r.last : today));
  }
  function sessionRank(s){ return s.order !== null && s.order !== undefined ? s.order : (SLOT_RANK[(s.slot || '').toLowerCase()] || 9); }

  const schOpenNotes = new Set();   // session ids whose notes editor is open
  const schOpenDays = new Set();    // ISO dates whose day-note editor is open
  let schFocus = null;              // 'n:<id>' or 'd:<iso>' to focus after the next render

  function schWrite(id, patch, rerender){
    const dp = ensureDated();
    const e = normProg(dp.progress[id]);
    Object.assign(e, patch);
    if (patch.status === 'skipped') e.done = false;          // marking skipped unticks
    else if (e.done && e.status === 'skipped') e.status = '';  // ticking clears skipped
    if (hasLog(e)) dp.progress[id] = e; else delete dp.progress[id];
    if (rerender) renderSchedule();
    persistSettings();
    schRefreshExport();
  }
  function schSetProgress(id, patch){ schWrite(id, patch, true); }
  function schWriteDay(iso, text){
    const dp = ensureDated();
    if (text.trim()) dp.dayNotes[iso] = text; else delete dp.dayNotes[iso];
    persistSettings();
    schRefreshExport();
  }

  function schNoteArea(value, max, label, focusKey, onInput){
    const ta = document.createElement('textarea');
    ta.className = 'sch-note-input';
    ta.maxLength = max;
    ta.value = value;
    ta.placeholder = 'How did it go? Knee, pace, why you skipped or swapped…';
    ta.setAttribute('aria-label', label);
    ta.addEventListener('input', () => onInput(ta.value));
    if (schFocus === focusKey) { schFocus = null; setTimeout(() => ta.focus(), 0); }
    return ta;
  }
  function schChip(text, active, onClick){
    const b = document.createElement('button');
    b.type = 'button'; b.className = 'sch-chip' + (active ? ' active' : ''); b.textContent = text;
    b.setAttribute('aria-pressed', active ? 'true' : 'false');
    b.addEventListener('click', onClick);
    return b;
  }
  function schNotesBlock(s, entry){
    const wrap = document.createElement('div'); wrap.className = 'sch-notes';
    const open = schOpenNotes.has(s.id);
    const has = !!(entry.status || entry.tags.length || entry.note.trim());
    const btn = document.createElement('button');
    btn.type = 'button'; btn.className = 'sch-notes-toggle';
    btn.textContent = open ? 'Hide notes' : (has ? 'Edit notes' : 'Add notes');
    btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    btn.addEventListener('click', () => {
      if (open) schOpenNotes.delete(s.id); else { schOpenNotes.add(s.id); schFocus = 'n:' + s.id; }
      renderSchedule();
    });
    wrap.appendChild(btn);
    if (!open) {
      if (entry.tags.length) { const p = document.createElement('p'); p.className = 'sch-tags'; p.textContent = entry.tags.map(t => SCH_TAG_LABEL[t]).join(' · '); wrap.appendChild(p); }
      if (entry.note.trim()) { const p = document.createElement('p'); p.className = 'sch-note-text'; p.textContent = entry.note; wrap.appendChild(p); }
      return wrap;
    }
    const l1 = document.createElement('div'); l1.className = 'sch-chip-label'; l1.textContent = 'What happened'; wrap.appendChild(l1);
    const row1 = document.createElement('div'); row1.className = 'sch-chips';
    SCH_STATUSES.forEach(([k, label]) => row1.appendChild(schChip(label, entry.status === k, () => {
      const next = entry.status === k ? '' : k;
      schSetProgress(s.id, next === 'skipped' ? { status: next, done: false } : { status: next });
    })));
    wrap.appendChild(row1);
    const l2 = document.createElement('div'); l2.className = 'sch-chip-label'; l2.textContent = 'Tags'; wrap.appendChild(l2);
    const row2 = document.createElement('div'); row2.className = 'sch-chips';
    SCH_TAGS.forEach(([k, label]) => row2.appendChild(schChip(label, entry.tags.includes(k), () => {
      schSetProgress(s.id, { tags: entry.tags.includes(k) ? entry.tags.filter(t => t !== k) : entry.tags.concat([k]) });
    })));
    wrap.appendChild(row2);
    wrap.appendChild(schNoteArea(entry.note, 2000, 'Notes for ' + s.title, 'n:' + s.id, v => schWrite(s.id, { note: v }, false)));
    return wrap;
  }
  function schDayNoteBlock(iso, dp){
    const note = (dp.dayNotes || {})[iso] || '';
    const open = schOpenDays.has(iso);
    const wrap = document.createElement('div'); wrap.className = 'sch-notes sch-daynote';
    const btn = document.createElement('button');
    btn.type = 'button'; btn.className = 'sch-notes-toggle';
    btn.textContent = open ? 'Hide day note' : (note.trim() ? 'Edit day note' : '+ Day note');
    btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    btn.addEventListener('click', () => {
      if (open) schOpenDays.delete(iso); else { schOpenDays.add(iso); schFocus = 'd:' + iso; }
      renderSchedule();
    });
    wrap.appendChild(btn);
    if (open) wrap.appendChild(schNoteArea(note, 1000, 'Day note for ' + iso, 'd:' + iso, v => schWriteDay(iso, v)));
    else if (note.trim()) { const p = document.createElement('p'); p.className = 'sch-note-text'; p.textContent = note; wrap.appendChild(p); }
    return wrap;
  }

  function schCard(s, entry){
    const card = document.createElement('div');
    card.className = 'day-card' + (entry.done ? ' done' : '') + (entry.status === 'skipped' && !entry.done ? ' skipped' : '') + (s.optional ? ' optional' : '');
    card.style.setProperty('--bar-color', 'var(--' + s.discipline + ')');
    const meta = document.createElement('div');
    meta.className = 'day-meta';
    const dn = document.createElement('span'); dn.className = 'dname'; dn.textContent = s.slot || '';
    meta.appendChild(dn);
    const body = document.createElement('div');
    body.className = 'day-body';
    const top = document.createElement('div'); top.className = 'day-toprow';
    const left = document.createElement('div'); left.style.minWidth = '0';
    const badge = document.createElement('span');
    badge.className = 'badge';
    badge.style.setProperty('--badge-bg', 'var(--' + s.discipline + '-soft)');
    badge.style.setProperty('--badge-fg', 'var(--' + s.discipline + ')');
    badge.textContent = DISC_LABEL[s.discipline] + (s.optional ? ' · optional' : '');
    const title = document.createElement('p');
    title.className = 'day-title' + (s.tag === 'race' ? ' race' : '');
    title.textContent = s.title;
    const brow = document.createElement('div'); brow.className = 'badge-row';
    brow.appendChild(badge);
    if (entry.status) { const sp = document.createElement('span'); sp.className = 'sch-status st-' + entry.status; sp.textContent = (SCH_STATUSES.find(x => x[0] === entry.status) || [0, entry.status])[1]; brow.appendChild(sp); }
    left.appendChild(brow);
    left.appendChild(title);
    const right = document.createElement('div');
    right.style.cssText = 'display:flex;flex-direction:column;align-items:flex-end;gap:8px;flex:0 0 auto;';
    const dur = document.createElement('div'); dur.className = 'day-dur mono'; dur.textContent = s.duration;
    const cb = document.createElement('input');
    cb.type = 'checkbox'; cb.className = 'check'; cb.checked = entry.done;
    cb.setAttribute('aria-label', 'Mark done: ' + s.title);
    cb.addEventListener('change', () => schSetProgress(s.id, { done: cb.checked }));
    right.appendChild(dur); right.appendChild(cb);
    top.appendChild(left); top.appendChild(right);
    body.appendChild(top);
    if (s.detail) { const dt = document.createElement('p'); dt.className = 'day-detail'; dt.textContent = s.detail; body.appendChild(dt); }
    if (s.table && s.table.length) body.appendChild(buildSessionTable(s.table));
    if (s.discipline !== 'rest') {
      const row = document.createElement('div'); row.className = 'rpe-row';
      const label = document.createElement('span'); label.className = 'rpe-label'; label.textContent = 'Effort';
      const pills = document.createElement('div'); pills.className = 'rpe-pills';
      for (let i = 1; i <= 10; i++) {
        const b = document.createElement('button');
        b.type = 'button'; b.className = 'rpe-pill' + (entry.rpe === i ? ' active' : ''); b.textContent = String(i);
        b.setAttribute('aria-label', 'Effort ' + i + ' out of 10');
        b.addEventListener('click', () => schSetProgress(s.id, { rpe: entry.rpe === i ? null : i }));
        pills.appendChild(b);
      }
      row.appendChild(label); row.appendChild(pills); body.appendChild(row);
    }
    body.appendChild(schNotesBlock(s, entry));
    card.appendChild(meta); card.appendChild(body);
    return card;
  }

  function renderSchedule(){
    const dp = getDated();
    const r = datedRange();
    schListEl.innerHTML = '';
    if (!r) {
      schKickerEl.textContent = 'Dated schedule';
      schTitleEl.textContent = 'No plan imported';
      schDatesEl.textContent = '';
      schProgressRowEl.hidden = true; schNavEl.hidden = true;
      const note = document.createElement('div');
      note.className = 'intro-note';
      note.textContent = 'Import a monthly plan file below to see your dated sessions here. The 16-week rotation on the Plan tab is unaffected.';
      schListEl.appendChild(note);
    } else {
      if (!schWeekStart) schWeekStart = defaultSchWeek();
      const start = parseDate(schWeekStart), end = addDays(start, 6);
      const last = (dp.imports || [])[(dp.imports || []).length - 1];
      schKickerEl.textContent = (last && (last.title || last.plan_id)) || 'Dated schedule';
      schTitleEl.textContent = 'Week of ' + fmtDate(start);
      schDatesEl.textContent = fmtDate(start) + ' – ' + fmtDate(end) + ' · plan covers ' + fmtDate(parseDate(r.first)) + ' – ' + fmtDate(parseDate(r.last));
      schNavEl.hidden = false;
      const todayIso = isoOf(new Date());
      const byDate = {};
      Object.values(dp.sessions).forEach(s => { (byDate[s.date] = byDate[s.date] || []).push(s); });
      let total = 0, done = 0;
      for (let i = 0; i < 7; i++) {
        const d = addDays(start, i), iso = isoOf(d);
        const h = document.createElement('div');
        h.className = 'sch-day-h' + (iso === todayIso ? ' today' : '');
        h.textContent = d.toLocaleDateString(undefined, { weekday:'short', day:'numeric', month:'short' });
        if (iso === todayIso) { const t = document.createElement('span'); t.className = 'sch-today-tag'; t.textContent = 'Today'; h.appendChild(t); }
        schListEl.appendChild(h);
        const items = (byDate[iso] || []).slice().sort((a, b) => (sessionRank(a) - sessionRank(b)) || (a.id < b.id ? -1 : 1));
        if (!items.length) { const e = document.createElement('p'); e.className = 'sch-empty'; e.textContent = 'Nothing scheduled'; if (iso === todayIso) e.dataset.schTodayTarget = '1'; schListEl.appendChild(e); }
        else {
          const wrapEl = document.createElement('div');
          wrapEl.style.cssText = 'display:flex;flex-direction:column;gap:10px;';
          items.forEach(s => {
            const entry = normProg((dp.progress || {})[s.id]);
            if (!s.optional && s.discipline !== 'rest') { total++; if (entry.done) done++; }
            const cardEl = schCard(s, entry);
            if (iso === todayIso && !wrapEl.firstChild) cardEl.dataset.schTodayTarget = '1';
            wrapEl.appendChild(cardEl);
          });
          schListEl.appendChild(wrapEl);
        }
        schListEl.appendChild(schDayNoteBlock(iso, dp));
      }
      schProgressRowEl.hidden = false;
      schFillEl.style.width = (total ? done / total * 100 : 0) + '%';
      schFillLabelEl.textContent = done + '/' + total;
    }
    const imps = dp.imports || [];
    schRefreshExport();
    schLogEl.textContent = imps.length ? 'Last import: ' + (imps[imps.length-1].plan_id || imps[imps.length-1].title || 'plan') + ' · ' + new Date(imps[imps.length-1].at).toLocaleString() : '';
  }

  function schShowPreview(errors){
    schPreviewEl.hidden = false;
    schPreviewEl.innerHTML = '';
    const box = schPreviewEl;
    box.className = 'sch-preview' + (errors ? ' error' : '');
    const add = (tag, text, cls) => { const el = document.createElement(tag); el.textContent = text; if (cls) el.className = cls; box.appendChild(el); return el; };
    if (errors) {
      add('p', 'Nothing imported — fix these in the file and try again:', 'sch-counts');
      const ul = document.createElement('ul');
      errors.slice(0, 12).forEach(e => { const li = document.createElement('li'); li.textContent = e; ul.appendChild(li); });
      if (errors.length > 12) { const li = document.createElement('li'); li.textContent = '…and ' + (errors.length - 12) + ' more'; ul.appendChild(li); }
      box.appendChild(ul);
      return;
    }
    const { v, m } = schPending;
    add('p', (v.title || v.planId || 'Plan') + ' · ' + v.from + ' to ' + v.to, 'sch-counts');
    add('p', m.added.length + ' new · ' + m.updated.length + ' updated · ' + m.removed.length + ' removed · ' + m.unchanged.length + ' unchanged');
    const listOf = (label, arr) => {
      if (!arr.length) return;
      add('p', label + ':').style.margin = '6px 0 0';
      const ul = document.createElement('ul');
      arr.slice(0, 8).forEach(s => { const li = document.createElement('li'); li.textContent = s.date + ' · ' + s.title; ul.appendChild(li); });
      if (arr.length > 8) { const li = document.createElement('li'); li.textContent = '…and ' + (arr.length - 8) + ' more'; ul.appendChild(li); }
      box.appendChild(ul);
    };
    listOf('New', m.added); listOf('Updated', m.updated); listOf('Removed', m.removed);
    const prog = getDated().progress || {};
    const lost = m.removed.filter(s => prog[s.id] && hasLog(prog[s.id])).length;
    if (lost) add('p', lost + ' removed session' + (lost === 1 ? ' has' : 's have') + ' a tick, effort rating or note that will be discarded.', 'sch-warn');
    const actions = document.createElement('div'); actions.className = 'sch-actions';
    const nothing = !m.added.length && !m.updated.length && !m.removed.length;
    if (nothing) add('p', 'Nothing to change — this plan is already imported.');
    else {
      const ok = document.createElement('button'); ok.type = 'button'; ok.className = 'sch-btn primary'; ok.textContent = 'Import';
      ok.addEventListener('click', schCommit); actions.appendChild(ok);
    }
    const cancel = document.createElement('button'); cancel.type = 'button'; cancel.className = 'sch-btn'; cancel.textContent = nothing ? 'Close' : 'Cancel';
    cancel.addEventListener('click', () => { schPending = null; schPreviewEl.hidden = true; });
    actions.appendChild(cancel);
    box.appendChild(actions);
  }

  function schHandleText(text){
    schPending = null;
    let raw;
    try { raw = JSON.parse(text); } catch (e) { schShowPreview(['Not valid JSON: ' + e.message]); return; }
    const v = validateDatedPlan(raw);
    if (v.errors.length) { schShowPreview(v.errors); return; }
    schPending = { v, m: mergeDatedPlan(getDated(), v) };
    schShowPreview();
  }

  function schCommit(){
    if (!schPending) return;
    const { v, m } = schPending;
    const cur = getDated();
    const imports = (cur.imports || []).concat([{
      plan_id: v.planId, title: v.title, from: v.from, to: v.to, at: new Date().toISOString(),
      added: m.added.length, updated: m.updated.length, removed: m.removed.length,
    }]).slice(-12);
    settings.datedPlan = { sessions: m.sessions, progress: m.progress, imports, dayNotes: cur.dayNotes || {} };
    schPending = null;
    schPreviewEl.hidden = true;
    schWeekStart = mondayOf(v.from <= isoOf(new Date()) && isoOf(new Date()) <= v.to ? isoOf(new Date()) : v.from);
    persistSettings();
    renderSchedule();
    schPanelEl.open = false;
    window.scrollTo({ top: 0, behavior: 'smooth' });
  }

  document.getElementById('schFile').addEventListener('change', async (ev) => {
    const f = ev.target.files && ev.target.files[0];
    ev.target.value = '';
    if (!f) return;
    if (f.size > 2 * 1024 * 1024) { schShowPreview(['File is larger than 2 MB — that is not a plan file.']); return; }
    schHandleText(await f.text());
  });
  document.getElementById('schPasteBtn').addEventListener('click', () => {
    const t = document.getElementById('schPaste').value.trim();
    if (!t) { schShowPreview(['Paste the plan JSON first.']); return; }
    schHandleText(t);
  });
  document.getElementById('schClearBtn').addEventListener('click', () => {
    if (!confirm('Remove all imported dated sessions with their ticks, ratings and notes? Export your notes first if you still need them. The 16-week rotation is not affected.')) return;
    settings.datedPlan = { sessions:{}, progress:{}, imports:[], dayNotes:{} };
    schWeekStart = null; schPending = null; schPreviewEl.hidden = true;
    persistSettings(); renderSchedule();
  });
  document.getElementById('schPrev').addEventListener('click', () => { schWeekStart = isoOf(addDays(parseDate(schWeekStart), -7)); renderSchedule(); });
  document.getElementById('schNext').addEventListener('click', () => { schWeekStart = isoOf(addDays(parseDate(schWeekStart), 7)); renderSchedule(); });
  document.getElementById('schToday').addEventListener('click', () => {
    schWeekStart = defaultSchWeek(); renderSchedule();
    // Scroll to today's first activity (or the "Nothing scheduled" line), leaving the day heading and sticky top bar visible.
    const target = schListEl.querySelector('[data-sch-today-target]');
    if (!target) return;
    const bar = document.querySelector('.topbar');
    const offset = (bar ? bar.offsetHeight : 0) + 56;
    window.scrollTo({ top: Math.max(0, target.getBoundingClientRect().top + window.scrollY - offset), behavior: 'smooth' });
  });

  // ---------- notes export (for the PT) ----------
  // Pure text builder: one block per day, every planned session in the range
  // with status / effort / tags / note, plus day notes. Matches Strava by date + slot.
  const WD_ABBR = ['Sun','Mon','Tue','Wed','Thu','Fri','Sat'];
  function pad2(n){ return String(n).padStart(2, '0'); }
  function buildNotesExport(dp, from, to, todayIso, label, nowText){
    const sessions = Object.values(dp.sessions || {}).filter(s => s.date >= from && s.date <= to);
    const prog = dp.progress || {}, dn = dp.dayNotes || {};
    const days = {};
    sessions.forEach(s => { (days[s.date] = days[s.date] || { s: [], n: '' }).s.push(s); });
    Object.keys(dn).forEach(d => {
      if (d >= from && d <= to && String(dn[d]).trim()) (days[d] = days[d] || { s: [], n: '' }).n = String(dn[d]).trim();
    });
    const statusOf = (s, e) => {
      if (e.status === 'skipped' && !e.done) return 'skipped';
      if (e.status === 'swapped') return 'swapped';
      if (e.status === 'partial') return 'partial';
      if (e.done) return 'done';
      return s.date > todayIso ? 'upcoming' : 'no record';
    };
    const counts = { done:0, partial:0, skipped:0, swapped:0, 'no record':0 };
    let due = 0, optDue = 0, optDone = 0;
    sessions.forEach(s => {
      if (s.discipline === 'rest' || s.date > todayIso) return;
      const st = statusOf(s, normProg(prog[s.id]));
      if (s.optional) { optDue++; if (st === 'done' || st === 'partial') optDone++; return; }
      due++; counts[st]++;
    });
    const out = [];
    out.push('# Training notes: ' + from + ' to ' + to);
    out.push((label ? 'Plan: ' + label + ' | ' : '') + 'exported ' + nowText);
    out.push('Read with Strava activities.csv: match by date and slot (Morning / Day / Lunch / Evening). Status is done, partial, skipped, swapped, upcoming or no record (nothing logged). RPE is the athlete\'s own 1-10 rating.');
    out.push('');
    out.push('Summary (sessions due so far, excluding rest and optional): ' + due + ' | done ' + counts.done + ' | partial ' + counts.partial + ' | skipped ' + counts.skipped + ' | swapped ' + counts.swapped + ' | no record ' + counts['no record'] + '. Optional sessions done: ' + optDone + ' of ' + optDue + '.');
    const dates = Object.keys(days).sort();
    if (!dates.length) { out.push(''); out.push('(No sessions or notes in this date range.)'); return out.join('\n'); }
    dates.forEach(d => {
      const g = days[d];
      out.push('');
      out.push('## ' + WD_ABBR[parseDate(d).getDay()] + ' ' + d);
      g.s.slice().sort((a, b) => (sessionRank(a) - sessionRank(b)) || (a.id < b.id ? -1 : 1)).forEach(s => {
        const e = normProg(prog[s.id]);
        const bits = [s.slot || '-', DISC_LABEL[s.discipline] + (s.optional ? ' (optional)' : ''), s.title];
        if (s.duration && s.duration !== '—') bits.push('planned ' + s.duration);
        bits.push(statusOf(s, e));
        if (e.rpe !== null) bits.push('RPE ' + e.rpe);
        out.push('- ' + bits.join(' | ') + ' | id ' + s.id);
        if (e.tags.length) out.push('  Tags: ' + e.tags.map(t => SCH_TAG_LABEL[t]).join(', '));
        if (e.note.trim()) out.push('  Note: ' + e.note.trim().split(/\r?\n/).join('\n    '));
      });
      if (g.n) out.push('Day note: ' + g.n.split(/\r?\n/).join('\n  '));
    });
    return out.join('\n');
  }

  const schExPanelEl = document.getElementById('schExportPanel');
  const schExFromEl = document.getElementById('schExFrom');
  const schExToEl = document.getElementById('schExTo');
  const schExTextEl = document.getElementById('schExText');
  const schExMsgEl = document.getElementById('schExMsg');
  function schExSetRange(from, to){ schExFromEl.value = from; schExToEl.value = to; schRefreshExport(); }
  function schExWhole(){
    const r = datedRange(); if (!r) return;
    const today = isoOf(new Date());
    schExSetRange(r.first, today < r.first ? r.last : (today > r.last ? r.last : today));
  }
  function schExLastDays(n){
    const today = isoOf(new Date());
    schExSetRange(isoOf(addDays(parseDate(today), -(n - 1))), today);
  }
  function schRefreshExport(){
    if (!schExPanelEl.open) return;
    const dp = getDated();
    if (!datedRange()) { schExTextEl.value = 'Import a plan first; there is nothing to export yet.'; return; }
    if (!schExFromEl.value || !schExToEl.value) { schExWhole(); return; }
    let from = schExFromEl.value, to = schExToEl.value;
    if (from > to) { const t = from; from = to; to = t; }
    const last = (dp.imports || [])[(dp.imports || []).length - 1];
    const now = new Date();
    const nowText = isoOf(now) + ' ' + pad2(now.getHours()) + ':' + pad2(now.getMinutes());
    const next = buildNotesExport(dp, from, to, isoOf(now), (last && (last.title || last.plan_id)) || '', nowText);
    if (schExTextEl.value === next) return;   // nothing changed: keep the "Copied" message
    schExTextEl.value = next;
    schExTextEl.style.height = 'auto';
    schExTextEl.style.height = Math.min(schExTextEl.scrollHeight + 4, Math.round(window.innerHeight * 0.7)) + 'px';
    schExMsgEl.textContent = '';
  }
  schExPanelEl.addEventListener('toggle', schRefreshExport);
  schExFromEl.addEventListener('change', schRefreshExport);
  schExToEl.addEventListener('change', schRefreshExport);
  document.getElementById('schExWhole').addEventListener('click', schExWhole);
  document.getElementById('schEx7').addEventListener('click', () => schExLastDays(7));
  document.getElementById('schEx28').addEventListener('click', () => schExLastDays(28));
  document.getElementById('schExCopy').addEventListener('click', async () => {
    const text = schExTextEl.value;
    try {
      await navigator.clipboard.writeText(text);
      schExMsgEl.textContent = 'Copied. Paste it into the PT chat.';
    } catch (e) {
      try {
        schExTextEl.focus(); schExTextEl.select();
        schExMsgEl.textContent = document.execCommand('copy') ? 'Copied. Paste it into the PT chat.' : 'Text selected. Use Copy from your keyboard menu.';
      } catch (e2) { schExMsgEl.textContent = 'Text selected. Use Copy from your keyboard menu.'; }
    }
  });
  document.getElementById('schExDl').addEventListener('click', () => {
    try {
      const blob = new Blob([schExTextEl.value], { type: 'text/markdown' });
      const a = document.createElement('a');
      a.href = URL.createObjectURL(blob);
      a.download = 'training_notes_' + (schExFromEl.value || 'from') + '_to_' + (schExToEl.value || 'to') + '.md';
      document.body.appendChild(a); a.click(); a.remove();
      setTimeout(() => URL.revokeObjectURL(a.href), 2000);
    } catch (e) { schExMsgEl.textContent = 'Could not start the download. Use Copy all instead.'; }
  });

  // tabs
  document.querySelectorAll('.tab-btn').forEach(btn => {
    btn.addEventListener('click', () => {
      document.querySelectorAll('.tab-btn').forEach(b => { b.classList.remove('active'); b.setAttribute('aria-selected','false'); });
      btn.classList.add('active'); btn.setAttribute('aria-selected','true');
      const tab = btn.dataset.tab;
      document.getElementById('tab-plan').hidden = tab !== 'plan';
      document.getElementById('tab-sched').hidden = tab !== 'sched';
      document.getElementById('tab-custom').hidden = tab !== 'custom';
      document.getElementById('tab-fuel').hidden = tab !== 'fuel';
      document.getElementById('tab-coach').hidden = tab !== 'coach';
      if (tab === 'coach') renderCoach();
      if (tab === 'custom') renderCustomTab();
      if (tab === 'sched') renderSchedule();
    });
  });

  // coach form wiring
  eventToggleEl.addEventListener('change', () => {
    settings.eventEnabled = eventToggleEl.checked;
    persistSettings(); renderCoach(); renderWeek(); buildRail();
  });
  eventDateEl.addEventListener('change', () => {
    settings.eventDate = eventDateEl.value || null;
    persistSettings(); renderCoach(); renderWeek(); buildRail();
  });
  eventTypeEl.addEventListener('change', () => {
    settings.eventType = eventTypeEl.value;
    persistSettings(); renderCoach(); renderWeek(); buildRail();
  });
  manualStartEl.addEventListener('change', () => {
    settings.manualStart = manualStartEl.value || null;
    persistSettings(); renderCoach(); renderWeek(); buildRail();
  });

  buildLegend();
  buildNutrition();

  function startApp(){
    buildRail();
    buildPhaseOverview();
    renderWeek();
    renderCoach();
    renderSchedule();
  }

  // Safety net for iOS Safari: if the page is still zoomed in when the app opens,
  // briefly cap the zoom at 1x so the browser snaps back, then restore the viewport.
  function resetPageZoom(){
    try {
      const vv = window.visualViewport;
      if (!vv || vv.scale <= 1.01) return;
      const m = document.querySelector('meta[name=viewport]');
      if (!m) return;
      const orig = m.getAttribute('content');
      m.setAttribute('content', 'width=device-width, initial-scale=1, maximum-scale=1');
      setTimeout(() => m.setAttribute('content', orig), 300);
    } catch (e) { /* best effort */ }
  }

  // ---------- auth bootstrap ----------
  let appStarted = false;

  async function enterApp(session){
    console.log('[auth] enterApp called', { userId: session.user && session.user.id, appStarted });
    currentUser = session.user;
    authGateEl.hidden = true;
    authSubmitBtnEl.disabled = false;
    setTimeout(resetPageZoom, 50);
    // Set this *before* the awaits below, not after. onAuthStateChange can
    // fire this function twice in quick succession (e.g. INITIAL_SESSION
    // followed almost immediately by SIGNED_IN/TOKEN_REFRESHED) — without
    // setting the guard synchronously up front, both calls can race past
    // this check while the first is still awaiting loadRemoteState(),
    // and both then try to open a realtime subscription on the same
    // channel, which throws.
    if (appStarted) return;
    appStarted = true;
    try {
      await loadRemoteState(currentUser.id);
    } catch (e) {
      console.error('[auth] loadRemoteState failed', e);
      setAuthMsg('Signed in, but could not load your data — check your connection and reload.', 'error');
    }
    subscribeRemoteState(currentUser.id);
    startApp();
    console.log('[auth] enterApp finished, app started');
  }

  if (sb) sb.auth.onAuthStateChange(async (event, session) => {
    console.log('[auth] onAuthStateChange', event, { hasSession: !!session, hasUser: !!(session && session.user) });
    // A password-reset link lands here as PASSWORD_RECOVERY with a valid
    // (temporary) session — show the "set a new password" form instead of
    // dropping straight into the app on someone else's half-finished login.
    if (event === 'PASSWORD_RECOVERY') {
      authMode = 'reset';
      applyAuthMode();
      authGateEl.hidden = false;
      return;
    }
    if (session && session.user) {
      await enterApp(session);
    } else {
      console.log('[auth] no session on this event — showing sign-in form', { event });
      currentUser = null;
      appStarted = false;
      if (realtimeChannel) { sb.removeChannel(realtimeChannel); realtimeChannel = null; }
      authGateEl.hidden = false;
      authEmailEl.value = ''; authPasswordEl.value = '';
      if (authMode !== 'reset') setAuthMsg('');
    }
  });

})();
</script>
</body>
</html>
"""

html = html.replace("__DATA_JSON__", DATA_JSON)
html = html.replace("__SUPABASE_URL__", SUPABASE_URL)
html = html.replace("__SUPABASE_ANON_KEY__", SUPABASE_ANON_KEY)

with open("tri-half-synced.html", "w") as f:
    f.write(html)

print("written", len(html), "bytes")
