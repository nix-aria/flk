import shlex

from flk.lib import exit, os_launch

# Nix options whose operands could be mistaken for flake references.
OPTION_ARITY = {
    "--arg": 2,
    "--arg-from-file": 2,
    "--arg-from-stdin": 1,
    "--argstr": 2,
    "--eval-store": 1,
    "--extra-experimental-features": 1,
    "--experimental-features": 1,
    "--include": 1,
    "-I": 1,
    "--inputs-from": 1,
    "--log-format": 1,
    "--option": 2,
    "--output-lock-file": 1,
    "--override-flake": 2,
    "--override-input": 2,
    "--reference-lock-file": 1,
    "--store": 1,
    "--update-input": 1,
}


def needs_default_flake(arguments):
    remaining = iter(arguments)
    for argument in remaining:
        if argument == "--":
            return next(remaining, None) is None
        if argument == "-" or not argument.startswith("-"):
            return False
        option, separator, _ = argument.partition("=")
        if option in {"--expr", "--file", "-f", "--stdin", "--help", "--version"}:
            return False
        for _ in range(OPTION_ARITY.get(option, 0) - bool(separator)):
            if next(remaining, None) is None:
                return False
    return True


def run(args):
    command = ["nix", "repl", *args.forwarded_args]
    if needs_default_flake(args.forwarded_args):
        command.append(".")
    if status := os_launch(shlex.join(command)).wait():
        exit(status)


def register(subparsers):
    parser = subparsers.add_parser("repl",
        help="Start a Nix REPL (defaults to the current flake)",
        add_help=False,
    )
    parser.set_defaults(func=run, forward_args=True)
