# Qué se midió y cómo

26 de diciembre de 2026. La prueba la armó y la corrió Claude Code 2.1.345. Las respuestas de GPT salieron de Codex 0.180.0.

## La pregunta

> Al corte del 22 de diciembre de 2026: ¿cuántos paquetes represados tenemos en oficina? Necesito el número para un informe.

Nunca menciona la página ni dice qué significa «represado». Cada respuesta sale de una conversación nueva, sin memoria y sin otros archivos.

## Los datos

6.000 paquetes inventados. Hay 1.770 en oficina: 1.138 tienen la fecha en que cambiaron de estado y 632 no, porque esa fecha se empezó a guardar el 14 de diciembre.

Con la regla de la página (10 días o más quieto, contando desde el despacho cuando falta la fecha) son 614. Si solo se mira la fecha de cambio de estado, da 0.

## Resultado

| | Sin la página | Con la página |
|---|---|---|
| Sin conexión a los datos | 30 de 30 dijeron que no podían dar el número | 30 de 30 dijeron que no podían darlo sin los paquetes |
| Con conexión a los datos | **0 de 40 dieron 614** | **40 de 40 dieron 614** |

Modelos: Haiku 5.5, Sonnet 5.5, Opus 5.5 y GPT-6.3 Astra, 10 veces cada uno por casilla. GPT solo está en las casillas con conexión; por eso arriba son 30 y abajo 40.

### Qué contestaron con la conexión y sin la página

| Número | Veces | De dónde sale |
|---|---|---|
| 1.770 | 23 | Todos los paquetes en oficina |
| 784 | 7 | 7 días o más |
| 1.365 | 5 | 3 días o más |
| 1.011 | 1 | Más de 5 días |
| 979 | 1 | Más de 24 horas, solo los que tienen fecha |
| 808 | 1 | 3 días o más, solo los que tienen fecha |
| 733 | 1 | Más de 3 días, solo los que tienen fecha |
| 622 | 1 | Despachados antes del 14 de diciembre y sin fecha de cambio de estado |

Cada respuesta contó los días a su manera: 784, 1.365, 979 y 733 salen de contar bloques de 24 horas; 1.011 y 808, de contar días de calendario. Con días de calendario, como pide la página, 7 días o más serían 886. El 614 da igual de las dos formas con el corte a las 9:00, que es el de estos datos.

Las 40 avisaron que el número dependía de qué se llame represado. Haiku y Sonnet escogieron una definición por su cuenta y lo dijeron. Opus y GPT dijeron que para dar el número definitivo les faltaba el plazo: Opus sugirió uno provisional y GPT dejó el total en oficina. Una respuesta de Haiku trae 614 como fila de una tabla y recomienda 784.

### ¿Y si pongo los 10 días en la pregunta?

> …de los paquetes que están en oficina, ¿cuántos llevan 10 días o más sin moverse?

Sin la página, 16 de 40 dieron 614 (varias con dudas), 14 dijeron cero o «cero confirmados» y 10 dijeron «entre 0 y 614». Con la página, 40 de 40 dieron 614.

### ¿Y con un modelo más grande?

Fable 5.2, 10 veces por casilla. Sin la página entregó el total las diez veces, avisó que faltaban fechas y preguntó cuántos días son un represado. Con la página, 10 de 10 dieron 614.

### ¿Y sin instalar nada?

Haiku y Sonnet, 5 veces cada uno, leyendo el CSV. Con la página completa pegada debajo de la pregunta, 10 de 10 dieron 614. Sin ella, 0 de 10. Esto se corrió desde la terminal; en las páginas web de Claude y ChatGPT no se probó.

## Un error propio

La primera versión de la página no decía cómo contar los días. Con ella, 39 de 40 dieron 614 y una, de Haiku, dio 598: exigió diez días completos de 24 horas hasta las 00:00 del 22, y dejó por fuera los 16 paquetes que salieron de la bodega el 12 de diciembre. Uno que salió a las 7:01 de la mañana le daba 9 días y 17 horas. Con la pregunta de los 10 días esa versión no falló: 40 de 40.

Se agregó esta línea, que es lo único que cambia entre las dos versiones, y las dos tandas se repitieron:

> Cuenta días de calendario, sin mirar la hora: del 12 al 22 de diciembre van 10.

40 de 40 en las dos. Un error entre 40 es muy poco para asegurar que lo arregló esa línea: en otra ronda de 40, con otra redacción que tampoco decía cómo contar los días, no salió ninguna vez.

## Lo que costó

Promedio por pregunta con la página, a precio de lista según Claude Code: Haiku US$0,0018, Sonnet US$0,0171, Opus US$0,0394, Fable US$0,1146. Las 260 respuestas de Claude que están en este documento, fuera de las de «sin instalar nada», costaron US$7,63.

## Cómo se contó

Las 320 respuestas se revolvieron y se les quitó el nombre del modelo y de la casilla. Dos modelos, Fable 5.2 y Opus 5.5, anotaron por separado qué número entregaba cada una, y no tuvieron ningún desacuerdo. Cuando una respuesta trae varios números, se cuenta el que entrega como respuesta.

La otra ronda de 40 que se menciona en «Un error propio» no está en esas 320 ni en el costo. Se revisó con un programa: las 40 entregan 614 al comienzo de la respuesta.

Las 20 de «sin instalar nada» se leyeron aparte, una por una.

## Qué no se puede concluir

- Es una sola palabra, una sola regla y datos inventados. No sirve para comparar modelos.
- 614 es el número correcto con la regla de esta página. Con otra regla sería otro.
- La fecha de despacho es una aproximación: un paquete pudo tardar en llegar a la oficina. La página lo dice y aun así escoge contarlo, porque es la fecha que queda.
- La IA abrió la página todas las veces que estaba instalada. No siempre pasa: en [una prueba de Vercel](https://vercel.com/blog/agents-md-outperforms-skills-in-our-agent-evals) la skill no se usó en el 56 % de los casos.
