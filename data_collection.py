import json
from pathlib import Path
import pandas as pd
import sys
sys.stdout.reconfigure(encoding="utf-8")

DATA_DIR = Path(r"C:\Users\Ashutosh Tare\OneDrive\ドキュメント\Python Scripts\CRicket analyrtics\dataset")
FOLDERS = {"t20s": "t20s_male_json", "odis": "odis_male_json"}
CUTOFF = "2025-01-01"

def matches(folder):
    path_to_folder = DATA_DIR / FOLDERS[folder]
    files = list(path_to_folder.rglob("*.json"))
    print(folder, len(files), "files found in", path_to_folder)
    for path in files:
        m = json.loads(path.read_text(encoding="utf-8"))
        if m["info"].get("gender") == "male":
            yield path.stem, m

indians, rows = {}, []
all_matches = [(f, i, m) for f in FOLDERS for i, m in matches(f)]

# Indian player IDs
for _, _, m in all_matches:
    info = m["info"]
    for name in info.get("players", {}).get("India", []):
        indians[info["registry"]["people"][name]] = name

# Balls from India matches since the cutoff
for folder, match_id, m in all_matches:
    info = m["info"]
    date = info["dates"][0]
    if date < CUTOFF or "India" not in info["teams"]:
        continue
    ids = info["registry"]["people"]
    for inning in m.get("innings", []):
        if inning.get("super_over"):
            continue
        for over in inning["overs"]:
            for d in over["deliveries"]:
                bat, bowl = ids[d["batter"]], ids[d["bowler"]]
                extras = d.get("extras", {})
                outs = d.get("wickets", [])
                rows.append({
                    "match_id": match_id, "date": date, "format": folder,
                    "batter": d["batter"], "batter_id": bat,
                    "bowler": d["bowler"], "bowler_id": bowl,
                    "batter_indian": bat in indians,
                    "bowler_indian": bowl in indians,
                    "over": over["over"],
                    "batter_runs": d["runs"]["batter"],
                    "total_runs": d["runs"]["total"],
                    "wides": extras.get("wides", 0),
                    "noballs": extras.get("noballs", 0),
                    "byes": extras.get("byes", 0),
                    "legbyes": extras.get("legbyes", 0),
                    "player_out": "|".join(w["player_out"] for w in outs),
                    "wicket_kind": "|".join(w["kind"] for w in outs),
                })

pd.DataFrame(rows).to_csv("indian_balls.csv", index=False)
pd.DataFrame(indians.items(), columns=["id", "name"]).to_csv("indians.csv", index=False)
print(len(indians), "Indian players,", len(rows), "balls saved")