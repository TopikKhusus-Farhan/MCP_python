import asyncio
import sys
from mcp.server.models import InitializationOptions
from mcp.server import NotificationOptions, Server
from mcp.server.stdio import stdio_server
import mcp.types as types
from database import MongoDBManager

# 1. Inisialisasi Server MCP
# Pastikan nama server konsisten
server = Server("mongodb-server")
db_manager = MongoDBManager()

# 2. Daftarkan "Tools"
@server.list_tools()
async def handle_list_tools() -> list[types.Tool]:
    # Jangan tambahkan print() di dalam fungsi ini
    return [
        types.Tool(
            name="cari_user",
            description="Mencari data mahasiswa dari MongoDB berdasarkan nama",
            inputSchema={
                "type": "object",
                "properties": {
                    "nama": {
                        "type": "string",
                        "description": "Nama mahasiswa yang dicari"
                    }
                },
                "required": ["nama"]
            }
        )
    ]

# 3. Logika Pemanggilan Tool
@server.call_tool()
async def handle_call_tool(
    name: str, arguments: dict | None
) -> list[types.TextContent]:
    if name == "cari_user":
        if not arguments:
            return [types.TextContent(type="text", text="Error: No arguments provided.")]
            
        nama_query = arguments.get("nama")
        user = db_manager.get_user_by_name(nama_query)
        
        if user:
            # Mengambil data sesuai struktur: nama, jurusan, status
            detail_user = (
                f"Data ditemukan di MongoDB:\n"
                f"- Nama: {user.get('nama')}\n"
                f"- Jurusan: {user.get('jurusan')}\n"
                f"- Status: {user.get('status')}"
            )
            return [types.TextContent(type="text", text=detail_user)]
        else:
            return [types.TextContent(type="text", text=f"Mahasiswa dengan nama '{nama_query}' tidak ditemukan.")]
    
    raise ValueError(f"Tool tidak ditemukan: {name}")

# 4. Menjalankan server menggunakan stdio (Standar MCP)
async def main():
    async with stdio_server() as (read_stream, write_stream):
        await server.run(
            read_stream,
            write_stream,
            InitializationOptions(
                server_name="mongodb-server",
                server_version="0.1.0",
                capabilities=server.get_capabilities(
                    notification_options=NotificationOptions(),
                    experimental_capabilities={},
                ),
            ),
        )

if __name__ == "__main__":
    asyncio.run(main())