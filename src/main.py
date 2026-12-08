from enum import StrEnum, auto

from scripts.labels import build_labels


class Pipeline(StrEnum):
    MAIN = auto()
    DEV = auto()
    DEBUG = auto()


pipeline = Pipeline.MAIN


def example(): ...


if __name__ == "__main__":
    print(f"Running Lustly Builder ({pipeline})")
    match pipeline:
        case Pipeline.MAIN:
            functions = {
                "Build Labels": build_labels,
            }
        case Pipeline.DEV:
            functions = {
                "Dev": example,
            }
        case Pipeline.DEBUG:
            functions = {
                "Debugging": example,
            }
        case _:
            functions = {}

    for stage, function in functions.items():
        print(f"Stage: {stage}")
        function()

    print("Finished!")
    print()
