"""Everything Testing — Hello World.

A tiny first test for this repository. Run it with:

    python3 hello_world.py
    python3 hello_world.py Mr
"""

import sys


def greet(name: str = "World") -> str:
    return f"Hello, {name}!"


if __name__ == "__main__":
    name = " ".join(sys.argv[1:]).strip() or "World"
    print(greet(name))
