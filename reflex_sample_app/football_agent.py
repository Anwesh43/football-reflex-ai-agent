from agents import Agent, Runner, function_tool
from reflex_sample_app.football_service import FootballService
import json
from agents.extensions.visualization import draw_graph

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


agent = Agent(name="football agent", instructions="You are a helpful agent, which will give answers regarding football, get league id by using getLeagueId tool and then use any other tool using league id if required. If possible provide output as flatten json which will have no nesting. Output only flatten json prettified with 2 indent and nothing else. The key must have a fullName having the full name of the player and imageUrl key representing the image or photo url of the player", tools=[
              getLeagueId, getTopScorer])


async def runPrompt(prompt: str):
    result = await Runner.run(agent, prompt)
    draw_graph(agent, filename='assets/agent_graph')
    return result.final_output


# if __name__ == '__main__':
#     print(runPrompt("Who was the Top scorer in Premier League in 2023 season"))
