from collections.abc import Callable

from helpers import compile, panic, process
from senv import (
    BIN_PATH,
    COMPILER_DEBUG_FLAG,
    COMPILER_NOT_LINK_FLAG,
    COMPTIME_DEFINITIONS,
    OBJ_SUFFIX,
    RUNTIME_BINPATH,
    RUNTIME_PATH,
    RUNTIME_SOURCES,
    SRC_SUFFIX,
)

BIN_ARG_MAPPING: dict[str, Callable[[list[str]], None]] = {
    "debug": lambda l: l.append(COMPILER_DEBUG_FLAG)
}


def bin_task(args: set[str]):
    """
    Task recipe for runtime binary building. It'll ensure the output parents path exists, and then,
    (re)build all the runtime objects and final executable.

    It accepts the 'debug' argument which includes the depuration info flag to the compile process.
    """
    extra_flags = []

    for a in args:
        if lamb := BIN_ARG_MAPPING.get(a):
            lamb(extra_flags)
        else:
            arg_list = list(BIN_ARG_MAPPING.keys())
            panic(
                f"unknown argument for bin task '{a}'",
                "available arguments are:",
                *[f"- {ar}" for ar in arg_list],
            )

    # flags only used for object compiling.
    object_compiling_flags = extra_flags + [COMPILER_NOT_LINK_FLAG]

    # for each required comptime definition.
    for identifier, value in COMPTIME_DEFINITIONS.items():
        if isinstance(value, str):
            flag = f'-D{identifier}="{value}"'
        else:
            flag = f'-D{identifier}="{process(*value).replace("\n", "")}"'

        object_compiling_flags.append(flag)

    objects = []

    for s in RUNTIME_SOURCES:
        obj_path = s.replace(RUNTIME_PATH, BIN_PATH).replace(SRC_SUFFIX, OBJ_SUFFIX)
        objects.append(compile(s, obj_path, object_compiling_flags))

    compile(objects, RUNTIME_BINPATH, extra_flags)


def help_task(args: set[str]):
    """
    Prints the help panel. This task doesn't expects any arguments, otherwise, the process will
    panic.
    """
    SENV_PATH = "scripts/senv.py"

    if len(args):
        panic("help task unexpectedly received arguments.")

    print("Python script automations for output building.", end="\n\n")
    print("Available tasks:")

    for task_name, task_func in TASK_MAPPING.items():
        if s := task_func.__doc__:
            docstr = s
        else:
            docstr = "<Unavailable Doc>"

        description = [row.strip() for row in docstr.strip().splitlines()]

        print(f"- {task_name}:", *description, sep="\n    ", end="\n\n")

    print(
        "Some of these tasks calls the Python's 'subprocess' and 'os' functions. Exception",
        "raising and non-zero status code results into process panicking with error reporting.",
        "",
        "Note that most of paths, commands and flags being used are consts literals. They were",
        "set as 'common-default' values, but can be changed to preferable ones by updating the",
        f"constants located at '{SENV_PATH}' file.",
        sep="\n",
    )


# Mapping of task name to task action.
TASK_MAPPING: dict[str, Callable[[set[str]], None]] = {
    "bin": bin_task,
    "help": help_task,
}
