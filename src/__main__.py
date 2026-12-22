import sys
from src.arguments_parser import args_parser
from src.load_files import (
    load_function_definitions,
    load_prompt,
    InvalidInputFileError,
)


def main() -> None:
    """ Run the program. """
    args = args_parser()
    try:
        functions = load_function_definitions(args.functions_definition)
        prompts = load_prompt(args.input)
    except InvalidInputFileError as err:
        print(f"Error: {err}", file=sys.stderr)
        sys.exit(1)

    print(len(functions), len(prompts))


if __name__ == "__main__":
    main()
