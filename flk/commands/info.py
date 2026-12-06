import shlex

from flk.lib import exit, os_launch


def run(args):
    command = ["nix", "flake", "metadata", *args.forwarded_args]
    if status := os_launch(shlex.join(command)).wait():
        exit(status)


def register(subparsers):
    parser = subparsers.add_parser("info",
        help="Show flake metadata",
        add_help=False,
    )
    parser.set_defaults(func=run, forward_args=True)
