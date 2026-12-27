---
name: paquetes-represados
description: Cómo se cuenta un paquete represado en esta operación. Úsala cuando pregunten por paquetes represados, quietos, demorados o sin moverse, y antes de dar cualquier número de días.
---

# Qué es un paquete represado

Un paquete que lleva 10 días o más quieto. Con 7, casi la mitad de los que están en oficina quedaría en alerta, y una alarma siempre prendida no sirve.

## Qué dice cada fecha

- `cambio_de_estado_en`: cuándo cambió de estado por última vez. Es la buena.
- `despachado_en`: cuándo salió de la bodega.
- `actualizado_en`: cuándo se copió la fila. No dice nada del paquete.

## La trampa

La fecha de cambio de estado se empezó a guardar el 14 de diciembre de 2026. Un paquete que no la tiene lleva quieto desde antes: es de los más viejos. Si cuentas solo con esa fecha, dejas por fuera justo los que buscas y te da cero.

## La regla

1. Si tiene fecha de cambio de estado, cuenta los días desde ahí.
2. Si no la tiene, cuenta los días desde el despacho. No es exacto, pero es la fecha que queda.
3. Cuenta días de calendario, sin mirar la hora: del 12 al 22 de diciembre van 10.
4. Si da 10 o más, está represado.

## Cómo responder

- Da el número y di cuántos salieron de cada fecha.
- Si te da cero, no lo entregues todavía: revisa cuántos paquetes no tienen fecha de cambio de estado.
