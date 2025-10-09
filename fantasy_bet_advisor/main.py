from fantasy_bet_advisor.betting import players_to_avoid_betting, team_to_avoid_betting
from cookie_values import TEAM_NAME
from fantasy_bet_advisor.output import print_teams_to_avoid, print_players_to_avoid


def main() -> int:
    players_to_avoid = players_to_avoid_betting(team_name=TEAM_NAME)
    print_players_to_avoid(players_to_avoid)

    teams_to_avoid = team_to_avoid_betting(team_name=TEAM_NAME)
    print_teams_to_avoid(teams_to_avoid)

    return 0

if __name__ == "__main__":
    main()
