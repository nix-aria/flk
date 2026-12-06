import shlex

from flk.lib import exit, os_launch


def run(args):
    command = ["nix", "flake", "show", *args.forwarded_args]
    if status := os_launch(shlex.join(command)).wait():
        exit(status)


def register(subparsers):
    parser = subparsers.add_parser("show",
        help="Show flake outputs",
        add_help=False,
    )
    parser.set_defaults(func=run, forward_args=True)
