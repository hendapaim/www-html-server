# 🌐 WWW HTML Server v0.1 - Servidor HTTP Simples Offline

**Servidor HTTP local profissional para desenvolvimento e visualização de arquivos HTML**

Este projeto oferece um servidor HTTP simples e poderoso, desenvolvido em Python, que detecta automaticamente arquivos HTML na pasta principal e na subpasta especial "<b>file</b>", gerando um índice navegável com interface moderna e responsiva.

**✨ Versão 0.1 - Release Final**  
**📅 03/10/2025**

## 📁 Arquivos Criados

- `html_server.py` - Script principal do servidor
- `html_server.bat` - Script batch para facilitar execução no Windows
- `test_html/` - Pasta com arquivos HTML de exemplo
- `README.md` - Este arquivo de instruções

## 🚀 Como Usar

### Opção 1: Usando Python diretamente

```bash
# Servir pasta atual na porta 8000
python html_server.py

# Servir pasta específica na porta 8000
python html_server.py ./test_html

# Servir pasta específica em porta personalizada
python html_server.py ./test_html 8080

# Usando parâmetro --port
python html_server.py ./test_html --port 9000
```

### Opção 2: Usando o script batch (Windows)

```cmd
# Servir pasta atual
html_server.bat

# Servir pasta específica
html_server.bat test_html

# Servir pasta específica em porta personalizada
html_server.bat test_html 8080
```

## 📋 Funcionalidades

### ✅ Principais Recursos

- **Detecção Automática**: Encontra todos os arquivos `.html` e `.htm` na pasta principal
- **Detecção da Pasta 'file'**: Identifica automaticamente arquivos HTML na pasta "file"
- **Índice Automático**: Cria um arquivo `index.html` com links organizados por seções
- **Interface Responsiva**: Design moderno e adaptável para diferentes telas
- **Abertura Automática**: Abre automaticamente no navegador padrão
- **Multiplataforma**: Funciona no Windows, Linux e macOS

### 🎨 Interface

- Lista organizada de todos os arquivos HTML
- Separação automática por seções (pasta principal e pasta "file")
- Contador de arquivos encontrados por seção
- Design limpo e profissional com cores diferenciadas
- Links de navegação entre páginas

### ⚙️ Configurações

- **Porta padrão**: 8000
- **Diretório padrão**: Pasta atual
- **Codificação**: UTF-8 (suporte completo a acentos)
- **Navegação**: Links automáticos de volta ao índice

## 📁 Funcionalidade Especial: Pasta "file"

O servidor agora detecta automaticamente uma pasta chamada **"file"** no diretório especificado e organiza os arquivos HTML de forma separada:

### ✨ Características:
- **Detecção Automática**: Se existir uma pasta "file", o servidor a detecta automaticamente
- **Organização Visual**: Arquivos são organizados em seções separadas no índice
- **Estilo Diferenciado**: Arquivos da pasta "file" têm visual próprio (cor verde)
- **Navegação Intuitiva**: Links funcionais entre todas as páginas

### 📂 Estrutura de Pastas Suportada:
```
sua_pasta/
├── arquivo1.html          # Pasta principal
├── arquivo2.html          # Pasta principal
└── file/                  # Pasta especial
    ├── documento1.html    # Detectado automaticamente
    └── relatorio.html     # Detectado automaticamente
```

### 🎨 Interface Resultante:
- **Seção "Pasta Principal"**: Arquivos da pasta raíz (cor azul)
- **Seção "Pasta 'file'"**: Arquivos da subpasta "file" (cor verde)
- **Contador Individual**: Mostra quantos arquivos em cada seção

## 🔧 Requisitos

- Python 3.x instalado
- Módulos utilizados (todos nativos do Python):
  - `http.server`
  - `socketserver`
  - `webbrowser`
  - `os`, `sys`, `pathlib`, `argparse`

## 📖 Exemplos Práticos

### Desenvolvimento Web Local

```bash
# Para testar seus arquivos HTML localmente
python html_server.py ./meu_site

# Acessar no navegador: http://localhost:8000
```

### Apresentação de Projeto

```bash
# Servir apresentação HTML em porta específica
python html_server.py ./apresentacao 8080

# Compartilhar no localhost: http://localhost:8080
```

### Teste de Páginas Estáticas

```bash
# Testar múltiplas páginas HTML
python html_server.py ./paginas_teste
```

## 🎯 Casos de Uso

- **Desenvolvimento Local**: Testar sites estáticos durante desenvolvimento
- **Apresentações**: Servir slides ou apresentações em HTML
- **Protótipos**: Visualizar protótipos HTML/CSS rapidamente
- **Documentação**: Servir documentação em HTML (pasta principal + pasta "file")
- **Portfólios**: Visualizar trabalhos em HTML localmente
- **Organização de Arquivos**: Separar arquivos por tipo usando a pasta "file"

