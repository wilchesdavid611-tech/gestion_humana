from fastapi import FastAPI
from router  import recursos_humanos

app = FastAPI(title="API de Gestión de Recursos Humanos")


app.include_router(recursos_humanos.router)

@app.get("/")
def inicio():
    return {
        "mensaje": "Servicio de Nómina Activo. Navega a /docs para ejecutar la liquidación."
    }