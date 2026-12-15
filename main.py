from fastapi import FastAPI
from pydantic import BaseModel
from db import get_connection

app = FastAPI()

class Tarea(BaseModel):
	titulo:str


@app.get("/")
def inicio():
    return {"mensaje": "API funcionando"}


@app.get("/tareas")
def obtener_tareas():
    connection = get_connection()

    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT * FROM tareas;")
            tareas = cursor.fetchall()

        return tareas

    finally:
        connection.close()

@app.post("/tareas")
def crear_tarea(tarea: Tarea):
    connection = get_connection()

    try:
        with connection.cursor() as cursor:
            cursor.execute("INSERT INTO tareas(titulo) VALUES(%s) RETURNING *;",(tarea.titulo,))
            nueva_tarea = cursor.fetchone()

        connection.commit()
        return nueva_tarea

    finally:
        connection.close()
