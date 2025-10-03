#!/usr/bin/env python3
"""
Demonstração completa da funcionalidade do HTML Server
com detecção da pasta 'file'
"""

from html_server import list_html_files
import os

def demo():
    print("🌐 HTML SERVER - DEMONSTRAÇÃO COMPLETA")
    print("=" * 50)
    
    # Teste 1: Pasta atual (com pasta 'file')
    print("\n🧪 TESTE 1: Pasta atual (detectando pasta 'file')")
    print("-" * 30)
    
    current_files = list_html_files('.')
    if current_files:
        print(f"✅ Total: {len(current_files)} arquivos HTML encontrados")
        
        root_files = [file for folder, file in current_files if folder == 'root']
        file_folder_files = [file for folder, file in current_files if folder == 'file']
        
        if root_files:
            print(f"📂 Pasta principal: {len(root_files)} arquivo(s)")
            for file in root_files[:3]:  # Máximo 3 para não poluir output
                print(f"   - {file}")
        
        if file_folder_files:
            print(f"📁 Pasta 'file': {len(file_folder_files)} arquivo(s)")
            for file in file_folder_files:
                print(f"   - file/{file}")
    
    # Teste 2: Pasta test_html (sem pasta 'file')
    print("\n🧪 TESTE 2: Pasta test_html (sem pasta 'file')")
    print("-" * 30)
    
    test_files = list_html_files('test_html')
    if test_files:
        print(f"✅ Total: {len(test_files)} arquivos HTML encontrados")
        
        root_files = [file for folder, file in test_files if folder == 'root']
        
        if root_files:
            print(f"📂 Pasta principal: {len(root_files)} arquivo(s)")
            for file in root_files:
                print(f"   - {file}")
    
    # Informações técnicas
    print("\n🔧 DETALHES TÉCNICOS")
    print("-" * 30)
    print("✅ Detecção automática da pasta 'file'")
    print("✅ Organização por seções no índice HTML")
    print("✅ Cores diferenciadas (azul/verde)")
    print("✅ Contador individual por seção")
    print("✅ Links funcionais para navegação")
    
    print("\n🚀 COMANDOS DE TESTE")
    print("-" * 30)
    print("python html_server.py              # Testa pasta atual (com 'file')")
    print("python html_server.py test_html    # Testa pasta sem 'file'")
    print("python html_server.py . 8080       # Porta personalizada")
    
    print("\n✨ ESTRUTURA DETECTADA")
    print("-" * 30)
    print("Pasta atual:")
    if os.path.exists('file'):
        print("├── index.html (pasta principal)")
        print("└── file/")
        for file in os.listdir('file'):
            if file.endswith('.html'):
                print(f"    └── {file}")
    else:
        print("├── Apenas arquivos da pasta principal")
    
    print("\n🎯 Funcionalidade implementada com sucesso!")

if __name__ == "__main__":
    demo()