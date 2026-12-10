import argparse
import shutil
import subprocess

from .commands import register


def main():
    parser = argparse.ArgumentParser(prog="flk", description="Nix flake helper")
    if shutil.which("nix") is None:
        parser.exit(1, "flk: error: nix executable not found on PATH\n")

    register(parser.add_subparsers(required=True))

    args, remaining = parser.parse_known_args()
    if getattr(args, "forward_args", False):
        args.forwarded_args = remaining
    elif remaining:
        parser.error(f"unrecognized arguments: {' '.join(remaining)}")

    status = subprocess.Popen(args.build_command(args)).wait()
    if status:
        # Shells report signal termination as 128 plus the signal number.
        raise SystemExit(128 - status if status < 0 else status)
