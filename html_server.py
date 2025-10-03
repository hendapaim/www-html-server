#!/usr/bin/env python3
"""
HTML Server - Servidor HTTP Simples para Arquivos HTML
======================================================

Servidor HTTP local para desenvolvimento e visualização de arquivos HTML.
Detecta automaticamente arquivos HTML na pasta principal e na subpasta 'file',
gerando um índice navegável com interface moderna e responsiva.

Versiona: 2.0.0
Autor: HTML Server Project
Data: 03/10/2025

Funcionalidades:
- Detecção automática de arquivos .html e .htm
- Suporte especial para pasta 'file'
- Geração automática de índice navegável
- Interface responsiva com seções organizadas
- Servidor HTTP integrado
- Abertura automática no navegador

Uso:
    python html_server.py [pasta] [porta]
    python html_server.py --help

Exemplos:
    python html_server.py
    python html_server.py ./minha_pasta
    python html_server.py ./minha_pasta 8080
    python html_server.py --port 9000
"""

import os
import sys
import http.server
import socketserver
import webbrowser
from pathlib import Path
import argparse
import time
from datetime import datetime
from typing import List, Tuple, Optional

# Constantes do projeto
VERSION = "2.0.0"
DEFAULT_PORT = 8000
SPECIAL_FOLDER = "file"
SUPPORTED_EXTENSIONS = ('.html', '.htm')
INDEX_FILENAME = "index.html"
ENCODING = 'utf-8'


def list_html_files(directory: str) -> Optional[List[Tuple[str, str]]]:
    """
    Lista todos os arquivos HTML em um diretório e na pasta especial 'file' se existir.
    
    Args:
        directory (str): Caminho do diretório para pesquisar
        
    Returns:
        Optional[List[Tuple[str, str]]]: Lista de tuplas (pasta, arquivo) ou None se erro
        
    Examples:
        >>> files = list_html_files('./minha_pasta')
        >>> print(files)  # [('root', 'index.html'), ('file', 'doc1.html')]
    """
    html_files = []
    
    try:
        # Verifica se o diretório existe e é acessível
        if not os.path.exists(directory):
            print(f"❌ Erro: Diretório '{directory}' não encontrado.")
            return None
            
        if not os.path.isdir(directory):
            print(f"❌ Erro: '{directory}' não é um diretório válido.")
            return None
        
        # Lista arquivos HTML no diretório principal
        print(f"🔍 Analisando pasta principal: {directory}")
        main_count = 0
        for file in os.listdir(directory):
            file_path = os.path.join(directory, file)
            if os.path.isfile(file_path) and file.lower().endswith(SUPPORTED_EXTENSIONS):
                html_files.append(('root', file))
                main_count += 1
        
        if main_count > 0:
            print(f"   ✅ Encontrados {main_count} arquivo(s) HTML na pasta principal")
        
        # Verifica se existe pasta especial 'file' e lista arquivos HTML dela
        special_folder_path = os.path.join(directory, SPECIAL_FOLDER)
        if os.path.exists(special_folder_path) and os.path.isdir(special_folder_path):
            print(f"📁 Encontrada pasta '{SPECIAL_FOLDER}' em: {special_folder_path}")
            special_count = 0
            
            try:
                for file in os.listdir(special_folder_path):
                    file_path = os.path.join(special_folder_path, file)
                    if os.path.isfile(file_path) and file.lower().endswith(SUPPORTED_EXTENSIONS):
                        html_files.append(('file', file))
                        special_count += 1
                        
                if special_count > 0:
                    print(f"   ✅ Encontrados {special_count} arquivo(s) HTML na pasta '{SPECIAL_FOLDER}'")
                else:
                    print(f"   ⚠️ Pasta '{SPECIAL_FOLDER}' existe mas não contém arquivos HTML")
                    
            except PermissionError:
                print(f"   ❌ Erro: Sem permissão para acessar pasta '{SPECIAL_FOLDER}'")
            except Exception as e:
                print(f"   ❌ Erro ao processar pasta '{SPECIAL_FOLDER}': {e}")
                    
    except PermissionError:
        print(f"❌ Erro: Sem permissão para acessar diretório '{directory}'.")
        return None
    except Exception as e:
        print(f"❌ Erro inesperado ao listar arquivos: {e}")
        return None
    
    # Ordena os arquivos: primeiro pasta principal, depois pasta 'file'
    return sorted(html_files, key=lambda x: (x[0], x[1].lower()))


