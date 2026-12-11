import asyncio
import json
import os
import sys
from pathlib import Path
from typing import Any

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


def _extrair_objeto(resultado: Any) -> Any:
    for item in getattr(resultado, "content", []):
        texto = getattr(item, "text", None)
        if texto is not None:
            return json.loads(texto)
    return None


def _extrair_lista(resultado: Any) -> list:
    itens = []
    for item in getattr(resultado, "content", []):
        texto = getattr(item, "text", None)
        if texto is not None:
            parsed = json.loads(texto)
            if isinstance(parsed, list):
                itens.extend(parsed)
            else:
                itens.append(parsed)
    return itens


async def main() -> dict:
    servidor = str(Path(__file__).resolve().parent / "servidor_mcp.py")
    params = StdioServerParameters(command=sys.executable, args=[servidor])
    with open(os.devnull, "w", encoding="utf-8") as devnull:
        async with stdio_client(params, errlog=devnull) as (read, write):
            async with ClientSession(read, write) as session:
                await session.initialize()
                tools = await session.list_tools()
                nomes = [t.name for t in tools.tools]
                criar = await session.call_tool("criar_tarefa", {"titulo": "tarefa via mcp"})
                listar = await session.call_tool("listar_tarefas", {})
                return {
                    "tools": nomes,
                    "criar_resultado": _extrair_objeto(criar),
                    "listar_resultado": _extrair_lista(listar),
                }


if __name__ == "__main__":
    print(json.dumps(asyncio.run(main())), flush=True)
