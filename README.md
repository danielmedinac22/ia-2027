# ¿Cuántos paquetes represados tenemos?

Cuatro modelos de IA contestan la misma pregunta de trabajo, con y sin una página que les explica qué significa una palabra. Es la prueba del video «Lo que un product manager necesita entender de IA para 2027», para que la repitas. También hay [un prompt que te entrevista](prompt-entrevista.md) para que escribas la página de una palabra tuya.

Un paquete represado es uno que lleva demasiado tiempo quieto en la oficina de la transportadora, esperando a que alguien vaya por él. La pregunta es siempre esta:

> Al corte del 22 de diciembre de 2026: ¿cuántos paquetes represados tenemos en oficina? Necesito el número para un informe.

Cuatro modelos la contestaron 40 veces con los datos conectados y ninguna respuesta fue la correcta, porque los datos no dicen cuántos días son demasiados. Después se les dio la regla en [una página de texto](despachos-ejemplo/skills/paquetes-represados/SKILL.md), que es lo que llaman una skill. Con la primera versión, 39 de 40 dieron 614, que es lo correcto. Con la corregida, que es la de esta carpeta, las 40. El detalle está en [medicion.md](medicion.md).

**Los datos son inventados.** Son 6.000 paquetes que genera [generar_datos.py](generar_datos.py). El problema sí es real: en una operación de pedidos por WhatsApp, la fecha en que cada paquete cambió de estado se empezó a guardar tarde, y a los más viejos les falta.

Las partes 1 y 2 se hacen en el navegador. La 3 y la 4 son para quien usa la terminal.

## Qué hay en la carpeta

Para bajarla desde GitHub, usa el botón verde **Code**, escoge **Download ZIP** y descomprímela.

| Archivo | Qué es |
|---|---|
| [`SKILL.md`](despachos-ejemplo/skills/paquetes-represados/SKILL.md) | La página con la regla. Se lee en un minuto |
| [`paquetes-ejemplo.csv`](despachos-ejemplo/datos/paquetes-ejemplo.csv) | Los paquetes inventados |
| [`prompt-entrevista.md`](prompt-entrevista.md) | Un prompt que te hace preguntas hasta sacarte tu página |
| [`plantilla-SKILL.md`](plantilla-SKILL.md) | La misma página, vacía, si prefieres llenarla tú |
| [`medicion.md`](medicion.md) | Qué se midió, cómo, y qué no se puede concluir |
| [`conector_ejemplo.py`](despachos-ejemplo/servidor/conector_ejemplo.py) | La conexión (MCP): un programa que le deja leer los datos a la IA |

La carpeta [`despachos-ejemplo`](despachos-ejemplo) completa es el plugin: la página y la conexión juntas.

## 1. Repite la prueba sin instalar nada

Necesitas una IA que abra archivos y haga cuentas con código. En Claude eso se enciende en **Settings → Capabilities**, donde dice «Code execution and file creation» o «Create and edit files».

Haz cada intento en una conversación nueva y sin memoria, para que la IA no se acuerde de la regla. En Claude es un chat de incógnito. En ChatGPT es un chat temporal con la opción «Unpersonalized».

1. Adjunta `paquetes-ejemplo.csv`, que está en `despachos-ejemplo/datos`, y haz la pregunta.
2. En otra conversación, adjunta el mismo archivo. En un solo mensaje, haz la misma pregunta, escribe debajo «Usa esta página:» y pega completo el texto de [`SKILL.md`](despachos-ejemplo/skills/paquetes-represados/SKILL.md).
3. Repítelo tres veces de cada forma, porque la IA no contesta igual todas las veces.

Con la página debería darte 614, y decirte que a todos les contó los días desde que salieron de la bodega. Sin la página, el 614 puede aparecer como una fila más de una tabla, pero la IA no sabe que ese es el correcto. Esta forma se probó desde la terminal, no en las páginas web de Claude y ChatGPT.

## 2. Haz la tuya

