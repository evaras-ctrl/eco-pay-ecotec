"""Pruebas de seguridad de las entradas ECO-Pay."""

import pytest
from eco_pay import procesar_pago, validar_cuenta


@pytest.mark.parametrize("entrada", [
    "CTA-001; DROP TABLE usuarios",
    "CTA-001 OR 1=1",
    "<script>alert(1)</script>",
    "'; DELETE FROM cuentas; --",
    "CTA-001 UNION SELECT * FROM usuarios",
    "../../etc/passwd",
    "CTA-001\nDROP TABLE usuarios"
])
def test_rechazar_entradas_maliciosas(entrada):
    with pytest.raises(ValueError):
        validar_cuenta(entrada)


@pytest.mark.parametrize("entrada", [
    "",
    "   ",
    None,
    123
])
def test_rechazar_cuentas_invalidas(entrada):
    with pytest.raises(ValueError):
        validar_cuenta(entrada)


def test_aceptar_cuenta_segura():
    cuenta = validar_cuenta("CTA-001")
    assert cuenta == "CTA-001"


def test_pago_rechaza_inyeccion_en_origen():
    with pytest.raises(ValueError):
        procesar_pago(
            100,
            "CTA-001 OR 1=1",
            "CTA-002"
        )


def test_pago_rechaza_inyeccion_en_destino():
    with pytest.raises(ValueError):
        procesar_pago(
            100,
            "CTA-001",
            "CTA-002; DROP TABLE cuentas"
        )


def test_pago_normal_sigue_funcionando():
    resultado = procesar_pago(
        100,
        "CTA-001",
        "CTA-002"
    )

    assert resultado["estado"] == "APROBADO"
