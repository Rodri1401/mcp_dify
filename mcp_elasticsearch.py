import asyncio
from mcp.server import Server
from elasticsearch import Elasticsearch

# Configuración de Elasticsearch
es = Elasticsearch(
    "http://localhost:9200",
    basic_auth=("elastic", "C1NKSOcPDGF9ViUlB3MQ")
)

# Crear servidor MCP
server = Server("elasticsearch-mcp")

# Definir la herramienta como función async normal
async def search_elasticsearch(query: str) -> str:
    resp = es.search(
        index="documentos_embeddings",
        body={"query": {"match": {"contenido": query}}}
    )
    return str(resp)

# Aquí registramos la herramienta
@server.tool(name="search_elasticsearch", description="Busca texto en Elasticsearch (índice documentos_embeddings).")
async def search_tool(query: str) -> str:
    return await search_elasticsearch(query)

# Ejecutar el servidor
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(server.app, host="0.0.0.0", port=8000)