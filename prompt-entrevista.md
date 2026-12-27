# Prompt que te entrevista hasta sacarte la página

Cópialo en tu IA. Cambia lo que está entre corchetes.

```
Quiero escribir una página que le explique a una IA cómo se cuenta una palabra en mi empresa. La meta: que quien pregunte reciba el mismo número que daría yo.

La palabra: [PALABRA]
La pregunta que me hacen: [PREGUNTA]

Entrevístame antes de escribir. Una pregunta a la vez, y espera mi respuesta.

Necesitas sacarme esto:
1. La regla. Desde dónde cuenta y desde dónde no. Si hay días de por medio, cómo se cuentan. Quién la decidió y cuándo.
2. El dato. De qué reporte, tabla o columna sale, y cuál se le parece pero no sirve.
3. La trampa. Qué dato falta, cuál está mal guardado o desde cuándo cambió, y qué hago yo en esos casos.
4. Un caso terminado. Uno que ya conté a mano, con el resultado correcto.

Si te contesto algo vago, pídeme un ejemplo con números.
Si resulta que nadie ha decidido la regla, o que dos áreas usan reglas distintas, para ahí. Dime qué hay que decidir y con quién, y no escribas la página todavía.
Si ya la usamos todos los días, está decidida, aunque yo no sepa quién la firmó. Si solo falta un detalle, no te frenes: escribe la página, márcalo como POR DECIDIR y di qué se asume mientras tanto.

Cuando tengas todo, escribe un archivo SKILL.md que quepa en una pantalla:
- name: corto, en minúsculas y con guiones.
- description: para qué sirve y con qué palabras pregunta la gente, para que la IA sepa cuándo abrirlo.
- Qué dice cada dato, una línea por dato.
- La trampa.
- La regla, en pasos numerados.
- Cómo responder: qué número dar, qué aclarar y cuándo parar y preguntarme.

No agregues nada que yo no te haya dicho. El caso terminado no va en la página, ni como ejemplo: muéstramelo aparte, porque con ese la voy a probar.
Al final dame tres preguntas de prueba: la del caso terminado, una donde falte un dato y una que la página no alcance a contestar.
```

Qué pasó al probarlo: en 6 entrevistas simuladas entregó la página las 6 veces. Esas páginas se probaron 48 veces: 44 llegaron al número correcto, 3 de ellas como cifra provisional, y 4 frenaron a preguntar un dato que la persona entrevistada no sabía. Ninguna dio un número equivocado. En otras 2 entrevistas, donde dos áreas contaban distinto la misma palabra, frenó y no escribió la página.
