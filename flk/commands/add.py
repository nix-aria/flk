import shlex

from flk.lib import exit, os_launch


def run(args):
    command = ["git", "add", *args.forwarded_args]
    if status := os_launch(shlex.join(command)).wait():
        exit(status)


def remove(args):
    command = ["git", "reset", "--quiet", "--", *args.paths]
    if status := os_launch(shlex.join(command)).wait():
        exit(status)


def register(subparsers):
    parser = subparsers.add_parser("add", help="Stage changes", add_help=False)
    parser.set_defaults(func=run, forward_args=True)

    parser = subparsers.add_parser("remove", help="Unstage changes")
    parser.add_argument("paths", nargs="+", metavar="path")
    parser.set_defaults(func=remove)