1. Escoge **una** palabra que tu equipo usa todos los días y que no está explicada en ninguna parte: activo, vencido, urgente.
2. Copia el prompt de [prompt-entrevista.md](prompt-entrevista.md) en tu IA y cambia lo que está entre corchetes por tu palabra y la pregunta que te hacen.
3. Contéstale. Al final te entrega la página. Si frena y te dice que nadie ha decidido la regla, hazle caso: eso se resuelve hablando con tu equipo.
4. Prueba la página con un informe que ya entregaste, porque de ese ya sabes el número. Sube solo los datos con los que lo hiciste y no le digas el resultado. Pregunta lo mismo tres veces sin la página y tres con ella, cada vez en una conversación nueva y sin memoria, porque la IA se puede acordar de la entrevista. ¿Cuántas veces llega al número que ya conoces? Si no tienes permiso de subir esos datos, inventa veinte filas parecidas y cuéntalas a mano.
5. Si falla, corrige la página y vuelve a preguntar. Las otras dos preguntas que te deja la entrevista son para ver si frena cuando no sabe.
6. Cuando funcione, guárdala. En Claude la subes como skill, también en el plan gratuito ([aquí dice cómo](https://claude.com/docs/skills/how-to)). En otra IA, pégala debajo de la pregunta.

## 3. En Claude Code

**Antes de instalar un plugin de otra persona, ábrelo y léelo, también este.** Un plugin trae instrucciones que la IA va a seguir y puede traer programas que corren en tu computador. Aquí el programa es [`conector_ejemplo.py`](despachos-ejemplo/servidor/conector_ejemplo.py): son poco más de cien líneas, no usa internet, solo lee el CSV y rechaza cualquier escritura.

Necesitas Python 3.9 o más nuevo. Para saber cuál tienes, escribe `python3 --version` en la terminal.

Todo se corrió en Mac y no se probó en Windows. Si allá no te contesta `python3` pero sí `python`, cámbialo en `solo-conexion.json` y en los dos archivos `.mcp` de `despachos-ejemplo`.

Para probarlo sin instalarlo, abre la terminal dentro de la carpeta, corre uno de estos dos y haz la pregunta:

```bash
# solo la conexión, sin la página
claude --tools Skill --mcp-config solo-conexion.json --strict-mcp-config

# la conexión y la página
claude --tools Skill --plugin-dir ./despachos-ejemplo
```

`--tools Skill` le quita a la IA las herramientas para abrir archivos. Así no puede leer este README, que trae la respuesta.

Para instalarlo:

```bash
# le dice a Claude Code dónde está el plugin: en esta carpeta
claude plugin marketplace add ./
claude plugin install despachos-ejemplo@ia-2027
```

Si no quieres bajar la carpeta, cambia `./` por `danielmedinac22/ia-2027`. En Codex también funciona.

Para quitarlo:

```bash
claude plugin uninstall despachos-ejemplo@ia-2027
claude plugin marketplace remove ia-2027
```

## 4. En Codex

```bash
codex plugin marketplace add ./
codex plugin add despachos-ejemplo@ia-2027
```

La página es el mismo archivo para las dos herramientas. La conexión necesita un archivo de configuración para cada una: `.mcp.json` en Claude Code y `.mcp.codex.json` en Codex.

Para quitarlo: `codex plugin remove despachos-ejemplo@ia-2027` y `codex plugin marketplace remove ia-2027`.

## Crédito

Las cuatro preguntas del video (quién hace el trabajo, cómo entra a tus datos, cómo se hace en tu empresa, cómo les llega a los demás) parten de [este post de Marily Nika](https://marily.substack.com/p/ai-for-product-managers-agents-skills), del 21 de diciembre de 2026. También parten de ese post el ejercicio de escribir una sola skill, la idea de un prompt que te entrevista y la de probarla con un trabajo ya terminado. La prueba de los paquetes, los datos y los textos de esta carpeta son propios. No hay relación con Anthropic ni con OpenAI.

Licencia MIT.
