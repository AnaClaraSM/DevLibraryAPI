from pydantic import BaseModel, Field, NonNegativeInt, Optional, PositiveInt
from pydantic_extra_types.isbn import ISBN

class Livro(BaseModel):
    id: int
    isbn: ISBN | None
    titulo: str
    autor: str | None
    categoria: str | None
    total_paginas: PositiveInt
    paginas_lidas: NonNegativeInt = 0