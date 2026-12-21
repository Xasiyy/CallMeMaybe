from pydantic import BaseModel


class Result(BaseModel):
    """ model d'output avec la forme de reponse acceper """
    prompt: str
    name: str
    parameters: dict[str, float | str | bool]
