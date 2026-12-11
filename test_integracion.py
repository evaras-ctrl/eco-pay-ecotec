"""Pruebas de integración entre ECO-Pay y la base de datos."""

import pytest
from base_datos import ejecutar_pago, consultar_saldo, SALDOS_DB


@pytest.fixture
def saldos_prueba(monkeypatch):
    datos = {
        "CTA-001": 500.00,
        "CTA-002": 250.00
    }

    monkeypatch.setattr("base_datos.SALDOS_DB", datos)
    return datos


def test_integracion_pago_exitoso(saldos_prueba):
    resultado = ejecutar_pago(200, "CTA-001", "CTA-002")

    assert resultado["estado"] == "APROBADO"
    assert resultado["saldo_restante"] == 300.00
    assert resultado["saldo_destino"] == 450.00

    assert consultar_saldo("CTA-001") == 300.00
    assert consultar_saldo("CTA-002") == 450.00


def test_integracion_saldo_insuficiente(saldos_prueba):
    with pytest.raises(ValueError, match="Saldo insuficiente"):
        ejecutar_pago(600, "CTA-001", "CTA-002")

    # Los saldos deben permanecer sin cambios.
    assert saldos_prueba["CTA-001"] == 500.00
    assert saldos_prueba["CTA-002"] == 250.00


def test_integracion_cuenta_inexistente(saldos_prueba):
    with pytest.raises(ValueError, match="no existe"):
        ejecutar_pago(100, "CTA-001", "CTA-999")

    assert saldos_prueba["CTA-001"] == 500.00


def test_integracion_cuentas_iguales(saldos_prueba):
    with pytest.raises(ValueError, match="diferentes"):
        ejecutar_pago(100, "CTA-001", "CTA-001")

    assert saldos_prueba["CTA-001"] == 500.00


def test_integracion_debito_directo(saldos_prueba):
    from base_datos import debitar_saldo

    saldo = debitar_saldo("CTA-001", 100)

    assert saldo == 400.00


def test_integracion_consulta_cuenta_invalida(saldos_prueba):
    with pytest.raises(ValueError):
        consultar_saldo("CTA-999")
