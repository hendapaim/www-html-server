#!/usr/bin/env python3
"""
HTML Server - Arquivo de Configuração
=====================================

Centralize todas as configurações, constantes e templates do HTML Server.
Este arquivo pode ser modificado para customizar o comportamento do servidor.

Versão: 2.0.0
"""

from typing import Dict, List, Tuple

# =============================================================================
# CONFIGURAÇÕES GERAIS
# =============================================================================

# Informações da versão
VERSION = "2.0.0"
PROJECT_NAME = "HTML Server"
PROJECT_DESCRIPTION = "Servidor HTTP Simples para Arquivos HTML"
AUTHOR = "HTML Server Project"
LICENSE = "Open Source"
RELEASE_DATE = "03/10/2025"

# =============================================================================
# CONFIGURAÇÕES DO SERVIDOR
# =============================================================================

# Configurações de rede
DEFAULT_HOST = ""  # Vazio = localhost apenas
DEFAULT_PORT = 8000
MAX_PORT = 65535
MIN_PORT = 1024

# Configurações de arquivo
SUPPORTED_EXTENSIONS = ('.html', '.htm')
INDEX_FILENAME = "index.html"
ENCODING = 'utf-8'
SPECIAL_FOLDER = "file"  # Nome da pasta especial detectada automaticamente

# Configurações de comportamento
AUTO_OPEN_BROWSER = True
VERBOSE_LOGGING = True
CREATE_BACKUP_INDEX = False  # Se deve criar backup do index.html existente

# =============================================================================
# TEMPLATES HTML
# =============================================================================

# Cores do tema
COLORS = {
    'primary': '#007bff',
    'secondary': '#28a745', 
    'background': '#f5f5f5',
    'white': '#ffffff',
    'text_primary': '#333333',
    'text_secondary': '#666666',
    'text_muted': '#888888',
    'border': '#eeeee',
    'hover_primary': '#0056b3',
    'hover_secondary': '#1e7e34'
}

# Template CSS para o índice HTML
INDEX_CSS_TEMPLATE = """
body {
    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    max-width: 900px;
    margin: 0 auto;
    padding: 20px;
    background-color: %(background)s;
    line-height: 1.6;
}

.container {
    background-color: %(white)s;
    padding: 40px;
    border-radius: 15px;
    box-shadow: 0 4px 20px rgba(0, 0, 0, 0.1);
}

h1 {
    color: %(text_primary)s;
    text-align: center;
    margin-bottom: 10px;
    font-size: 2.5em;
    font-weight: 300;
}

.subtitle {
    text-align: center;
    color: %(text_secondary)s;
    margin-bottom: 40px;
    font-size: 1.1em;
}

.section {
    margin-bottom: 40px;
}

.section-title {
    font-size: 1.4em;
    font-weight: 600;
    color: %(text_primary)s;
    margin-bottom: 20px;
    padding-bottom: 10px;
    border-bottom: 3px solid %(primary)s;
    display: flex;
    align-items: center;
    gap: 10px;
}

.file-list {
    list-style: none;
    padding: 0;
}

.file-item {
    margin: 12px 0;
    transition: all 0.3s ease;
}

.file-item a {
    display: block;
    padding: 18px 25px;
    background: linear-gradient(135deg, %(white)s 0%%, #f8f9fa 100%%);
    border: 2px solid transparent;
    border-radius: 12px;
    text-decoration: none;
    color: %(primary)s;
    font-weight: 500;
    font-size: 1.1em;
    transition: all 0.3s ease;
    box-shadow: 0 2px 8px rgba(0, 0, 0, 0.05);
}

.file-item a:hover {
    background: linear-gradient(135deg, %(primary)s 0%%, #0056b3 100%%);
    color: %(white)s;
    transform: translateY(-2px);
    box-shadow: 0 8px 25px rgba(0, 123, 255, 0.2);
    border-color: %(primary)s;
}

.file-item.file-folder a {
    border-left: 5px solid %(secondary)s;
    background: linear-gradient(135deg, #f0f8f0 0%%, %(white)s 100%%);
    color: %(secondary)s;
}

.file-item.file-folder a:hover {
    background: linear-gradient(135deg, %(secondary)s 0%%, #1e7e34 100%%);
    color: %(white)s;
    border-color: %(secondary)s;
}

.file-count {
    text-align: center;
    color: %(text_secondary)s;
    margin-bottom: 30px;
    font-size: 1.1em;
    padding: 15px;
    background: linear-gradient(135deg, #e3f2fd 0%%, #f3e5f5 100%%);
    border-radius: 10px;
    font-weight: 500;
}

.no-files {
    text-align: center;
    color: %(text_muted)s;
    font-style: italic;
    padding: 60px 20px;
    background: #f8f9fa;
    border-radius: 10px;
    font-size: 1.1em;
}

.footer {
    text-align: center;
    margin-top: 50px;
    padding-top: 30px;
    border-top: 1px solid #eee;
    color: %(text_muted)s;
    font-size: 0.9em;
}

.version-info {
    display: inline-block;
    background: %(primary)s;
    color: %(white)s;
    padding: 5px 12px;
    border-radius: 15px;
    font-size: 0.8em;
    font-weight: bold;
    margin-left: 10px;
}

@media (max-width: 768px) {
    body { padding: 10px; }
    .container { padding: 20px; }
    h1 { font-size: 2em; }
    .file-item a { padding: 15px 20px; font-size: 1em; }
}
""" % COLORS

