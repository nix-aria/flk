from . import repl


def forward_command(args):
    return [*args.command, *args.forwarded_args]


def add_forwarded_parser(subparsers, name, help_text, *command):
    parser = subparsers.add_parser(name, help=help_text, add_help=False)
    parser.set_defaults(
        build_command=forward_command, command=command, forward_args=True
    )


def commit_command(args):
    return ["git", "commit", "-m", args.message]


def remove_command(args):
    return ["git", "reset", "--quiet", "--", *args.paths]


def register(subparsers):
    add_forwarded_parser(subparsers, "add", "Stage changes", "git", "add")

    remove = subparsers.add_parser("remove", help="Unstage changes")
    remove.add_argument("paths", nargs="+", metavar="path")
    remove.set_defaults(build_command=remove_command)

    add_forwarded_parser(subparsers, "build", "Build a package", "rom", "build")
    add_forwarded_parser(subparsers, "check", "Check a flake", "rom", "flake", "check")

    commit = subparsers.add_parser("commit", help="Commit changes")
    commit.add_argument("message")
    commit.set_defaults(build_command=commit_command)

    add_forwarded_parser(
        subparsers, "develop", "Enter a development shell", "rom", "develop"
    )
    add_forwarded_parser(
        subparsers, "info", "Show flake metadata", "nix", "flake", "metadata"
    )
    add_forwarded_parser(
        subparsers, "init", "Initialize a flake in the current directory",
        "nix", "flake", "init",
    )
    add_forwarded_parser(
        subparsers, "lock", "Create missing flake lock file entries",
        "nix", "flake", "lock",
    )
    repl.register(subparsers)
    add_forwarded_parser(subparsers, "run", "Run app or package", "rom", "run")
    add_forwarded_parser(subparsers, "show", "Show flake outputs", "nix", "flake", "show")
    add_forwarded_parser(
        subparsers, "update", "Update flake inputs", "rom", "flake", "update"
    )
