from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

class TareaNueva(BaseModel):
	titulo: str
	completada: bool = False

tareas = []

@app.get("/tareas")
def listar_tareas():
	return tareas

@app.post("/tareas")
def crear_tarea(tarea: TareaNueva):
	tareas.append(tarea)
	return tarea

@app.get("/tareas/{indice}")
def obtener_tarea(indice: int):
	if indice >= len(tareas):
		raise HTTPException(status_code = 404, detail="Materia no encontrada")
	return tareas[indice]
