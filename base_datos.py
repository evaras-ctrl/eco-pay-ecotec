"""Base de datos simulada para ECO-Pay."""

import math
from numbers import Real
from eco_pay import procesar_pago

SALDOS_DB = {
    "CTA-001": 500.00,
    "CTA-002": 250.00,
    "CTA-003": 1000.00
}


def consultar_saldo(cuenta: str) -> float:
    if not isinstance(cuenta, str) or not cuenta.strip():
        raise ValueError("La cuenta no es válida.")

    cuenta = cuenta.strip()

    if cuenta not in SALDOS_DB:
        raise ValueError("La cuenta no existe.")

    return SALDOS_DB[cuenta]


def debitar_saldo(cuenta: str, monto: float) -> float:
    if isinstance(monto, bool) or not isinstance(monto, Real):
        raise ValueError("El monto debe ser numérico.")

    if not math.isfinite(float(monto)) or monto <= 0:
        raise ValueError("El monto debe ser positivo y finito.")

    saldo = consultar_saldo(cuenta)

    if saldo < monto:
        raise ValueError("Saldo insuficiente.")

    SALDOS_DB[cuenta] = round(saldo - monto, 2)
    return SALDOS_DB[cuenta]


def ejecutar_pago(monto: float, cuenta_origen: str,
                  cuenta_destino: str) -> dict:
    """Ejecuta una transferencia entre dos cuentas existentes."""

    pago = procesar_pago(monto, cuenta_origen, cuenta_destino)

    origen = pago["cuenta_origen"]
    destino = pago["cuenta_destino"]

    saldo_origen = consultar_saldo(origen)
    consultar_saldo(destino)

    if saldo_origen < monto:
        raise ValueError("Saldo insuficiente para realizar el pago.")

    if origen == destino:
        raise ValueError("La cuenta origen y destino deben ser diferentes.")

    # Se actualizan ambos saldos después de validar la operación.
    SALDOS_DB[origen] = round(saldo_origen - monto, 2)
    SALDOS_DB[destino] = round(SALDOS_DB[destino] + monto, 2)

    pago["saldo_restante"] = SALDOS_DB[origen]
    pago["saldo_destino"] = SALDOS_DB[destino]

    return pago
