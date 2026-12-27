"""Genera `paquetes-ejemplo.csv`: 6.000 filas inventadas para probar una sola pregunta.

El enredo es real: sale de una operación de pedidos por WhatsApp donde una de las fechas
se empezó a guardar tarde. Los números no: los totales, los paquetes y las fechas de esta
tabla son inventados. No hay tiendas, personas ni guías reales.

En oficina quedan 1.770 paquetes: 1.138 tienen la fecha en que cambiaron de estado y 632 no.
Con la regla de la página, 614 llevan 10 días o más quietos. Si solo se mira esa fecha, da 0.

Los camiones de este ejemplo salen entre las 4:00 y las 8:50 de la mañana. Así, con un corte
a las 9:00 y la regla de 10 días, da 614 contando por calendario o por 24 horas completas.
Con plazos más cortos no da igual.

Uso: python3 generar_datos.py <archivo de salida>
"""

from __future__ import annotations

import csv
import random
import sys
from datetime import datetime, timedelta

CORTE = datetime(2026, 12, 22, 9, 0)
PRIMERA_FECHA_GUARDADA = datetime(2026, 12, 14, 5, 0)
FORMATO = "%Y-%m-%d %H:%M"
DOMINGO = 6

azar = random.Random(2027)


def salida_del_camion(dias_atras: int, hasta: datetime | None = None) -> datetime:
    """Un despacho de hace `dias_atras` días, en la madrugada."""
    dia = (CORTE - timedelta(days=dias_atras)).replace(hour=4, minute=0)
    limite = min(dia.replace(hour=8, minute=50), hasta or datetime.max)
    return dia + (limite - dia) * azar.random()


def un_cambio(desde: datetime = PRIMERA_FECHA_GUARDADA) -> datetime:
    hasta = CORTE - timedelta(hours=1)
    return desde + (hasta - desde) * azar.random()


def repartir(total: int, pesos: dict[int, float]) -> list[int]:
    """Reparte `total` paquetes entre los días según su peso, sin perder ninguno."""
    suma = sum(pesos.values())
    cuotas = {d: total * p / suma for d, p in pesos.items()}
    cuentas = {d: int(c) for d, c in cuotas.items()}
    for d in sorted(cuotas, key=lambda d: cuotas[d] - cuentas[d], reverse=True)[: total - sum(cuentas.values())]:
        cuentas[d] += 1
    return [d for d, n in cuentas.items() for _ in range(n)]


def peso(dias_atras: int) -> float:
    """Los paquetes quietos suben suave hasta los 16 días y después se van devolviendo."""
    forma = 1 / (1 + 2.718 ** (-(dias_atras - 11.5) / 1.8)) * 2.718 ** (-max(dias_atras - 16, 0) / 8)
    domingo = (CORTE - timedelta(days=dias_atras)).weekday() == DOMINGO
    return forma * (0.3 if domingo else 1) * azar.uniform(0.88, 1.12)


def fila(estado: str, despacho: datetime, cambio: datetime | None) -> dict:
    # La copia de la base corre cada 10 minutos y reescribe la fila entera.
    copia = CORTE - timedelta(minutes=azar.uniform(0, 10))
    return {
        "estado": estado,
        "despachado_en": despacho.strftime(FORMATO),
        "cambio_de_estado_en": cambio.strftime(FORMATO) if cambio else "",
        "actualizado_en": copia.strftime(FORMATO),
    }


filas: list[dict] = []

# En oficina, sin fecha de cambio: no se mueven desde antes de que se empezara a guardar.
for dias in repartir(614, {d: peso(d) for d in range(10, 46)}):
    filas.append(fila("En oficina", salida_del_camion(dias), None))
for dias in repartir(18, {9: 0.45, 8: 0.55}):
    hasta = PRIMERA_FECHA_GUARDADA - timedelta(minutes=5) if dias == 8 else None
    filas.append(fila("En oficina", salida_del_camion(dias, hasta), None))

# En oficina, con fecha de cambio: se guarda hace ocho días, así que ninguno puede llevar diez.
for i in range(1138):
    if i < 215:  # salieron hace mucho, pero cambiaron de estado hace poco
        filas.append(fila("En oficina", salida_del_camion(azar.randint(10, 17)), un_cambio()))
    else:
        cambio = un_cambio()
        en_camino = azar.randint(1, 4)
        despacho = salida_del_camion(min((CORTE.date() - cambio.date()).days + en_camino, 9))
        filas.append(fila("En oficina", despacho, cambio))

# El resto de la operación, para que la tabla no sea solo el caso.
for estado, cuantos in (("En tránsito", 1290), ("En reparto", 265), ("Entregado", 2675)):
    for _ in range(cuantos):
        if azar.random() < 0.75:
            despacho = salida_del_camion(azar.randint(1, 13))
            filas.append(fila(estado, despacho, un_cambio(max(despacho + timedelta(hours=3), PRIMERA_FECHA_GUARDADA))))
        else:
            filas.append(fila(estado, salida_del_camion(azar.randint(9, 34)), None))

azar.shuffle(filas)

with open(sys.argv[1], "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["paquete", "estado", "despachado_en", "cambio_de_estado_en", "actualizado_en"])
    w.writeheader()
    for n, r in enumerate(filas, 1):
        w.writerow({"paquete": f"EJ-{n:05d}", **r})

print(sys.argv[1], len(filas), "filas")
