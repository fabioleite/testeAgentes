# QUICK START GUIDE - Multi-Agent System

## ✅ O que foi feito

Seu VS Code foi configurado com sucesso para trabalhar com a suite de agentes multiagentes da Anthropic!

### 📦 Estrutura do Projeto

```
teste de agentes/
├── .vscode/               # Configurações do VS Code
│   ├── settings.json     # Configurações Python e editor
│   ├── launch.json       # Configurações de debug
│   └── extensions.json   # Extensões recomendadas
├── config/               # Configuração da aplicação
│   ├── settings.py       # Variáveis de ambiente
│   └── __init__.py
├── agents/               # Sistema de agentes
│   ├── base_agent.py     # Classe base para agentes
│   └── __init__.py
├── tools/                # Ferramentas disponíveis
│   ├── base_tools.py     # Definição de ferramentas
│   └── __init__.py
├── src/                  # Aplicação principal
│   └── main.py          # CLI interface
├── examples/             # Exemplos de uso
│   ├── example_single_agent.py      # Um agente
│   └── example_multi_agent.py       # Múltiplos agentes
├── venv/                # Ambiente virtual Python (criado)
├── requirements.txt     # Dependências instaladas
├── .env.example        # Template de variáveis de ambiente
├── .env               # Seu arquivo .env (crie a partir do example)
├── .gitignore        # Git ignore rules
├── README.md         # Documentação completa
├── setup.bat         # Script de setup (Windows)
└── setup.sh         # Script de setup (macOS/Linux)
```

### 🔧 Próximos Passos

#### 1. Configurar Chave API

Você precisa adicionar sua chave API da Anthropic:

**Opção A - Editar .env (Windows/macOS/Linux):**
```bash
# Copie .env.example para .env se ainda não tiver feito
cp .env.example .env
```

Então abra o arquivo `.env` e adicione:
```
ANTHROPIC_API_KEY=sk_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
```

#### 2. Ativar Ambiente Virtual

**Windows:**
```bash
venv\Scripts\activate
```

**macOS/Linux:**
```bash
source venv/bin/activate
```

#### 3. Testar Instalação

```bash
# Ver os agentes disponíveis
python src/main.py --list

# Enviar mensagem simples
python src/main.py --agent general --message "Qual é 5 + 3?"

# Modo interativo
python src/main.py
```

### 🤖 Usando os Agentes

#### Modo Interativo
```bash
python src/main.py
# ou para agente específico
python src/main.py --agent analyst
```

#### Modo Single Message
```bash
python src/main.py --agent general --message "Sua pergunta aqui"
```

#### Agentes Disponíveis

| Agente | Rol | Ferramentas |
|--------|-----|-----------|
| **general** | Assistente de propósito geral | Todas |
| **analyst** | Análise de dados | Calculadora, Dados |
| **researcher** | Pesquisa | Busca |

### 🛠️ Ferramentas Disponíveis

Os agentes podem usar as seguintes ferramentas automaticamente:

| Ferramenta | Descrição |
|----------|-----------|
| **calculator** | Operações matemáticas (add, subtract, multiply, divide) |
| **search_information** | Busca de informações |
| **get_current_data** | Obtém dados do sistema |

### 📚 Executar Exemplos

```bash
# Exemplo 1: Um agente realizando cálculos
python examples/example_single_agent.py

# Exemplo 2: Múltiplos agentes colaborando
python examples/example_multi_agent.py
```

### 🐛 Debug no VS Code

O VS Code foi configurado com várias configurações de debug. Pressione `F5` e escolha:

- **Python: Main CLI** - Executa o CLI principal
- **Python: Single Agent Example** - Executa exemplo de um agente
- **Python: Multi-Agent Example** - Executa exemplo de múltiplos agentes
- **Python: Interactive Mode** - Modo interativo

### 📝 Criar Novos Agentes

```python
from agents.base_agent import BaseAgent

# Criar um agente personalizado
meu_agente = BaseAgent(
    name="Meu Agente",
    role="Descrição do papel",
    tools=["calculator", "search_information"],
    max_iterations=10
)

# Usar o agente
resposta = meu_agente.chat("Sua pergunta aqui")
print(resposta)
```

### 🔌 Adicionar Novas Ferramentas

1. Defina a função em `tools/base_tools.py`
2. Registre em `TOOLS_REGISTRY`
3. Atribua ao agente: `tools=["sua_ferramenta"]`

Exemplo:
```python
def minha_ferramenta(param1: str) -> str:
    """Descrição."""
    return resultado

TOOLS_REGISTRY["minha_ferramenta"] = ToolDefinition(
    name="minha_ferramenta",
    description="Descrição da ferramenta",
    input_schema={...}
)
```

### 📖 Documentação

- [README.md](README.md) - Documentação completa
- [Docs do Anthropic](https://docs.anthropic.com)
- [API de Agentes](https://docs.anthropic.com/en/docs/build-a-system-prompt-for-claude#use-xml-tags-for-examples)

### 💡 Dicas

1. **Tool Use (Function Calling)** - Os agentes podem chamar ferramentas automaticamente
2. **Reasoning** - Use os modelos com reasoning para análises profundas
3. **Histórico de Conversa** - Cada agente mantém contexto entre mensagens
4. **Loops Agentic** - O sistema processa automaticamente as chamadas de ferramentas

### ❓ Troubleshooting

**"ANTHROPIC_API_KEY not found"**
- Verifique se criou o arquivo `.env`
- Confirme que adicionou a chave corretamente

**"ModuleNotFoundError"**
- Ative o venv: `venv\Scripts\activate` (Windows) ou `source venv/bin/activate` (Mac/Linux)
- Reinstale as dependências: `pip install -r requirements.txt`

**Problemas com import**
- VS Code pode precisar ser reiniciado após ativar o venv
- Verifique se o Python path está correto em `.vscode/settings.json`

### 🚀 Próximas Etapas Sugeridas

1. ✅ Adicionar sua chave API ao `.env`
2. ✅ Testar com `python src/main.py --list`
3. ✅ Executar um dos exemplos
4. ✅ Criar um agente personalizado para seu caso de uso
5. ✅ Adicionar ferramentas customizadas conforme necessário

---

**Tudo pronto!** Você agora pode começar a criar agentes inteligentes com a API da Anthropic. 🎉
