from pydantic import BaseModel, model_validator


class Login(BaseModel):
    username: str
    password: str


class Matrices(BaseModel):
    a: list[list[float]]
    b: list[list[float]]

    @model_validator(mode="after")
    def validar(self):
        for m in (self.a, self.b):
            if not m or not m[0] or any(len(f) != len(m[0]) for f in m):
                raise ValueError("Cada matriz debe ser rectangular y no vacía")
        if len(self.a[0]) != len(self.b):
            raise ValueError("Incompatibles: columnas de A deben ser iguales a filas de B")
        return self
