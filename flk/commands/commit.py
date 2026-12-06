import shlex

from flk.lib import exit, os_launch


def run(args):
    command = ["git", "commit", "-m", args.message]
    if status := os_launch(shlex.join(command)).wait():
        exit(status)


def register(subparsers):
    parser = subparsers.add_parser("commit", help="Commit changes")
    parser.add_argument("message")
    parser.set_defaults(func=run)
