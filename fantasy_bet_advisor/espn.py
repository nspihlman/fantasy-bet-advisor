from espn_api.football import League, Team, Player
from cookie_values import ESPN_S2, SWID, LEAGUE_ID, YEAR

def get_league() -> League:
    """Method to return a league object given certain cookie and league values"""
    return League(league_id=LEAGUE_ID, year=YEAR, espn_s2=ESPN_S2, swid=SWID)

def get_active_roster_teams(roster: list[Player]) -> list[str]:
    """Method to return list of professional teams based on an active roster"""
    teams = []
    for player in roster:
        if player.lineupSlot == 'BE' or player.lineupSlot == 'IR':
            continue
        teams.append(player.proTeam)
    return teams

def get_all_roster_teams(roster: list[Player]) -> list[str]:
    """Method to return list of all professional teams on a roster"""
    teams = []
    for player in roster:
        teams.append(player.proTeam)
    return teams

def get_active_roster_players(roster: list[Player]) -> list[Player]:
    """Method to return a list of active players on a fantasy team"""
    return [player for player in roster if player.lineupSlot != 'BE' and player.lineupSlot != 'IR']

def get_current_opponent(league: League = None, team_name: str = None) -> Team:
    """Method to find the opponent for the current week of a given team. Weeks start at 1, hence the -1"""
    return get_team_by_name(league=league, team_name=team_name).schedule[league.current_week - 1]

def get_team_by_name(league: League, team_name: str) -> Team:
    """Method to return a team based on the team name"""
    return next((team for team in league.teams if team.team_name.lower() == team_name.lower()), None)