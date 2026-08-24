"""Print installed Python packages in a deterministic format."""

from importlib import metadata
import sys


def main(arglist=None):
    if arglist:
        raise SystemExit("Usage: nmaci snapshot-environment")

    packages = [f"{d.metadata['Name']}=={d.version}" for d in metadata.distributions()]
    print("\n".join(sorted(packages, key=str.casefold)))

if __name__ == "__main__":
    main(sys.argv[1:])
