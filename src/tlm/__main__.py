import argparse
import json
from . import __version__
from .diagnostics import report


def main() -> None:
    parser = argparse.ArgumentParser(description="TLM starter diagnostics")
    parser.add_argument("--diagnostics", action="store_true", help="Print a local diagnostic report")
    parser.add_argument("--version", action="version", version=__version__)
    args = parser.parse_args()
    if args.diagnostics:
        print(json.dumps(report(), indent=2))
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
