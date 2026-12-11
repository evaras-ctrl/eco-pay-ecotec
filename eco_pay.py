"""Modulo principal de procesamiento seguro de pagos ECO-Pay."""

from uuid import uuid4
from numbers import Real
import math
import re


def validar_cuenta(cuenta: str) -> str:
    """Valida y sanitiza el identificador de una cuenta."""

    if not isinstance(cuenta, str):
        raise ValueError("La cuenta debe ser texto.")

    cuenta = cuenta.strip()

    if not re.fullmatch(r"[A-Za-z0-9_-]{3,30}", cuenta):
        raise ValueError("La cuenta contiene caracteres inválidos.")

    return cuenta


def procesar_pago(monto: float, cuenta_origen: str,
                  cuenta_destino: str) -> dict:
    """Valida y procesa una solicitud de pago."""

    if isinstance(monto, bool) or not isinstance(monto, Real):
        raise ValueError("El monto debe ser un número válido.")

    if not math.isfinite(float(monto)) or monto <= 0:
        raise ValueError("El monto debe ser mayor que cero.")

    cuenta_origen = validar_cuenta(cuenta_origen)
    cuenta_destino = validar_cuenta(cuenta_destino)

    return {
        "estado": "APROBADO",
        "monto": float(monto),
        "cuenta_origen": cuenta_origen,
        "cuenta_destino": cuenta_destino,
        "transaccion_id": f"TXN-{uuid4().hex[:12].upper()}"
    }

