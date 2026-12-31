import pandas as pd

balls = pd.read_csv("indian_balls.csv")
players = pd.read_csv("indians.csv")
keys = ["id", "format"]

# Batting
bat = balls[balls["batter_indian"]].rename(columns={"batter_id": "id"}).copy()
bat["faced"] = bat["wides"] == 0
batting = bat.groupby(keys).agg(
    bat_matches=("match_id", "nunique"),
    runs=("batter_runs", "sum"),
    balls_faced=("faced", "sum"),
)

# Dismissals (includes run outs at the non-striker's end)
outs = balls.dropna(subset=["player_out"]).copy()
outs["player_out"] = outs["player_out"].str.split("|")
outs["wicket_kind"] = outs["wicket_kind"].str.split("|")
outs = outs.explode(["player_out", "wicket_kind"])
outs = outs[~outs["wicket_kind"].isin(["retired hurt", "retired not out"])]
outs = outs.merge(players, left_on="player_out", right_on="name")
batting["outs"] = outs.groupby(keys).size()
batting["outs"] = batting["outs"].fillna(0)

# Bowling
bowl = balls[balls["bowler_indian"]].rename(columns={"bowler_id": "id"}).copy()
bowl["legal"] = (bowl["wides"] == 0) & (bowl["noballs"] == 0)
bowl["conceded"] = bowl["total_runs"] - bowl["byes"] - bowl["legbyes"]
credited = {"bowled", "caught", "caught and bowled", "lbw", "stumped", "hit wicket"}
bowl["wkts"] = bowl["wicket_kind"].fillna("").apply(
    lambda s: sum(k in credited for k in s.split("|"))
)
bowling = bowl.groupby(keys).agg(
    bowl_matches=("match_id", "nunique"),
    balls_bowled=("legal", "sum"),
    conceded=("conceded", "sum"),
    wickets=("wkts", "sum"),
)

# Combine and calculate metrics
stats = batting.join(bowling, how="outer").fillna(0).reset_index()
stats = players.merge(stats, on="id")
nz = lambda col: stats[col].replace(0, float("nan"))
stats["bat_avg"] = stats["runs"] / nz("outs")
stats["strike_rate"] = 100 * stats["runs"] / nz("balls_faced")
stats["bowl_avg"] = stats["conceded"] / nz("wickets")
stats["economy"] = 6 * stats["conceded"] / nz("balls_bowled")

stats.round(2).to_csv("player_stats.csv", index=False)
print(stats["id"].nunique(), "players with data in the period")