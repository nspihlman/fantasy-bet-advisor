from espn import get_league, get_active_roster_teams, get_current_opponent
from fantasy_bet_advisor.espn import get_active_roster_players
from espn_api.football import League


def players_to_avoid_betting(team_name: str, league: League = None) -> list[str]:
    my_league = get_league() if not league else league
    opponent_players = get_current_opponent(team_name=team_name, league=my_league).roster
    active_players = get_active_roster_players(opponent_players)
    return [player.name for player in active_players]

def team_to_avoid_betting(team_name: str, league: League = None) -> list[str]:
    my_league = get_league() if not league else league
    opponent_players = get_current_opponent(team_name=team_name, league=my_league).roster
    return get_active_roster_teams(opponent_players)