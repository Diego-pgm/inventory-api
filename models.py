from typing import Annotated
from pydantic import BaseModel, Field #type:ignore

class Item(BaseModel):
    id: int
    nombre: Annotated[str, Field(min_length=2)]
    cantidad: Annotated[int, Field(gt=0)]

