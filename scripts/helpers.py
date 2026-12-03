import os
import subprocess
import sys
from inspect import currentframe
from typing import Never

from senv import COMPILER, COMPILER_DEFAULT_FLAGS, COMPILER_OUTPUT_FLAG


def panic(cause: str, *context: str) -> Never:
    """
    Prints a panic message + optional context to stderr and exits the current process with 1 status
    code.
    """
    RED = "\x1b[91m"
    WHITE = "\x1b[97m"
    RESET = "\x1b[0m"

    eprint = lambda s: print(s, file=sys.stderr)
    frame = currentframe()
    frame = frame.f_back if frame else None
    location = (
        "???"
        if not frame
        else (f"{os.path.basename(frame.f_code.co_filename)}:{frame.f_lineno}")
    )

    eprint(f"{RED}panic at {WHITE}{location}:{RESET} {cause}")

    for row in context:
        eprint(row)

    sys.exit(1)


def process(cmd: str, *args: str) -> str:
    """
    Executes the provided command followed by it's args using the 'subprocess.run' method. The
    entire process will panic on Exception raising at subprocess call. The same happens when the
    process returns a non-zero status code.

    A string meaning the subprocess output gonna be returned if everything goes well. Note that if
    the called process stdout ends with a new-line, it'll be added to the final output.
    """
    CMD_VIEW_MAX_LEN = 100
    CMD_RETICENCE = "..."
    cmd_str = cmd + (" " + " ".join(args)) if args else ""
    cmd_len = len(cmd_str)
    cmd_view = (
        (cmd_str[: CMD_VIEW_MAX_LEN - len(CMD_RETICENCE)] + CMD_RETICENCE)
        if cmd_len > CMD_VIEW_MAX_LEN
        else cmd_str
    )
    print(f"Running command: '{cmd_view}'")

    try:
        result = subprocess.run(
            [cmd, *args],
            check=False,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
        )

    except Exception as e:
        panic("command call raised an exception:", str(e))

    if (status := result.returncode) != 0:
        context = [f"command: {cmd_str}"] if cmd_len > CMD_VIEW_MAX_LEN else []
        context += [f"output: \n  {'  '.join(result.stdout.split('\n'))}"]
        panic(f"command call returned non-zero status code ({status})", *context)

    return result.stdout


def file_exists(path: str) -> bool:
    """Returns if the provided path exists and is a file."""
    return os.path.isfile(path)


def directory_exists(path: str) -> bool:
    """Returns if the provided path exists and is a directory."""
    return os.path.isdir(path)


def ensure_dir_exists(path: str):
    """
    Ensures that the provided directory path exists by creating it through the 'os.makedirs' if
    don't.
    """
    if not directory_exists(path):
        f_name = os.makedirs.__name__
        print(f"py.os: {f_name}('{path}')")
        os.makedirs(path)


def compile(
    inp: list[str] | str, out: str, extra_flags: list[str] | None = None
) -> str:
    """
    Compile the provided input(s) path(s) into the output. Can also receive the extra flags to be
    used by the compiler. The returned value is the path to the output file.

    This function automatically ensures the output parent directory existence.

    If the (some of) input file(s) doesn't exists, the process panic. Same logic to compilation
    fail.
    """

    inps = [inp] if isinstance(inp, str) else inp
    compflags = COMPILER_DEFAULT_FLAGS + (extra_flags if extra_flags else [])
    _ = [
        panic(f"trying to compile a file that doesn't exists ('{i}')")
        for i in inps
        if not file_exists(i)
    ]

    ensure_dir_exists(os.path.dirname(out))
    process(COMPILER, *compflags, *inps, COMPILER_OUTPUT_FLAG, out)

    return out