# =============================================================================
# MENSAGENS E TEXTOS
# =============================================================================

MESSAGES = {
    'server_starting': '🚀 HTML Server v{version} - Iniciando...',
    'server_started': '🌐 Servidor iniciado com sucesso!',
    'server_url': '🔗 Acesse: {url}',
    'server_index': '📋 Índice: {url}/index.html',
    'server_stop_hint': '💡 Pressione Ctrl+C para parar o servidor',
    'server_stopped': '🛑 Servidor parado pelo usuário',
    'files_found': '✅ Encontrados {count} arquivo(s) HTML',
    'no_files': '⚠️  Nenhum arquivo HTML encontrado',
    'index_created': '✅ Arquivo index.html criado: {path}',
    'browser_open_failed': '⚠️  Não foi possível abrir o navegador automaticamente',
    'port_in_use': '❌ Erro: Porta {port} já está em uso. Tente uma porta diferente.',
    'permission_denied': '❌ Erro: Sem permissão para acessar o diretório.',
    'directory_not_found': '❌ Erro: Diretório não encontrado.',
    'unexpected_error': '❌ Erro inesperado: {error}'
}

# =============================================================================
# CONFIGURAÇÕES DE HELP E DOCUMENTAÇÃO
# =============================================================================

HELP_EXAMPLES = """
Exemplos de uso:
  python html_server.py                     # Pasta atual, porta 8000
  python html_server.py ./meus_htmls        # Pasta específica, porta 8000  
  python html_server.py ./meus_htmls 8080   # Pasta e porta específicas
  python html_server.py --port 9000         # Pasta atual, porta personalizada
  python html_server.py --help              # Exibe esta ajuda

Funcionalidades especiais:
  - Detecta automaticamente arquivos HTML na pasta principal
  - Detecta arquivos HTML na subpasta 'file' (se existir)
  - Cria índice navegável com seções organizadas
  - Interface responsiva e moderna
  - Abre automaticamente no navegador
"""

DESCRIPTION_TEXT = f"""
{PROJECT_NAME} v{VERSION} - {PROJECT_DESCRIPTION}

Servidor HTTP local para desenvolvimento e visualização de arquivos HTML.
Detecta automaticamente arquivos HTML na pasta principal e na subpasta especial
'{SPECIAL_FOLDER}', gerando um índice navegável com interface moderna.
"""