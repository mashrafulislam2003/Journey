from fastapi import FastAPI

app = FastAPI()

matches = [
    {
        "match_id": "M001",
        "competition": "UEFA Champions League",
        "date": "2026-10-21",
        "home_team": "Real Madrid",
        "away_team": "Manchester City",
        "score": {"home": 2, "away": 2},
        "status": "Finished",
    },
    {
        "match_id": "M002",
        "competition": "La Liga",
        "date": "2026-10-25",
        "home_team": "FC Barcelona",
        "away_team": "Real Madrid",
        "score": {"home": 3, "away": 1},
        "status": "Finished",
    },
    {
        "match_id": "M003",
        "competition": "Premier League",
        "date": "2026-11-02",
        "home_team": "Liverpool FC",
        "away_team": "Arsenal",
        "score": {"home": 1, "away": 0},
        "status": "Finished",
    },
    {
        "match_id": "M004",
        "competition": "UEFA Champions League",
        "date": "2026-12-28",
        "home_team": "Bayern Munich",
        "away_team": "Paris Saint-Germain",
        "score": {"home": None, "away": None},
        "status": "Upcoming",
    },
]

@app.get("/")
def root():
  return {"messege: Learning notebook api"}

@app.get("/matches")
def get_matches():
  return matches

@app.get("/matches/{match_id}")
def match_id(match_id):
  for match in matches:
    if match["match_id"] == match_id:
      return match
