import json
from typing import Any
from pydantic import TypeAdapter, ValidationError
from src.models.input_model import FunctionDefinition, PromptModel


class InvalidInputFileError(Exception):
    """ Raised when an input file is invalid or cannot be read. """


def read_json(path: str) -> Any:
    """Read a JSON file and return its content. """
    try:
        with open(path, encoding="utf-8") as file:
            return json.load(file)
    except json.JSONDecodeError as err:
        raise InvalidInputFileError(f"'{path}' is not valid JSON ") from err
    except FileNotFoundError as err:
        raise InvalidInputFileError(f"'{path}' does not exist") from err
    except PermissionError as err:
        raise InvalidInputFileError(f"'{path}' permission denied") from err
    except IsADirectoryError as err:
        raise InvalidInputFileError(
            f"'{path}' is a directory, not a file") from err
    except UnicodeDecodeError as err:
        raise InvalidInputFileError(
            f"'{path}'codec can't decode byte ") from err


def load_function_definitions(path: str) -> list[FunctionDefinition]:
    """
        Retrieves and validates the data,
        then returns a list of functions definition.
    """
    data = read_json(path)
    adapter = TypeAdapter(list[FunctionDefinition])
    try:
        functions = adapter.validate_python(data)
    except ValidationError as err:
        raise InvalidInputFileError(
            f"{path} does not match the except format: {err}") from err
    return functions


def load_prompt(path: str) -> list[PromptModel]:
    """ Retrieves and validates the data of prompt file. """
    data = read_json(path)
    adapter = TypeAdapter(list[PromptModel])
    try:
        prompt = adapter.validate_python(data)
    except ValidationError as err:
        raise InvalidInputFileError(
            f"{path} does not match the excepted format: {err}") from err
    return prompt
