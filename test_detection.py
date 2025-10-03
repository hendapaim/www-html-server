#!/usr/bin/env python3
"""
Script de teste para verificar a detecção de arquivos HTML
"""

from html_server import list_html_files, create_index_html

def test_file_detection():
    print("🧪 Testando detecção de arquivos HTML...")
    print("=" * 50)
    
    # Testa a detecção de arquivos
    html_files = list_html_files('.')
    
    if html_files:
        print(f"\n✅ Encontrados {len(html_files)} arquivo(s) HTML:")
        
        root_files = [file for folder, file in html_files if folder == 'root']
        file_folder_files = [file for folder, file in html_files if folder == 'file']
        
        if root_files:
            print(f"\n📂 Pasta principal ({len(root_files)} arquivo(s)):")
            for file in root_files:
                print(f"   - {file}")
        
        if file_folder_files:
            print(f"\n📁 Pasta 'file' ({len(file_folder_files)} arquivo(s)):")
            for file in file_folder_files:
                print(f"   - file/{file}")
        
        print(f"\n🔧 Criando arquivo index.html de teste...")
        create_index_html('.', html_files)
        print("✅ Teste concluído!")
        
    else:
        print("❌ Nenhum arquivo HTML encontrado")

if __name__ == "__main__":
    test_file_detection()