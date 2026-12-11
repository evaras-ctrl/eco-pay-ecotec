"""Pruebas funcionales del flujo completo de ECO-Pay."""

from base_datos import ejecutar_pago


def ejecutar_flujo_usuario(datos):
    """
    Simula la entrada del usuario, el procesamiento
    del pago y la respuesta formateada.
    """

    try:
        monto = float(datos["monto"])
        cuenta_origen = datos["cuenta_origen"]
        cuenta_destino = datos["cuenta_destino"]

        resultado = ejecutar_pago(
            monto,
            cuenta_origen,
            cuenta_destino
        )

        respuesta = (
            "========== ECO-Pay ==========\n"
            "ESTADO: PAGO APROBADO\n"
            f"TRANSACCION: {resultado['transaccion_id']}\n"
            f"MONTO: ${resultado['monto']:.2f}\n"
            f"CUENTA ORIGEN: {resultado['cuenta_origen']}\n"
            f"CUENTA DESTINO: {resultado['cuenta_destino']}\n"
            f"SALDO RESTANTE: ${resultado['saldo_restante']:.2f}\n"
            "============================"
        )

        return {
            "exito": True,
            "resultado": resultado,
            "respuesta": respuesta
        }

    except (ValueError, KeyError, TypeError) as error:
        return {
            "exito": False,
            "resultado": None,
            "respuesta": f"ERROR EN EL PAGO: {error}"
        }


def test_flujo_usuario_completo(monkeypatch):
    # Base de datos independiente para la prueba
    saldos = {
        "CTA-001": 500.00,
        "CTA-002": 250.00
    }

    monkeypatch.setattr("base_datos.SALDOS_DB", saldos)

    entrada_usuario = {
        "monto": "150",
        "cuenta_origen": "CTA-001",
        "cuenta_destino": "CTA-002"
    }

    respuesta = ejecutar_flujo_usuario(entrada_usuario)

    assert respuesta["exito"] is True
    assert respuesta["resultado"]["estado"] == "APROBADO"
    assert respuesta["resultado"]["monto"] == 150.00

    assert "PAGO APROBADO" in respuesta["respuesta"]
    assert "CTA-001" in respuesta["respuesta"]
    assert "CTA-002" in respuesta["respuesta"]
    assert "$350.00" in respuesta["respuesta"]

    print("\nRESPUESTA DEL SISTEMA:")
    print(respuesta["respuesta"])


def test_flujo_usuario_con_monto_invalido(monkeypatch):
    saldos = {
        "CTA-001": 500.00,
        "CTA-002": 250.00
    }

    monkeypatch.setattr("base_datos.SALDOS_DB", saldos)

    entrada_usuario = {
        "monto": "-50",
        "cuenta_origen": "CTA-001",
        "cuenta_destino": "CTA-002"
    }

    respuesta = ejecutar_flujo_usuario(entrada_usuario)

    assert respuesta["exito"] is False
    assert "ERROR EN EL PAGO" in respuesta["respuesta"]

    # No debe modificarse ningún saldo.
    assert saldos["CTA-001"] == 500.00
    assert saldos["CTA-002"] == 250.00


def test_flujo_usuario_con_datos_incompletos():
    entrada_usuario = {
        "monto": "100",
        "cuenta_origen": "CTA-001"
    }

    respuesta = ejecutar_flujo_usuario(entrada_usuario)

    assert respuesta["exito"] is False
    assert "ERROR EN EL PAGO" in respuesta["respuesta"]

