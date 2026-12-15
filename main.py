from fastapi import FastAPI
from routers.tareas import router as tareas_router

app = FastAPI()


@app.get("/")
def inicio():
    return {"mensaje": "API funcionando"}


app.include_router(tareas_router)
