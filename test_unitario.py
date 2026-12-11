"""Pruebas unitarias del modulo ECO-Pay."""

import pytest
from eco_pay import procesar_pago


def test_pago_exitoso():
    resultado = procesar_pago(150.00, "CTA-001", "CTA-002")

    assert resultado["estado"] == "APROBADO"
    assert resultado["monto"] == 150.00
    assert resultado["cuenta_origen"] == "CTA-001"
    assert resultado["cuenta_destino"] == "CTA-002"
    assert resultado["transaccion_id"].startswith("TXN-")


@pytest.mark.parametrize("monto", [0, -50, -0.01])
def test_monto_no_positivo(monto):
    with pytest.raises(ValueError):
        procesar_pago(monto, "CTA-001", "CTA-002")


@pytest.mark.parametrize("monto", ["cien", None, True, float("inf"), float("nan")])
def test_monto_invalido(monto):
    with pytest.raises(ValueError):
        procesar_pago(monto, "CTA-001", "CTA-002")


@pytest.mark.parametrize("cuenta_origen", ["", "   ", None, 123])
def test_cuenta_origen_invalida(cuenta_origen):
    with pytest.raises(ValueError):
        procesar_pago(100, cuenta_origen, "CTA-002")


@pytest.mark.parametrize("cuenta_destino", ["", "   ", None, 123])
def test_cuenta_destino_invalida(cuenta_destino):
    with pytest.raises(ValueError):
        procesar_pago(100, "CTA-001", cuenta_destino)


def test_cuentas_se_limpian_de_espacios():
    resultado = procesar_pago(100, " CTA-001 ", " CTA-002 ")

    assert resultado["cuenta_origen"] == "CTA-001"
    assert resultado["cuenta_destino"] == "CTA-002"


def test_identificadores_diferentes():
    pago1 = procesar_pago(100, "CTA-001", "CTA-002")
    pago2 = procesar_pago(100, "CTA-001", "CTA-002")

    assert pago1["transaccion_id"] != pago2["transaccion_id"]
