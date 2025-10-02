

def print_players_to_avoid(players: list[str]) -> None:
    header = "Avoid betting on these players!"
    line_break = "-" * len(header)

    print(f"\n{header}")
    print(line_break)

    for player in players:
        print(f"  - {player}")
    print("\n")

def print_teams_to_avoid(teams: list[str]) -> None:
    header = "Take caution when betting on these teams!"
    line_break = "-" * len(header)

    print(f"\n{header}")
    print(line_break)

    for team in teams:
        print(f"  - {team}")
    print("\n")