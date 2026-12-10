import subprocess
import sys
import unittest
from pathlib import Path

from lighthouse_relay import IncompleteRoute, play


SCRIPT = Path(__file__).with_name("lighthouse_relay.py")


class LighthouseRelayTests(unittest.TestCase):
    def run_game(self, *arguments, input_text=""):
        return subprocess.run(
            [sys.executable, str(SCRIPT), *arguments],
            input=input_text,
            capture_output=True,
            text=True,
        )

    def test_four_distinct_endings(self):
        routes = {
            ("shore", "brace", "light"): "Beacon Restored",
            ("stairs", "brace", "light"): "The Dry Wick",
            ("shore", "hurry", "light"): "The Broken Lantern",
            ("stairs", "hurry", "signal"): "Harbor Evacuated",
        }
        for route, prefix in routes.items():
            with self.subTest(route=route):
                ending, turns = play(route)
                self.assertTrue(ending.startswith(prefix))
                self.assertEqual(turns, 3)

    def test_incomplete_engine_route_reports_turns(self):
        with self.assertRaises(IncompleteRoute) as error:
            play(["shore"])
        self.assertEqual(error.exception.turns, 1)

    def test_interactive_and_scripted_routes_reach_same_ending(self):
        scripted = self.run_game("--route", "shore,brace,light")
        interactive = self.run_game(input_text="shore\nbrace\nlight\n")
        self.assertEqual(scripted.returncode, 0)
        self.assertEqual(interactive.returncode, 0)
        self.assertTrue(interactive.stdout.endswith(scripted.stdout))

    def test_incomplete_and_invalid_scripts_exit_cleanly(self):
        for arguments, phrase in (
            (("--route", "shore"), "Route is incomplete after 1 turn"),
            (("--route", ""), "Route is incomplete after 0 turn"),
            (("--route", "stairs,light"), "choice 2 must be one of: brace, hurry"),
            (("--route", "stairs,hurry,signal,extra"), "route has too many choices"),
        ):
            with self.subTest(arguments=arguments):
                result = self.run_game(*arguments)
                self.assertEqual(result.returncode, 2)
                self.assertIn(phrase, result.stdout + result.stderr)

    def test_eof_exits_without_traceback(self):
        result = self.run_game()
        self.assertEqual(result.returncode, 2)
        self.assertIn("The story is incomplete", result.stdout)
        self.assertEqual(result.stderr, "")


if __name__ == "__main__":
    unittest.main()
