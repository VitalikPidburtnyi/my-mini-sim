import sys
from importlib.metadata import version

from my_mini_sim.models import get_title


def main() -> int:
    if "--version" in sys.argv[1:]:
        print(version("my-mini-sim"))
        return 0
    print(get_title())
    return 0
