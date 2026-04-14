# MongoDB MCP Server for GitHub Copilot

Proyek ini adalah implementasi **Model Context Protocol (MCP)** yang menghubungkan MongoDB dengan GitHub Copilot. Dengan server ini, Copilot dapat membaca data langsung dari database MongoDB lokal untuk menjawab pertanyaan terkait data mahasiswa.

## 📋 Prasyarat

Sebelum menjalankan proyek ini, pastikan Anda telah menginstal:
- **Python 3.10+**
- **MongoDB** (berjalan di port `27018`)
- **VS Code** dengan ekstensi **GitHub Copilot Chat**

## 📂 Struktur Folder

```text
mcp-python/
├── .vscode/
│   └── settings.json      # Konfigurasi MCP untuk VS Code
├── .venv/                 # Virtual Environment (Python)
├── server.py              # Server MCP (Logic penghubung)
├── database.py            # Script koneksi MongoDB
├── test_database.py       # Script pengujian database