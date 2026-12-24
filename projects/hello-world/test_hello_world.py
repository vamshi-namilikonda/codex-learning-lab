"""Tests for the hello-world program."""

import subprocess
import sys
import unittest
from pathlib import Path

import hello_world


class HelloWorldTests(unittest.TestCase):
    def test_greeting_text(self):
        self.assertEqual(hello_world.greeting(), "Hello, world!")

    def test_running_program_prints_greeting(self):
        program = Path(__file__).with_name("hello_world.py")
        result = subprocess.run(
            [sys.executable, str(program)],
            check=True,
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.stdout, "Hello, world!\n")
        self.assertEqual(result.stderr, "")


if __name__ == "__main__":
    unittest.main()
