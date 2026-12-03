# Script environment values
import os

# file extension for source files.
SRC_SUFFIX = ".c"

# file extension for objects files.
OBJ_SUFFIX = ".o"

# name of the program (runtime + lib).
PROGRAM_NAME = "acrt"

# version control system being used.
VCS = "git"

# path of runtime source code.
RUNTIME_PATH = "./runtime"

# all source files located at runtime directory.
RUNTIME_SOURCES = [
    f"{RUNTIME_PATH}/{source}"
    for source in os.listdir(RUNTIME_PATH)
    if source.endswith(SRC_SUFFIX)
]

# parent dir of all generated outputs.
OUT_PATH = "./out"

# parent dir related to the runtime binary output(s).
BIN_PATH = f"{OUT_PATH}/bin"

# path to the runtime binary.
RUNTIME_BINPATH = f"{BIN_PATH}/{PROGRAM_NAME}"

# compiler being used.
COMPILER = "gcc"

# compile flag to add debugging metadata onto outputs.
COMPILER_DEBUG_FLAG = "-g"

# compile flag used to specify the output path.
COMPILER_OUTPUT_FLAG = "-o"

# compile flag used to disable code linking.
COMPILER_NOT_LINK_FLAG = "-c"

# default flags used by the compiler.
COMPILER_DEFAULT_FLAGS = ["-Wall", "-Wextra", "-Werror"]

# value definitions passed through the compiler. Passed directly when string. Call process if list.
COMPTIME_DEFINITIONS: dict[str, str | list[str]] = {
    # A little description about the program.
    "PROGRAM_DESCRIPTION": "Easy and ergonomic testing runtime for C apps",
    # Expecting the program tag annotation.
    "PROGRAM_TAG": [VCS, "describe", "--tags", "--abbrev=0", "HEAD"],
    # Expecting the short hash of the current commit.
    "PROGRAM_SHORT_COMMIT_HASH": [VCS, "rev-parse", "--short", "HEAD"],
    # Expecting the full hash of the current commit.
    "PROGRAM_FULL_COMMIT_HASH": [VCS, "rev-parse", "HEAD"],
    # Expecting the date of the current commit.
    "PROGRAM_COMMIT_DATE": [VCS, "show", "-s", "--format=%cs", "HEAD"],
    # Expecting the machine name from compiler.
    "PROGRAM_HOST_MACHINE": [COMPILER, "-dumpmachine"],
    # In which program it was compiled
    "PROGRAM_COMPILER": COMPILER,
    # Expecting the compiler version.
    "COMPILER_VERSION": [COMPILER, "-dumpversion"],
}
