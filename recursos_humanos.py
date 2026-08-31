from fastapi import APIRouter, HTTPException
from schema import PeticionNomina
from services import calcular_liquidacion_nomina

router = APIRouter(prefix="/rrhh", tags=["Recursos Humanos"])

EMPLEADOS_DB = {
    "1001": {"nombre": "Ana", "salario_hora": 15000},
    "1002": {"nombre": "Carlos", "salario_hora": 25000},
    "1003": {"nombre": "María", "salario_hora": 12000}
}

@router.post("/liquidar-nomina")
def liquidar_nomina(peticion: PeticionNomina):
    try:
        resultado = calcular_liquidacion_nomina(peticion, EMPLEADOS_DB)
        return resultado
    except ValueError as err:
        raise HTTPException(status_code=404, detail=str(err))