import sys

from helpers import panic
from tasks import TASK_MAPPING


def main():
    task_str, *args = sys.argv[1:]

    if task := TASK_MAPPING.get(task_str):
        task(set(args))

    else:
        task_list = list(TASK_MAPPING.keys())
        panic(
            f"unknown task '{task_str}'",
            "available tasks are:",
            *[f"- {t}" for t in task_list],
        )


if __name__ == "__main__":
    main()
