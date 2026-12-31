# Data-Driven Squad Selection: India, ODI World Cup 2027
 
**A case study in turning raw ball-by-ball data into a decision dashboard.**
 
## The question
Which 14 players does recent international form support, and how much does the answer change when priorities change?
 
## What I did
 
| Stage | Work | Tools |
|---|---|---|
| Collect | Sourced men's ODI and T20 International ball-by-ball JSON files from [Cricsheet](https://cricsheet.org/) | Cricsheet |
| Extract | Filtered India matches since January 2025 and flattened nested JSON into one row per ball | Python |
| Prepare | Built batting and bowling metrics per player and format | pandas |
| Score | Ranked players by percentile, with minimum sample sizes and role quotas | pandas |
| Test | Compared 7 ODI/T20I weightings to see which picks hold up | Python, Excel |
| Present | Built views for selection consistency and player comparison | Power BI |
 
## Results
 
| Role | Players |
|---|---|
| Batters | Shubman Gill, Rohit Sharma, Virat Kohli, Shreyas Iyer, Ishan Kishan |
| Wicketkeepers | KL Rahul, Sanju Samson |
| All-rounders | Hardik Pandya, Ravindra Jadeja, Nithish Kumar Reddy |
| Spinner | Varun Chakaravarthy |
| Pacers | Jasprit Bumrah, Arshdeep Singh, Harshit Rana |
 
- **Picked in all 7 tests:** Chakaravarthy, Bumrah, Arshdeep, Iyer, Pandya, Reddy.
- **Most sensitive to weighting:** Rohit Sharma, picked in 4 of 7.
- **Reading the results:** some all-rounders are included because of the role quota, not a high score.


## Dashboard

### Squad Selection Consistency Across Weightings
![Squad selection consistency](charts/Screenshot%202026-12-31%20175707.png)

### Player Score Stability by Test
![Player score stability](charts/Screenshot%202026-12-31%20175722.png)

### ODI Batting: Average vs Strike Rate
![ODI batting](charts/Screenshot%202026-12-31%20175743.png)

### ODI Bowling: Economy vs Average
![ODI bowling](charts/Screenshot%202026-12-31%20175734.png)
 
## Scope 
The model uses international match data only.
 
## Skills this applies to other problems
Data extraction, cleaning, metric design, sensitivity testing and dashboarding, for any decision that means ranking options from raw records.

<h2>👨‍💻 Author</h2>

[Ashutosh Tare](https://github.com/ashutoshtare07) | Data Analyst | Data Engineer | Data Science Enthusiast