def create_index_html(directory, html_files):
    """Cria um arquivo index.html com links para todos os arquivos HTML encontrados."""
    index_path = os.path.join(directory, "index.html")
    
    with open(index_path, 'w', encoding='utf-8') as f:
        f.write("""<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Arquivos HTML - Índice</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            max-width: 800px;
            margin: 0 auto;
            padding: 20px;
            background-color: #f5f5f5;
        }
        .container {
            background-color: white;
            padding: 30px;
            border-radius: 8px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        }
        h1 {
            color: #333;
            text-align: center;
            margin-bottom: 30px;
        }
        .section {
            margin-bottom: 30px;
        }
        .section-title {
            font-size: 20px;
            font-weight: bold;
            color: #495057;
            margin-bottom: 15px;
            border-bottom: 2px solid #007bff;
            padding-bottom: 5px;
        }
        .file-list {
            list-style: none;
            padding: 0;
        }
        .file-item {
            margin: 10px 0;
            padding: 15px;
            background-color: #f8f9fa;
            border-left: 4px solid #007bff;
            border-radius: 4px;
        }
        .file-item.file-folder {
            border-left-color: #28a745;
            background-color: #f0f8f0;
        }
        .file-item a {
            text-decoration: none;
            color: #007bff;
            font-weight: 500;
            font-size: 16px;
        }
        .file-item.file-folder a {
            color: #28a745;
        }
        .file-item a:hover {
            color: #0056b3;
            text-decoration: underline;
        }
        .file-item.file-folder a:hover {
            color: #1e7e34;
        }
        .file-count {
            text-align: center;
            color: #666;
            margin-bottom: 20px;
        }
        .no-files {
            text-align: center;
            color: #888;
            font-style: italic;
            padding: 20px;
        }
        .folder-icon {
            margin-right: 8px;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>📄 Arquivos HTML Disponíveis</h1>
""")
        
        if html_files:
            total_files = len(html_files)
            root_files = [file for folder, file in html_files if folder == 'root']
            file_folder_files = [file for folder, file in html_files if folder == 'file']
            
            f.write(f'        <p class="file-count">Encontrados {total_files} arquivo(s) HTML</p>\n')
            
            # Seção de arquivos da pasta raiz
            if root_files:
                f.write('        <div class="section">\n')
                f.write('            <h2 class="section-title">📂 Pasta Principal</h2>\n')
                f.write('            <ul class="file-list">\n')
                for file in root_files:
                    if file != "index.html":  # Não incluir o próprio index
                        f.write(f'                <li class="file-item"><a href="{file}">{file}</a></li>\n')
                f.write('            </ul>\n')
                f.write('        </div>\n')
            
            # Seção de arquivos da pasta 'file'
            if file_folder_files:
                f.write('        <div class="section">\n')
                f.write('            <h2 class="section-title">📁 Pasta "file"</h2>\n')
                f.write('            <ul class="file-list">\n')
                for file in file_folder_files:
                    f.write(f'                <li class="file-item file-folder"><a href="file/{file}"><span class="folder-icon">📄</span>{file}</a></li>\n')
                f.write('            </ul>\n')
                f.write('        </div>\n')
                
        else:
            f.write('        <div class="no-files">Nenhum arquivo HTML encontrado neste diretório.</div>\n')
        
        f.write("""    </div>
</body>
</html>""")
    
    print(f"✅ Arquivo index.html criado em: {index_path}")
    return index_path


