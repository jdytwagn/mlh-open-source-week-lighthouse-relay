#!/usr/bin/env python3
"""Lighthouse Relay: restore the beacon before the storm reaches shore."""

import argparse

OPTIONS = (
    ("shore", "stairs"),
    ("brace", "hurry"),
    ("light", "signal"),
)
PROMPTS = (
    "Find lamp oil on the shore or take the stairs? [shore/stairs] ",
    "Brace the shutters or hurry on? [brace/hurry] ",
    "Light the beacon or signal the harbor to evacuate? [light/signal] ",
)


class IncompleteRoute(Exception):
    def __init__(self, turns):
        self.turns = turns


def play(choices):
    """Return (ending, turns); choices must be valid options for each turn."""
    route = iter(choices)
    turns = 0

    def take():
        nonlocal turns
        try:
            choice = next(route)
        except StopIteration:
            raise IncompleteRoute(turns) from None
        turns += 1
        return choice

    oil = {"shore": True, "stairs": False}[take()]
    braced = {"brace": True, "hurry": False}[take()]
    action = {"light": "light", "signal": "signal"}[take()]

    if action == "signal":
        ending = "Harbor Evacuated: everyone reaches safety, but the lighthouse stays dark."
    elif not oil:
        ending = "The Dry Wick: you reach the lantern, but it sputters out."
    elif not braced:
        ending = "The Broken Lantern: the beacon shines briefly before the storm wrecks it."
    else:
        ending = "Beacon Restored: the fueled, sheltered light guides ships through the storm."
    return ending, turns


def main():
    parser = argparse.ArgumentParser(
        description="Restore a lighthouse before the storm reaches shore.",
        epilog="Route examples: shore,brace,light | stairs,brace,light | "
               "shore,hurry,light | stairs,hurry,signal",
    )
    parser.add_argument(
        "--route", metavar="CHOICES",
        help="play noninteractively with comma-separated choices",
    )
    args = parser.parse_args()

    if args.route is None:
        route = []
        for options, prompt in zip(OPTIONS, PROMPTS):
            while True:
                try:
                    choice = input(prompt).strip().lower()
                except EOFError:
                    print("\nThe story is incomplete. Restart or use --route.")
                    return 2
                if choice in options:
                    route.append(choice)
                    break
                print("Choose one of: " + ", ".join(options))
    else:
        parts = args.route.split(",") if args.route else []
        route = [part.strip().lower() for part in parts]
        if len(route) > len(OPTIONS):
            parser.error("route has too many choices")
        for index, choice in enumerate(route):
            if choice not in OPTIONS[index]:
                parser.error(
                    f"choice {index + 1} must be one of: "
                    + ", ".join(OPTIONS[index])
                )

    try:
        ending, turns = play(route)
    except IncompleteRoute as error:
        print(f"Route is incomplete after {error.turns} turn(s); the story has not finished.")
        return 2

    print(ending)
    print(f"Turns used: {turns}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
