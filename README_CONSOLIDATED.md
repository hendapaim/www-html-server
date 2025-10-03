# 🌐 HTML Server v2.0.0

**Servidor HTTP simples para desenvolvimento e visualização de arquivos HTML**

Detecta automaticamente arquivos HTML na pasta principal e na subpasta especial "file", gerando um índice navegável com interface moderna e responsiva.

---

## ⚡ Início Rápido

### Windows
```cmd
# Instalar e executar
install.bat

# Ou executar diretamente
python html_server.py
```

### Linux/Mac
```bash
python3 html_server.py
```

**Acesse:** `http://localhost:8000`

---

## 🚀 Como Usar

### Comandos Básicos
```bash
# Pasta atual, porta 8000
python html_server.py

# Pasta específica
python html_server.py ./minha_pasta

# Porta personalizada  
python html_server.py ./minha_pasta 8080

# Testar com exemplos
python html_server.py test_html
```

### Estrutura de Pastas Suportada
```
meu_projeto/
├── index.html          # Pasta principal (cor azul)
├── sobre.html          # Pasta principal
└── file/               # Pasta especial (cor verde)
    ├── doc1.html       # Detectado automaticamente
    └── doc2.html       # Detectado automaticamente
```

---

## ✨ Funcionalidades

- 🔍 **Detecção Automática**: Encontra arquivos `.html` e `.htm`
- 📁 **Pasta Especial "file"**: Detecta e organiza automaticamente
- 🎨 **Interface Moderna**: Design responsivo com seções coloridas
- 🌐 **Servidor HTTP**: Baseado no módulo nativo do Python
- 🔗 **Navegação Intuitiva**: Links automáticos entre páginas
- 📱 **Mobile-Friendly**: Interface adaptável a qualquer dispositivo
- ⚡ **Abertura Automática**: Abre no navegador automaticamente
- 🛠️ **Zero Configuração**: Funciona imediatamente

---

## 🎯 Interface Gerada

O servidor cria automaticamente um índice como este:

```
📄 Arquivos HTML Disponíveis
Encontrados X arquivo(s) HTML

📂 Pasta Principal (Y arquivos)
├── index.html
├── sobre.html  
└── contato.html

📁 Pasta "file" (Z arquivos)
├── documento1.html
├── relatorio.html
└── manual.html
```

---

## 💼 Casos de Uso

- **Desenvolvimento Web**: Testar sites localmente
- **Apresentações**: Servir slides HTML
- **Protótipos**: Visualizar layouts rapidamente  
- **Documentação**: Servir manuais em HTML
- **Portfólios**: Mostrar trabalhos localmente
- **Aprendizado**: Estudar HTML/CSS/JavaScript

---

## 🔧 Solução de Problemas

### Python não encontrado
```
'python' is not recognized...
```
**Solução:** Instalar Python e adicionar ao PATH

### Porta em uso
```
❌ Erro: A porta 8000 já está em uso
```
**Solução:** `python html_server.py . 8080`

### Pasta não encontrada
**Solução:** Verificar se o caminho existe e tem permissões

### Navegador não abre
**Solução:** Abrir manualmente `http://localhost:8000`

---

## ⚙️ Requisitos

- **Python**: 3.6 ou superior
- **SO**: Windows, Linux ou macOS
- **Navegador**: Qualquer navegador moderno
- **Dependências**: Nenhuma (usa módulos nativos do Python)

---

## 📋 Parâmetros

| Parâmetro | Tipo | Padrão | Descrição |
|-----------|------|--------|-----------|
| `pasta` | String | `.` | Diretório com arquivos HTML |
| `porta` | Integer | `8000` | Porta do servidor |
| `--port` | Integer | - | Porta alternativa |
| `--help` | - | - | Ajuda |

---

## 🎨 Exemplos HTML Incluídos

O projeto inclui exemplos na pasta `test_html/`:

1. **exemplo1.html** - Página simples demonstrativa
2. **exemplo2.html** - Formulários e tabelas  
3. **galeria.html** - Layout tipo portfólio
4. **dashboard.html** - Dashboard moderno com animações

**Teste:** `python html_server.py test_html`

---

## 📚 Documentação Técnica

### Arquivos do Projeto
```
html-server-project/
├── html_server.py      # Script principal
├── README.md          # Esta documentação  
├── install.bat        # Instalador Windows
└── test_html/         # Exemplos HTML
    ├── exemplo1.html
    ├── exemplo2.html
    ├── galeria.html
    └── dashboard.html
```

### Funcionalidades Técnicas
- **Detecção de arquivos**: Busca recursiva por .html/.htm
- **Geração de índice**: HTML responsivo com CSS moderno
- **Servidor HTTP**: SimpleHTTPRequestHandler do Python
- **Tratamento de erros**: Validação de paths e permissões
- **Interface responsiva**: CSS Grid e Flexbox
- **Cores diferenciadas**: Azul (principal) e Verde (pasta "file")

