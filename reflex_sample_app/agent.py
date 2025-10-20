from agents import Agent, Runner, function_tool
from football_service import FootballService
import json

fs = FootballService()


@function_tool
def getLeagueId(name: str) -> str:
    leagues = fs.getLeagues()
    for league in leagues:
        if league["league"]["name"].lower() == name.lower():
            return league["league"]["id"]
    return "39"


@function_tool
def getTopScorer(season: str, leagueId: str) -> str:
    data = fs.getTopScorer(season, leagueId)
    top_scorer = data[0]
    print("XXXXXXXX-XXXXXXX")
    print(top_scorer)
    return json.dumps(top_scorer["player"])


agent = Agent(name="football agent", instructions="You are a helpful agent, which will give answers regarding football, get league id by using getLeagueId tool and then use any other tool using league id if required. If possible provide output as flatten json which will have no nesting", tools=[
              getLeagueId, getTopScorer])


def runPrompt(prompt: str):
    result = Runner.run_sync(agent, prompt)
    return result.final_output


if __name__ == '__main__':
    print(runPrompt("Who was the Top scorer in Premier League in 2023 season"))