def start_server(directory, port):
    """Inicia o servidor HTTP na pasta especificada."""
    try:
        # Muda para o diretório especificado
        os.chdir(directory)
        
        # Configura o servidor
        handler = http.server.SimpleHTTPRequestHandler
        
        with socketserver.TCPServer(("", port), handler) as httpd:
            server_url = f"http://localhost:{port}"
            print(f"\n🚀 Servidor iniciado!")
            print(f"📁 Servindo arquivos de: {directory}")
            print(f"🌐 Acesse: {server_url}")
            print(f"🔗 Índice: {server_url}/index.html")
            print("\n💡 Pressione Ctrl+C para parar o servidor\n")
            
            # Abre automaticamente no navegador
            try:
                webbrowser.open(f"{server_url}/index.html")
            except:
                print("⚠️  Não foi possível abrir o navegador automaticamente")
            
            # Inicia o servidor
            httpd.serve_forever()
            
    except OSError as e:
        if e.errno == 98:
            print(f"❌ Erro: A porta {port} já está em uso. Tente uma porta diferente.")
        else:
            print(f"❌ Erro ao iniciar servidor: {e}")
    except KeyboardInterrupt:
        print("\n\n🛑 Servidor parado pelo usuário")
    except Exception as e:
        print(f"❌ Erro inesperado: {e}")


def main():
    parser = argparse.ArgumentParser(
        description="Servidor HTTP simples para arquivos HTML",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Exemplos de uso:
  python html_server.py                     # Usa pasta atual, porta 8000
  python html_server.py ./meus_htmls        # Especifica pasta, porta 8000
  python html_server.py ./meus_htmls 8080   # Especifica pasta e porta
  python html_server.py --port 9000         # Pasta atual, porta 9000
        """
    )
    
    parser.add_argument(
        'directory', 
        nargs='?', 
        default='.', 
        help='Diretório contendo os arquivos HTML (padrão: diretório atual)'
    )
    
    parser.add_argument(
        'port', 
        nargs='?', 
        type=int, 
        default=8000,
        help='Porta para o servidor (padrão: 8000)'
    )
    
    parser.add_argument(
        '--port', 
        type=int, 
        dest='port_flag',
        help='Porta para o servidor (alternativa)'
    )
    
    args = parser.parse_args()
    
    # Se --port foi usado, sobrescreve a porta posicional
    port = args.port_flag if args.port_flag else args.port
    
    # Resolve o caminho absoluto do diretório
    directory = os.path.abspath(args.directory)
    
    print("🔍 HTML Server - Iniciando...")
    print(f"📂 Diretório: {directory}")
    print(f"🔌 Porta: {port}")
    
    # Verifica se o diretório existe
    if not os.path.isdir(directory):
        print(f"❌ Erro: O diretório '{directory}' não existe.")
        sys.exit(1)
    
    # Lista arquivos HTML
    print(f"\n🔎 Procurando arquivos HTML em: {directory}")
    html_files = list_html_files(directory)
    
    if html_files is None:
        sys.exit(1)
    
    if html_files:
        total_files = len(html_files)
        root_files = [file for folder, file in html_files if folder == 'root']
        file_folder_files = [file for folder, file in html_files if folder == 'file']
        
        print(f"✅ Encontrados {total_files} arquivo(s) HTML:")
        
        if root_files:
            print(f"   📂 Pasta principal ({len(root_files)} arquivo(s)):")
            for file in root_files:
                print(f"      - {file}")
        
        if file_folder_files:
            print(f"   📁 Pasta 'file' ({len(file_folder_files)} arquivo(s)):")
            for file in file_folder_files:
                print(f"      - file/{file}")
        
        # Cria índice
        create_index_html(directory, html_files)
    else:
        print("⚠️  Nenhum arquivo HTML encontrado no diretório especificado.")
        print("   O servidor será iniciado mesmo assim.")
        
        # Cria índice vazio
        create_index_html(directory, [])
    
    # Inicia servidor
    start_server(directory, port)


if __name__ == "__main__":
    main()