---

## 🚨 Limitações e Segurança

- **Uso local apenas**: Não usar em produção
- **Sem HTTPS**: Apenas HTTP para desenvolvimento
- **Sem autenticação**: Acesso livre ao localhost
- **Sem logs avançados**: Logs básicos do Python
- **Performance**: Adequado para desenvolvimento, não produção

---

## 🎉 Versão e Changelog

**Versão Atual: 2.0.0** (03/10/2025)

### v2.0.0 - Versão Final
- ✅ Detecção automática da pasta "file"
- ✅ Interface com seções organizadas
- ✅ Cores diferenciadas por seção
- ✅ Design responsivo otimizado
- ✅ Documentação completa
- ✅ Scripts de instalação
- ✅ Exemplos práticos diversos

### v1.0.0 - Versão Inicial  
- ✅ Servidor HTTP básico
- ✅ Detecção de arquivos HTML
- ✅ Geração de índice simples

---

## 💡 Dicas e Truques

### Múltiplos Servidores
```bash
# Terminal 1: Desenvolvimento
python html_server.py ./dev 3000

# Terminal 2: Testes
python html_server.py ./test 8080
```

### Organização de Arquivos
```
projeto/
├── index.html          # Homepage
├── pages/              # Outras páginas  
│   ├── about.html
│   └── contact.html
└── file/               # Documentos especiais
    ├── manual.html
    └── specs.html
```

### Integração com Editores
- **VS Code**: Use o terminal integrado
- **Sublime Text**: Configure build system
- **Atom**: Use packages de terminal

### Performance
- **Arquivos pequenos**: Melhor performance
- **Imagens otimizadas**: Use formatos modernos
- **CSS/JS externos**: Funcionam normalmente

---

## ❓ FAQ

**P: Funciona offline?**  
R: Sim, é completamente local.

**P: Posso usar com frameworks?**  
R: Sim, Bootstrap, Tailwind, etc. funcionam.

**P: Há limite de arquivos?**  
R: Não há limite fixo, depende da performance.

**P: Como parar o servidor?**  
R: Pressione `Ctrl+C` no terminal.

**P: Funciona em outros dispositivos?**  
R: Não, apenas localhost por segurança.

**P: Posso customizar a interface?**  
R: Sim, editando o código Python.

**P: Funciona com CSS/JS externos?**  
R: Sim, todos os recursos HTML são suportados.

**P: É seguro?**  
R: Sim para desenvolvimento local. Não usar em produção.

---

## 🛠️ Para Desenvolvedores

### Estrutura do Código
```python
# Principais funções:
list_html_files()       # Detecta arquivos HTML
create_index_html()     # Gera interface
start_server()          # Inicia servidor HTTP
```

### Personalização
- **Cores**: Modifique variáveis CSS no código
- **Layout**: Altere templates HTML
- **Comportamento**: Edite parâmetros de configuração
- **Extensões**: Adicione suporte a outros tipos de arquivo

### Extensões Possíveis
- Suporte a mais tipos de arquivo
- Interface de administração
- Logs avançados
- Configuração via arquivo JSON
- Hot reload automático
- Múltiplas pastas especiais

---

## 🤝 Contribuição

Este é um projeto educacional. Contribuições são bem-vindas:

- 🔄 Fork e adaptação
- ✨ Melhorias de funcionalidades  
- 📝 Tradução da documentação
- 🐛 Correção de bugs
- 💡 Sugestões de melhoria

---

## 📄 Licença

**Open Source** - Livre para uso pessoal e educacional.

---

## 🔗 Links Úteis

- [Python HTTP Server Docs](https://docs.python.org/3/library/http.server.html)
- [HTML MDN Docs](https://developer.mozilla.org/pt-BR/docs/Web/HTML)  
- [CSS W3Schools](https://www.w3schools.com/css/)
- [Python Download](https://python.org/downloads/)

---

## ⭐ Conclusão

O HTML Server v2.0.0 é uma ferramenta simples e eficaz para desenvolvimento web local. Com sua interface moderna, detecção automática da pasta "file" e facilidade de uso, ele acelera o workflow de desenvolvimento e prototipação.

**Principais benefícios:**
- ⚡ Zero configuração
- 🎨 Interface moderna
- 📱 Totalmente responsivo  
- 🔍 Detecção inteligente
- 🛡️ Seguro para desenvolvimento
- 🚀 Rápido e eficiente

---

**Desenvolvido com ❤️ para a comunidade de desenvolvimento web**  
**HTML Server v2.0.0 - 03/10/2025**

---

💡 **Dica final**: Use este servidor para qualquer pasta com arquivos HTML - ele criará automaticamente um índice navegável profissional!