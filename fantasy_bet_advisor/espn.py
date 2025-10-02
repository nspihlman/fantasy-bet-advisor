from espn_api.football import League, Team, Player
from cookie_values import ESPN_S2, SWID, TEAM_ID, LEAGUE_ID, YEAR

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

def get_current_opponent(team_id: int = None, league: League = None, team: Team = None, current_week: int = None) -> Team:
    if team_id and league:
        return league.teams[team_id].schedule[league.currentMatchupPeriod]
    elif team and current_week:
        return team.schedule[current_week]
    else:
        return league.teams[TEAM_ID].schedule[league.currentMatchupPeriod]
