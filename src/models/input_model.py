from pydantic import BaseModel


class TypeParameters(BaseModel):
    """ type de chaque valeur du dict """
    type: str


class FunctionDefinition(BaseModel):
    """ Model du fichier input des fonctions de definition """
    name: str
    description: str
    parameters: dict[str, TypeParameters]
    returns: TypeParameters


class CallingModel(BaseModel):
    """ model pydantic du fichier d'appel de fonction """
    prompt: str
