from fastapi import APIRouter, HTTPException
from schemas.tareas import Tarea,TareaActualizar
from db import get_connection

router = APIRouter()

@router.get("/tareas")
def obtener_tareas():
    connection = get_connection()

    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT * FROM tareas;")
            tareas = cursor.fetchall()

        return tareas

    finally:
        connection.close()


@router.get("/tareas/{tarea_id}")
def obtener_tarea_por_id(tarea_id: int):
    connection = get_connection()

    try:
        with connection.cursor() as cursor:
            cursor.execute(
                "SELECT * FROM TAREAS WHERE id = %s",
                (tarea_id,)
            )
            tarea = cursor.fetchone()

        if tarea is None:
            raise HTTPException(
                status_code=404,
                detail="Tarea no encontrada"
            )

        return tarea

    finally:
        connection.close()


@router.post("/tareas")
def crear_tarea(tarea: Tarea):
    connection = get_connection()

    try:
        with connection.cursor() as cursor:
            cursor.execute(
                "INSERT INTO tareas(titulo) VALUES(%s) RETURNING *;",
                (tarea.titulo,)
            )
            nueva_tarea = cursor.fetchone()

        connection.commit()
        return nueva_tarea

    finally:
        connection.close()


@router.delete("/tareas/{id_a_borrar}")
def borrar_tarea(id_a_borrar: int):
    connection = get_connection()

    try:
        with connection.cursor() as cursor:
            cursor.execute(
                "DELETE FROM tareas WHERE id = %s RETURNING id",
                (id_a_borrar,)
            )
            eliminada = cursor.fetchone()

        if eliminada is None:
            raise HTTPException(
                status_code=404,
                detail="no se encontro tarea a borrar"
            )

        connection.commit()
        return eliminada

    finally:
        connection.close()


@router.patch("/tareas/{id_a_actualizar}")
def actualizar_tarea(id_a_actualizar: int, tarea: TareaActualizar):
    connection = get_connection()

    try:
        with connection.cursor() as cursor:
            cursor.execute(" UPDATE tareas SET titulo = COALESCE(%s, titulo), completada = COALESCE(%s, completada) WHERE id = %s RETURNING *",(tarea.titulo, tarea.completada, id_a_actualizar))
            actualizada = cursor.fetchone()

        if actualizada is None:
            raise HTTPException(
                status_code=404,
                detail="No se encontro tarea a actualizar"
            )

        connection.commit()
        return actualizada

    finally:
        connection.close()

