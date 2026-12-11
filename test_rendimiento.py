"""Prueba de rendimiento de 500 transacciones ECO-Pay."""

import time
from base_datos import ejecutar_pago, SALDOS_DB


def simular_500_transacciones():
    """Ejecuta 500 transferencias consecutivas y mide su rendimiento."""

    cantidad_transacciones = 500
    monto = 1.00

    # Reiniciar los saldos para obtener resultados reproducibles.
    SALDOS_DB.clear()
    SALDOS_DB.update({
        "CTA-ORIGEN": 10000.00,
        "CTA-DESTINO": 0.00
    })

    exitosas = 0

    inicio = time.perf_counter()

    for _ in range(cantidad_transacciones):
        resultado = ejecutar_pago(
            monto,
            "CTA-ORIGEN",
            "CTA-DESTINO"
        )

        if resultado["estado"] == "APROBADO":
            exitosas += 1

    fin = time.perf_counter()

    tiempo_total = fin - inicio
    promedio = tiempo_total / cantidad_transacciones

    return {
        "total_transacciones": cantidad_transacciones,
        "transacciones_exitosas": exitosas,
        "tiempo_total_segundos": tiempo_total,
        "tiempo_promedio_segundos": promedio,
        "tiempo_promedio_milisegundos": promedio * 1000,
        "saldo_final_origen": SALDOS_DB["CTA-ORIGEN"],
        "saldo_final_destino": SALDOS_DB["CTA-DESTINO"]
    }


def test_rendimiento_500_transacciones():
    resultados = simular_500_transacciones()

    assert resultados["total_transacciones"] == 500
    assert resultados["transacciones_exitosas"] == 500

    assert resultados["saldo_final_origen"] == 9500.00
    assert resultados["saldo_final_destino"] == 500.00

    assert resultados["tiempo_total_segundos"] >= 0
    assert resultados["tiempo_promedio_segundos"] >= 0

    print("\n========== RENDIMIENTO ECO-Pay ==========")
    print("Transacciones ejecutadas:",
          resultados["total_transacciones"])
    print("Transacciones exitosas:",
          resultados["transacciones_exitosas"])
    print("Tiempo total:",
          round(resultados["tiempo_total_segundos"], 6), "segundos")
    print("Promedio por operación:",
          round(resultados["tiempo_promedio_milisegundos"], 6), "ms")
    print("Saldo final origen:",
          resultados["saldo_final_origen"])
    print("Saldo final destino:",
          resultados["saldo_final_destino"])
    print("=========================================")
