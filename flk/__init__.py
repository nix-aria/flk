import argparse
import importlib
import pkgutil
import shutil

from . import commands


def main():
    parser = argparse.ArgumentParser(prog="flk", description="Nix flake helper")
    if shutil.which("nix") is None:
        parser.exit(1, "flk: error: nix executable not found on PATH\n")

    subparsers = parser.add_subparsers(required=True)

    for info in pkgutil.iter_modules(commands.__path__):
        module = importlib.import_module(f".{info.name}", commands.__name__)

        if hasattr(module, "register"):
            module.register(subparsers)

    args, remaining = parser.parse_known_args()
    if getattr(args, "forward_args", False):
        args.forwarded_args = remaining
    elif remaining:
        parser.error(f"unrecognized arguments: {' '.join(remaining)}")

    args.func(args)
