import os, sys
import pandas as pd

stats = pd.read_csv("player_stats.csv")

if not os.path.exists("roles.csv"):
    r = stats[["id", "name"]].drop_duplicates()
    r.assign(role="").to_csv("roles.csv", index=False)
    sys.exit("Fill the role column in roles.csv, then run again")

WEIGHT = {"odis": 0.9, "t20s": 0.1}
MIN_FACED = {"odis": 200, "t20s": 100}
MIN_BOWLED = {"odis": 180, "t20s": 90}
QUOTA = {"batter": 5, "keeper": 2, "allrounder": 3, "spinner": 1, "pacer": 3}  # 14

parts = []
for fmt, g in stats.groupby("format"):
    g = g.copy()
    b = g[g["balls_faced"] >= MIN_FACED[fmt]]
    g["bat"] = (b["runs"].rank(pct=True)
                + b["bat_avg"].fillna(b["runs"]).rank(pct=True)
                + b["strike_rate"].rank(pct=True)) / 3
    w = g[g["balls_bowled"] >= MIN_BOWLED[fmt]]
    g["bowl"] = (w["wickets"].rank(pct=True)
                 + w["economy"].rank(pct=True, ascending=False)
                 + w["bowl_avg"].rank(pct=True, ascending=False).fillna(0)) / 3
    g[["bat", "bowl"]] = g[["bat", "bowl"]].fillna(0) * WEIGHT[fmt] * 100
    parts.append(g[["id", "name", "bat", "bowl"]])

s = pd.concat(parts).groupby(["id", "name"], as_index=False).sum()
s = s.merge(pd.read_csv("roles.csv")[["id", "role"]], on="id")

s["score"] = (s["bat"] + s["bowl"]) / 2
s.loc[s["role"].isin(["batter", "keeper"]), "score"] = s["bat"]
s.loc[s["role"].isin(["pacer", "spinner"]), "score"] = s["bowl"]

s = s.sort_values("score", ascending=False)
s["selected"] = False
for role, n in QUOTA.items():
    s.loc[s[s["role"] == role].head(n).index, "selected"] = True

s.round(1).to_csv("squad.csv", index=False)
print(s[s["selected"]][["name", "role", "score"]].to_string(index=False))
s[s["selected"]][["name", "role", "score"]].round(1).to_clipboard(index=False, excel=True)