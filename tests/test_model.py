from src.models.input_model import FunctionDefinition
import pytest
from pydantic import ValidationError


def test_function_definition_valid() -> None:
    """A correct function definition is accepted."""
    data = {
        "name": "fn_add_numbers",
        "description": "Add two numbers together and return their sum.",
        "parameters": {
            "a": {"type": "number"},
            "b": {"type": "number"},
        },
        "returns": {"type": "number"},
    }
    function = FunctionDefinition.model_validate(data)
    assert function.name == "fn_add_numbers"
    assert function.parameters["a"].type == "number"
    assert function.returns.type == "number"


def test_function_definition_invalid() -> None:
    """A correct function definition is failed."""
    data = {
        "name": "fn_add_numbers",
        "description": "Add two numbers together and return their sum.",
        "parameters": {
            "a": {"couleur": "number"},
            "b": {"type": "number"},
        },
        "returns": {"type": "number"},
    }
    with pytest.raises(ValidationError):
        FunctionDefinition.model_validate(data)
