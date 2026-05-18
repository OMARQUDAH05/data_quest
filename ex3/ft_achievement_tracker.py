import random


def gen_player_achievements(achievements: list[str]) -> set[str]:

    size = random.randint(0, len(achievements))
    st = set(random.sample(achievements, size))
    return st


def main() -> None:
    achievements = [
        'Crafting Genius', 'Strategist', 'World Savior', 'Speed Runner',
        'Survivor', 'Master Explorer', 'Treasure Hunter', 'Unstoppable',
        'First Steps', 'Collector Supreme', 'Untouchable', 'Sharp Mind',
        'Boss Slayer'
    ]

    print("=== Achievement Tracker System ===")
    print()

    alice_ach = (gen_player_achievements(achievements))
    bob_ach = (gen_player_achievements(achievements))
    charlie_ach = (gen_player_achievements(achievements))
    dylan_ach = (gen_player_achievements(achievements))
    achievements_set = set(achievements)

    print(f"Alice's achievements: {alice_ach}")
    print(f"Bob's achievements: {bob_ach}")
    print(f"Charlie's achievements: {charlie_ach}")
    print(f"Dylan's achievements: {dylan_ach}")

    print()

    print(
        f"All distinct achievements:"
        f"{alice_ach.union(bob_ach, charlie_ach, dylan_ach)}"
        )

    print()

    print(
        f"Common achievements:"
        f" {alice_ach.intersection(bob_ach, charlie_ach, dylan_ach)}"
        )

    print()

    print(
        f"Only Alice has: "
        f"{alice_ach.difference(bob_ach, charlie_ach, dylan_ach)}"
        )
    print(
        f"Only Bob has: "
        f"{bob_ach.difference(alice_ach, charlie_ach, dylan_ach)}"
        )
    print(
        f"Only Charlie has: "
        f"{charlie_ach.difference(alice_ach, bob_ach, dylan_ach)}"
        )
    print(
        f"Only Dylan has: "
        f"{dylan_ach.difference(alice_ach, bob_ach, charlie_ach)}"
        )

    print()

    print(
        f"Alice is missing: {achievements_set.difference(alice_ach)}"
    )
    print(
        f"Bob is missing: {achievements_set.difference(bob_ach)}"
    )
    print(
        f"Charlie is missing: {achievements_set.difference(charlie_ach)}"
    )
    print(
        f"Dylan is missing: {achievements_set.difference(dylan_ach)}"
    )


if __name__ == "__main__":
    main()
