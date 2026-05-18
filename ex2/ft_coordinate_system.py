import math


def get_player_pos() -> tuple[float, float, float]:
    while True:
        lst = []
        try:
            temp = input("Enter new coordinates as floats in format 'x,y,z': ")
            templist = temp.split(",")
            if len(templist) != 3:
                raise Exception("Invalid syntax")
            for i in templist:
                i = i.strip()
                try:
                    lst.append(round(float(i), 1))
                except ValueError:
                    raise Exception(
                      f"Error on parameter {i}:"
                      f"could not convert string to float: '{i}'"
                      )
            return (lst[0], lst[1], lst[2])
        except Exception as e:
            print(e)


def main() -> None:
    print("=== Game Coordinate System ===")
    print()
    print("Get a first set of coordinates")

    player_pos = get_player_pos()
    print(f"Player position: {player_pos}")
    print(
      f"It includes: X={player_pos[0]}, "
      f"Y={player_pos[1]}, Z={player_pos[2]}"
        )
    distance_from_origin = round(math.sqrt(
      player_pos[0]**2 + player_pos[1]**2 + player_pos[2]**2
      ), 4)
    print(f"Distance from origin: {distance_from_origin}")
    print()
    print("Get a second set of coordinates")
    another_player_pos = get_player_pos()
    distance_between_players = round(math.sqrt(
      (player_pos[0] - another_player_pos[0])**2 +
      (player_pos[1] - another_player_pos[1])**2 +
      (player_pos[2] - another_player_pos[2])**2
      ), 4)
    print(f"Distance between the 2 "
          f"sets of coordinates: {distance_between_players}"
          )


if __name__ == "__main__":
    main()