## 🛡️ Segurança

- ⚠️ **Apenas para uso local**: Este servidor é destinado para desenvolvimento/teste local
- ⚠️ **Não usar em produção**: Não possui recursos de segurança para ambiente de produção
- ⚠️ **Rede local**: O servidor fica disponível apenas no localhost por padrão

## 🔧 Solução de Problemas

### Porta em uso
```
❌ Erro: A porta 8000 já está em uso. Tente uma porta diferente.
```
**Solução**: Use uma porta diferente: `python html_server.py . 8080`

### Python não encontrado
```
'python' is not recognized as an internal or external command
```
**Solução**: Verifique se o Python está instalado e configurado no PATH do sistema

### Pasta não encontrada
```
❌ Erro: O diretório './pasta' não existe.
```
**Solução**: Verifique se o caminho da pasta está correto

## 📊 Status e Logs

O script fornece informações detalhadas durante execução:

- 🔍 Pasta sendo servida
- 🔌 Porta utilizada
- 📄 Arquivos HTML encontrados
- 🌐 URL de acesso
- ⚠️ Erros e avisos

## 🏃‍♂️ Teste Rápido

1. Execute: `python html_server.py test_html`
2. Abra o navegador em: http://localhost:8000
3. Navegue pelos exemplos criados

## ⌨️ Comandos de Controle

- **Parar servidor**: `Ctrl + C`
- **Ver ajuda**: `python html_server.py --help`

---

## 📚 Documentação Completa

### 📄 Arquivos de Documentação
- **README.md** - Esta documentação principal
- **MANUAL_USUARIO.md** - Manual completo do usuário com exemplos
- **VERSION.txt** - Histórico detalhado de versões e changelog
- **PROJETO_INFO.txt** - Informações técnicas do projeto
- **config.py** - Arquivo de configuração avançado

### 🛠️ Scripts Auxiliares
- **install.bat** - Instalador completo para Windows
- **setup.bat** - Verificação rápida do ambiente
- **test_detection.py** - Testa detecção de arquivos
- **demo.py** - Demonstração completa das funcionalidades

### 🎁 Atalhos Rápidos (criados após install.bat)
- **start_server.bat** - Inicia servidor na pasta atual
- **start_server_test.bat** - Inicia com arquivos de exemplo

---

## 🚀 Instalação Rápida

### Windows (Recomendado)
```cmd
# Execute o instalador completo
install.bat

# Ou instalação rápida
setup.bat
```

### Linux/Mac
```bash
# Verificar Python
python3 --version

# Testar funcionamento
python3 html_server.py --help
```

---

## 🎨 Exemplos Visuais

O projeto inclui 4 páginas HTML de exemplo na pasta `test_html/`:

1. **exemplo1.html** - Página simples demonstrativa
2. **exemplo2.html** - Formulários e tabelas
3. **galeria.html** - Layout tipo portfólio
4. **dashboard.html** - Dashboard moderno com animações ✨

**Teste agora:**
```bash
python html_server.py test_html
```

---

## 📊 Estatísticas do Projeto

- **📁 Arquivos**: 15+ arquivos no projeto completo
- **🗜️ Linhas de código**: 1000+ linhas (Python + HTML + CSS + JS)
- **🌍 Idiomas**: Português (principal) + English (suporte)
- **💻 Plataformas**: Windows, Linux, macOS
- **🔍 Tamanho**: ~200KB (projeto completo)

---

## 🤝 Contribuição

Este é um projeto educacional e de demonstração. Sinta-se livre para:
- 🔄 Fazer fork e adaptar
- ✨ Melhorar funcionalidades
- 📝 Traduzir documentação
- 🐛 Reportar bugs (crie issues)
- 💡 Sugerir melhorias

---

## 📜 Licença

**Open Source** - Uso livre para projetos pessoais e educacionais.

---

## 🔗 Links Úteis

- **Documentação Python HTTP Server**: https://docs.python.org/3/library/http.server.html
- **MDN Web Docs HTML**: https://developer.mozilla.org/pt-BR/docs/Web/HTML
- **W3Schools CSS**: https://www.w3schools.com/css/

---

## ❤️ Agradecimentos

Obrigado por usar o HTML Server! Desenvolvido com ❤️ para a comunidade de desenvolvimento web.

**🎆 Versão 2.0.0 - Projeto Finalizado!**

———

💡 **Dica Final**: Use este servidor para qualquer pasta com arquivos HTML - ele criará automaticamente um índice navegável profissional para facilitar o acesso aos seus arquivos!
