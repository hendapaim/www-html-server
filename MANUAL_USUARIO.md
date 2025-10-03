# 📘 HTML Server - Manual do Usuário

**Versão:** 2.0.0  
**Data:** 03/10/2025  
**Autor:** HTML Server Project

---

## 📋 Índice

1. [Introdução](#introdução)
2. [Instalação](#instalação)
3. [Primeiros Passos](#primeiros-passos)
4. [Funcionalidades](#funcionalidades)
5. [Interface Web](#interface-web)
6. [Comandos e Opções](#comandos-e-opções)
7. [Casos de Uso](#casos-de-uso)
8. [Solução de Problemas](#solução-de-problemas)
9. [Dicas e Truques](#dicas-e-truques)
10. [FAQ](#faq)

---

## 🚀 Introdução

O **HTML Server** é um servidor HTTP local simples e poderoso, desenvolvido especificamente para visualizar e testar arquivos HTML durante o desenvolvimento. Ele detecta automaticamente arquivos HTML em sua pasta de trabalho e cria um índice navegável com interface moderna e responsiva.

### ✨ Principais Características

- **🔍 Detecção Automática**: Encontra todos os arquivos `.html` e `.htm`
- **📁 Pasta Especial**: Suporte automático para pasta "file"
- **🎨 Interface Moderna**: Design responsivo e intuitivo
- **🌐 Servidor Integrado**: HTTP server Python nativo
- **🔗 Navegação Fácil**: Links automáticos entre páginas
- **📱 Mobile-Friendly**: Interface adaptável a qualquer dispositivo

---

## 💾 Instalação

### Pré-requisitos
- Python 3.6 ou superior
- Sistema operacional: Windows, Linux ou macOS

### Instalação Rápida

1. **Baixe o projeto** para uma pasta de sua escolha
2. **Execute o instalador** (Windows):
   ```bash
   install.bat
   ```
3. **Ou verifique manualmente**:
   ```bash
   python --version
   python html_server.py --help
   ```

### Verificação da Instalação
```bash
python html_server.py --help
```

Se aparecer a ajuda do programa, está tudo funcionando! 🎉

---

## 🏃‍♂️ Primeiros Passos

### 1. Teste Básico
```bash
# Inicia servidor na pasta atual (porta 8000)
python html_server.py
```

### 2. Teste com Exemplos
```bash
# Usa os arquivos HTML de exemplo
python html_server.py test_html
```

### 3. Acesse no Navegador
O servidor abrirá automaticamente em: `http://localhost:8000`

### 4. Primeira Experiência
1. O servidor criará um arquivo `index.html` automaticamente
2. Você verá uma lista organizada dos seus arquivos HTML
3. Clique em qualquer arquivo para visualizá-lo
4. Use `Ctrl+C` no terminal para parar o servidor

---

## 🎯 Funcionalidades

### Detecção de Arquivos

**Pasta Principal:**
- Detecta arquivos `.html` e `.htm`
- Cria seção "Pasta Principal" no índice
- Cor azul na interface

**Pasta "file":**
- Detecta automaticamente se existe uma pasta chamada "file"
- Lista arquivos HTML dentro dela
- Cria seção "Pasta 'file'" no índice  
- Cor verde na interface

### Exemplo de Estrutura Detectada:
```
meu_projeto/
├── index.html          # Detectado (Pasta Principal)
├── sobre.html          # Detectado (Pasta Principal)  
├── contato.html        # Detectado (Pasta Principal)
└── file/               # Pasta especial
    ├── documento1.html # Detectado (Pasta "file")
    └── relatorio.html  # Detectado (Pasta "file")
```

### Interface Gerada:
- **📂 Pasta Principal (3 arquivos)**
  - index.html
  - sobre.html  
  - contato.html
- **📁 Pasta "file" (2 arquivos)**
  - documento1.html
  - relatorio.html

---

## 🖥️ Interface Web

### Layout da Página Index

```
┌─────────────────────────────────────┐
│           📄 Arquivos HTML          │
│             Disponíveis             │
│                                     │
│    Encontrados X arquivo(s) HTML    │
│                                     │
│  📂 Pasta Principal                 │
│  ┌─────────────────────────────────┐ │
│  │  📄 arquivo1.html              │ │
│  │  📄 arquivo2.html              │ │
│  └─────────────────────────────────┘ │
│                                     │
│  📁 Pasta "file"                    │
│  ┌─────────────────────────────────┐ │
│  │  📄 doc1.html                  │ │
│  │  📄 doc2.html                  │ │
│  └─────────────────────────────────┘ │
│                                     │
│       HTML Server v2.0.0           │
└─────────────────────────────────────┘
```

### Características Visuais

- **Design Responsivo**: Adapta-se a qualquer tamanho de tela
- **Cores Intuitivas**: Azul para pasta principal, verde para pasta "file"
- **Efeitos Hover**: Animações suaves ao passar o mouse
- **Tipografia Clara**: Fonte legível e moderna
- **Navegação Intuitiva**: Links bem definidos

---

## ⌨️ Comandos e Opções

### Sintaxe Básica
```bash
python html_server.py [pasta] [porta]
python html_server.py [opções]
```

### Exemplos Práticos

**Uso Básico:**
```bash
# Pasta atual, porta 8000
python html_server.py

# Pasta específica, porta 8000  
python html_server.py ./minha_pasta

# Pasta atual, porta específica
python html_server.py . 8080

# Pasta e porta específicas
python html_server.py ./docs 9000
```

**Opções Avançadas:**
```bash
# Usando parâmetro nomeado
python html_server.py --port 8080

# Ajuda completa
python html_server.py --help

# Combinando opções
python html_server.py ./site --port 3000
```

### Parâmetros Disponíveis

| Parâmetro | Tipo | Padrão | Descrição |
|-----------|------|--------|-----------|
| `pasta` | String | `.` | Diretório com arquivos HTML |
| `porta` | Integer | `8000` | Porta do servidor HTTP |
| `--port` | Integer | - | Porta alternativa |
| `--help` | - | - | Exibe ajuda completa |

---

## 💼 Casos de Uso

### 1. Desenvolvimento Web Local
```bash
# Testar site durante desenvolvimento
python html_server.py ./meu_site
```
**Ideal para:** Desenvolvimento front-end, teste de responsividade, debugging

### 2. Apresentações HTML
```bash
# Servir slides de apresentação
python html_server.py ./apresentacao 8080
```
**Ideal para:** Slides reveal.js, apresentações interativas, demos

### 3. Documentação de Projeto
```bash
# Servir documentação HTML
python html_server.py ./docs
```
**Ideal para:** Manuais, wikis, documentação técnica

### 4. Protótipos Rápidos
```bash
# Visualizar protótipos HTML/CSS
python html_server.py ./prototipos
```
**Ideal para:** Mockups, wireframes, testes de layout

### 5. Portfolio Local
```bash
# Mostrar trabalhos em HTML
python html_server.py ./portfolio
```
**Ideal para:** Showcases, galleries, demonstrações

### 6. Organização com Pasta "file"
```
projeto/
├── index.html          # Página principal
├── sobre.html          # Página sobre
└── file/
    ├── manual.html     # Documentação
    └── relatorio.html  # Relatórios
```
**Ideal para:** Separar conteúdo principal de documentos auxiliares

---

## 🔧 Solução de Problemas

### Problemas Comuns

#### ❌ "Python não é reconhecido"
```
'python' is not recognized as an internal or external command
```
**Solução:**
1. Instalar Python do site oficial
2. Durante instalação, marcar "Add Python to PATH"
3. Reiniciar o terminal
4. Testar: `python --version`

#### ❌ Porta em uso
```
❌ Erro: A porta 8000 já está em uso
```
**Solução:**
```bash
# Use porta alternativa
python html_server.py . 8080
python html_server.py . 9000
```

#### ❌ Diretório não encontrado
```
❌ Erro: Diretório './pasta' não existe
```
**Solução:**
1. Verificar se a pasta existe
2. Usar caminho absoluto: `C:\caminho\para\pasta`
3. Verificar permissões de acesso

#### ❌ Sem permissão de acesso
```
❌ Erro: Sem permissão para acessar o diretório
```
**Solução:**
1. Executar como administrador (Windows)
2. Verificar permissões da pasta
3. Usar pasta com acesso liberado

#### ❌ Navegador não abre
```
⚠️ Não foi possível abrir o navegador automaticamente
```
**Solução:**
1. Abrir manualmente: `http://localhost:8000`
2. Verificar se há navegador instalado
3. O servidor continua funcionando normalmente

### Logs e Debugging

O servidor fornece informações detalhadas:

```
🔍 HTML Server v2.0.0 - Iniciando...
📂 Diretório: C:\meu\projeto
🔌 Porta: 8000
🔍 Analisando pasta principal: C:\meu\projeto
   ✅ Encontrados 3 arquivo(s) HTML na pasta principal
📁 Encontrada pasta 'file' em: C:\meu\projeto\file
   ✅ Encontrados 2 arquivo(s) HTML na pasta 'file'
✅ Arquivo index.html criado em: C:\meu\projeto\index.html
🚀 Servidor iniciado!
🌐 Acesse: http://localhost:8000
```

---

## 💡 Dicas e Truques

### 1. Organizando Arquivos
```
projeto/
├── index.html          # Homepage
├── pages/
│   ├── about.html      # Outras páginas
│   └── contact.html
└── file/
    ├── docs.html       # Documentação
    └── manual.html     # Manuais
```

### 2. Usando Portas Específicas
```bash
# Desenvolvimento: porta 3000
python html_server.py ./dev 3000

# Testes: porta 8080  
python html_server.py ./test 8080

# Produção local: porta 80 (requer admin)
python html_server.py ./prod 80
```

### 3. Múltiplos Servidores
```bash
# Terminal 1: Desenvolvimento
python html_server.py ./dev 3000

# Terminal 2: Testes  
python html_server.py ./test 8080
```

### 4. Atalhos Rápidos (Windows)
Após instalar com `install.bat`:
- `start_server.bat` - Inicia na pasta atual
- `start_server_test.bat` - Inicia com exemplos

### 5. Integração com Editores
- **VS Code**: Terminal integrado
- **Sublime Text**: Build system customizado
- **Atom**: Terminal packages

### 6. Monitoramento de Arquivos
O servidor não recarrega automaticamente. Para mudanças:
1. Salvar arquivo HTML
2. F5 no navegador para atualizar

---

## ❓ FAQ (Perguntas Frequentes)

### Q: O servidor funciona offline?
**R:** Sim! É completamente local e não precisa de internet.

### Q: Posso usar com qualquer framework HTML?
**R:** Sim! Bootstrap, Tailwind, Foundation, etc. - todos funcionam.

### Q: Há limite de arquivos?
**R:** Não há limite fixo, mas performance depende da quantidade.

### Q: Como parar o servidor?
**R:** Pressione `Ctrl+C` no terminal.

### Q: Posso acessar de outros dispositivos?
**R:** Não por padrão. É localhost apenas por segurança.

### Q: Funciona com CSS e JavaScript externos?
**R:** Sim! Todos os recursos HTML padrão são suportados.

### Q: Posso customizar a aparência do índice?
**R:** Edite o arquivo `config.py` para alterar cores e estilos.

### Q: O que é a pasta "file"?
**R:** Uma pasta especial detectada automaticamente para organizar documentos.

### Q: Funciona no Linux/Mac?
**R:** Sim! É multiplataforma.

### Q: Preciso instalar dependências?
**R:** Não! Usa apenas módulos nativos do Python.

---

## 🆘 Suporte

### Documentação Adicional
- `README.md` - Documentação técnica
- `VERSION.txt` - Histórico de versões
- `PROJETO_INFO.txt` - Informações do projeto

### Arquivos de Configuração
- `config.py` - Configurações avançadas
- `html_server.py` - Código principal

### Ferramentas de Debug
- `test_detection.py` - Testa detecção de arquivos
- `demo.py` - Demonstração completa

---

## 🎉 Conclusão

O HTML Server v2.0.0 é uma ferramenta poderosa e simples para desenvolvimento web local. Com sua interface moderna, detecção automática de arquivos e suporte à pasta "file", ele facilita o trabalho com projetos HTML de qualquer tamanho.

**Principais Benefícios:**
- ⚡ Configuração zero
- 🔄 Detecção automática
- 🎨 Interface moderna
- 📱 Responsivo
- 🛡️ Seguro (localhost)
- 🚀 Rápido e eficiente

---

**Desenvolvido com ❤️ pelo HTML Server Project**  
**Versão 2.0.0 - 03/10/2025**