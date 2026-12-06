import shlex
import subprocess
from typing import IO, Any, NoReturn


def exit(status: int = 0) -> NoReturn:
    raise SystemExit(status if status >= 0 else 128 - status)


def os_launch(
    command: str,
    stdin: None | int | IO[Any] = None,
    stdout: None | int | IO[Any] = None,
) -> subprocess.Popen[bytes]:
    args = shlex.split(command)
    if not args:
        raise ValueError("command must contain an executable")

    return subprocess.Popen(args, stdin=stdin, stdout=stdout)
