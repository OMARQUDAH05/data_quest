import random
import typing


def gen_event() -> typing.Generator[tuple[str, str], None, None]:
    lst_players = ["alice", "bob", "charlie", "dylan"]
    lst_actions = [
        "run", "eat", "sleep", "climb", "swim",
        "jump", "move", "grab"
    ]

    while True:
        name: str = random.choice(lst_players)
        action: str = random.choice(lst_actions)
        yield (name, action)


def consume_event(
    event_list: list[tuple[str, str]]
) -> typing.Generator[tuple[str, str], None, None]:
    while len(event_list) > 0:
        random_index = random.randint(0, len(event_list) - 1)
        chosen_event = event_list.pop(random_index)
        yield chosen_event


def main() -> None:
    print("=== Game Data Stream Processor ===")

    event_generator = gen_event()
    for i in range(1000):
        name, action = next(event_generator)
        print(f"Event {i}:  Player {name} did action {action}")
    ten_events_list = []
    for _ in range(10):
        new_event = next(event_generator)
        ten_events_list.append(new_event)
    
    print(f"Built list of 10 events:  {ten_events_list}")
    for event in consume_event(ten_events_list):
        print(f"Got event from list:  {event}")
        print(f"Remains in list:  {ten_events_list}")


if __name__ == "__main__":
    main()
# omar_qud05