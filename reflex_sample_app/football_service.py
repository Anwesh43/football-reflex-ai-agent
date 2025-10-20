import requests
from dotenv import load_dotenv
import os
load_dotenv()


class FootballService:
    def __init__(self):
        self.end_point = os.environ["FOOTBALL_API_URL"]
        self.headers = {
            "x-rapidapi-host": os.environ["FOOTBALL_API_HOST"],
            "x-rapidapi-key": os.environ["FOOTBALL_API_KEY"],
            "content-type": "application/json"
        }
        print("SELf", self.end_point, self.headers)

    def _getCall(self, endpoint: str):
        print("URL", f"{self.end_point}/{endpoint}")
        resp = requests.get(
            f"{self.end_point}/{endpoint}", headers=self.headers)
        data = resp.json()
        print("DATA", data)
        return data["response"]

    def getLeagues(self):
        response = self._getCall("leagues")
        return response

    def getTopScorer(self, season='2023', league='39'):
        response = self._getCall(
            f"players/topscorers?season={season}&league={league}")
        return response
