from pydantic import BaseModel

class Tarea(BaseModel):
	titulo: str

class TareaActualizar(BaseModel):
	titulo: str | None = None
	completada: bool | None = None
