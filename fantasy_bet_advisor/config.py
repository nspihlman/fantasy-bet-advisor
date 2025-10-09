from dotenv import load_dotenv
import os

load_dotenv()

ESPN_S2 = os.getenv("ESPN_S2")
SWID = os.getenv("SWID")
LEAGUE_ID = int(os.getenv("LEAGUE_ID"))
TEAM_NAME = os.getenv("TEAM_NAME")
YEAR = int(os.getenv("YEAR"))