"""Un servidor MCP mínimo, de solo lectura, sobre datos de ejemplo.

No instala nada: usa la librería estándar de Python 3.9 o más nuevo.
Habla MCP por la entrada y salida estándar (JSON-RPC, un mensaje por línea).
"""

import csv
import json
import sqlite3
import sys
from pathlib import Path

CSV = Path(__file__).resolve().parent.parent / "datos" / "paquetes-ejemplo.csv"
MAXIMO_DE_FILAS = 200


def abrir_base() -> sqlite3.Connection:
    base = sqlite3.connect(":memory:")
    base.execute(
        "create table paquetes (paquete text, estado text, despachado_en text,"
        " cambio_de_estado_en text, actualizado_en text)"
    )
    with CSV.open(encoding="utf-8") as f:
        filas = [
            (r["paquete"], r["estado"], r["despachado_en"], r["cambio_de_estado_en"] or None, r["actualizado_en"])
            for r in csv.DictReader(f)
        ]
    base.executemany("insert into paquetes values (?, ?, ?, ?, ?)", filas)
    base.commit()
    # Desde aquí la base rechaza cualquier escritura, la pida quien la pida.
    base.execute("pragma query_only = on")
    return base


BASE = abrir_base()

HERRAMIENTAS = [
    {
        "name": "ver_tablas",
        "description": "Muestra las tablas y columnas disponibles.",
        "inputSchema": {"type": "object", "properties": {}},
        "annotations": {"readOnlyHint": True},
    },
    {
        "name": "consultar",
        "description": f"Corre una consulta SQL (SQLite) de solo lectura. Devuelve máximo {MAXIMO_DE_FILAS} filas.",
        "inputSchema": {
            "type": "object",
            "properties": {"sql": {"type": "string", "description": "Una consulta que empiece por select o with"}},
            "required": ["sql"],
        },
        "annotations": {"readOnlyHint": True},
    },
]


def ver_tablas() -> str:
    columnas = BASE.execute("pragma table_info(paquetes)").fetchall()
    filas = BASE.execute("select count(*) from paquetes").fetchone()[0]
    lineas = [f"paquetes ({filas} filas, corte del 2026-12-22 09:00)"]
    return "\n".join(lineas + [f"  {nombre} {tipo}" for _, nombre, tipo, *_ in columnas])


def consultar(sql: str) -> str:
    if not sql.strip().lower().startswith(("select", "with")):
        raise ValueError("Este conector solo lee: la consulta tiene que empezar por select o with.")
    cursor = BASE.execute(sql)
    filas = cursor.fetchmany(MAXIMO_DE_FILAS)
    nombres = [d[0] for d in cursor.description]
    return json.dumps([dict(zip(nombres, f)) for f in filas], ensure_ascii=False)


def responder(metodo: str, datos: dict) -> dict:
    if metodo == "initialize":
        return {
            "protocolVersion": datos.get("protocolVersion", "2025-06-18"),
            "capabilities": {"tools": {}},
            "serverInfo": {"name": "despachos-ejemplo", "version": "1.1.0"},
            "instructions": "Paquetes de ejemplo, en solo lectura.",
        }
    if metodo == "tools/list":
        return {"tools": HERRAMIENTAS}
    if metodo == "tools/call":
        try:
            argumentos = datos.get("arguments") or {}
            texto = ver_tablas() if datos["name"] == "ver_tablas" else consultar(argumentos["sql"])
            return {"content": [{"type": "text", "text": texto}]}
        except Exception as error:
            return {"content": [{"type": "text", "text": f"NO PUDE LEER: {error}"}], "isError": True}
    if metodo == "ping":
        return {}
    raise LookupError(metodo)


def main() -> None:
    # MCP va en UTF-8, y en Windows Python puede usar otra codificación.
    sys.stdin.reconfigure(encoding="utf-8")
    sys.stdout.reconfigure(encoding="utf-8")
    for linea in sys.stdin:
        if not linea.strip():
            continue
        mensaje = json.loads(linea)
        if "id" not in mensaje:
            continue  # es un aviso, no espera respuesta
        salida = {"jsonrpc": "2.0", "id": mensaje["id"]}
        try:
            salida["result"] = responder(mensaje["method"], mensaje.get("params") or {})
        except LookupError as error:
            salida["error"] = {"code": -32601, "message": f"No existe el método {error}"}
        print(json.dumps(salida, ensure_ascii=False), flush=True)


if __name__ == "__main__":
    main()
