from shemas import PeticionNomina 

def calcular_liquidacion_nomina(peticion, empleados_db):
    total_nomina_empresa = 0.0
    detalle_pagos = []

    for trabajador in peticion.trabajadores:
        doc = trabajador.documento
        
        
        if doc not in empleados_db:
            raise ValueError(f"El empleado con documento {doc} no está registrado.")

        info_emp = empleados_db[doc]
        salario_hora = info_emp["salario_hora"]
        horas = trabajador.horas_trabajadas

        salario_base = horas * salario_hora

    
        pago_extras = 0.0
        if horas > 160:
            horas_extras = horas - 160
            pago_extras = horas_extras * (salario_hora * 1.25)
         
            salario_base = 160 * salario_hora

        subtotal_sueldo = salario_base + pago_extras
       
        deducciones = 0.0
        if trabajador.tipo_contrato.upper() == "FIJO":
            deducciones = subtotal_sueldo * 0.08

        sueldo_con_deducciones = subtotal_sueldo - deducciones
       
        auxilio_transporte = 162000 if sueldo_con_deducciones < 2000000 else 0
        total_a_pagar = sueldo_con_deducciones + auxilio_transporte

    
        total_nomina_empresa += total_a_pagar
        detalle_pagos.append({
            "documento": doc,
            "total_a_pagar": round(total_a_pagar, 2)
        })

    return {
        "total_nomina_empresa": round(total_nomina_empresa, 2),
        "detalle_pagos": detalle_pagos
    }