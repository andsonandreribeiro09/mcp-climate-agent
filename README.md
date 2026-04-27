# 🌍 MCP Climate Agent (Local LLM + Ollama + FastAPI + Streamlit)

## 📌 Descrição

Este projeto implementa um **Agente de IA especializado em mudanças climáticas**, utilizando uma arquitetura moderna baseada em:

```
Usuário → LLM Local (Ollama) → MCP → Ferramentas
```

O sistema permite:

* Processar perguntas sobre clima global
* Controlar domínio (somente temas climáticos)
* Executar ferramentas externas via MCP
* Rodar 100% local (sem dependência de API externa)

---

## 🧠 Arquitetura

### 🔹 Componentes

| Componente               | Função                             |
| ------------------------ | ---------------------------------- |
| **Usuário**              | Interface (Streamlit ou terminal)  |
| **LLM Local (Ollama)**   | Interpretação da pergunta          |
| **MCP Client**           | Orquestra decisões                 |
| **MCP Server (FastAPI)** | Executa ferramentas                |
| **Tools**                | Funções como cálculo, leitura, TTS |

---

## ⚙️ Tecnologias Utilizadas

* Python 3.10+
* FastAPI
* Streamlit
* Ollama (LLM local)
* Requests
* Pyttsx3 (voz)
* AST (cálculo seguro)

---

## 📂 Estrutura do Projeto

```
Mcp/
│
├── app.py              # Interface Streamlit
├── client.py           # MCP Client (agente)
├── server.py           # MCP Server (FastAPI)
├── tools.py            # Ferramentas disponíveis
│
└── README.md
```

---

## 🚀 Instalação

### 1. Clonar o projeto

```bash
git clone <repo>
cd Mcp
```

---

### 2. Instalar dependências

```bash
pip install fastapi uvicorn streamlit requests pyttsx3
```

---

### 3. Instalar Ollama

Baixar e instalar:

👉 https://ollama.com

---

### 4. Baixar modelo leve (RECOMENDADO)

```bash
ollama pull tinyllama
```

---

## ▶️ Execução

### 🔹 1. Iniciar MCP Server

```bash
uvicorn server:app --reload --port 8000
```

---

### 🔹 2. Rodar o modelo (opcional para teste)

```bash
ollama run tinyllama
```

---

### 🔹 3. Iniciar aplicação

```bash
streamlit run app.py
```

---

## 💬 Uso

Exemplos de perguntas válidas:

```text
Qual o impacto do CO2 no aquecimento global?
Explique o efeito estufa
O que são emissões de carbono?
```

---

### ❌ Fora do domínio

```text
Quem descobriu o Brasil?
```

Resposta:

```json
{
  "tool": "unknown",
  "input": "fora_de_escopo_climatico"
}
```

---

## 🔧 Ferramentas MCP

### 🧮 calcular

Executa expressões matemáticas seguras

```json
{
  "tool": "calcular",
  "input": "2 * 10 + 5"
}
```

---

### 📄 ler_arquivo

Lê arquivos locais

---

### 🔊 falar

Converte texto em voz

---

### 🎬 apresentar_video

Abre arquivos de vídeo

---

## 🧠 Funcionamento Interno

1. Usuário envia pergunta
2. Filtro climático valida domínio
3. LLM gera resposta em JSON
4. MCP interpreta decisão
5. Tool é executada (se necessário)
6. Resultado retorna ao usuário

---

## ⚠️ Limitações

* Modelos pequenos podem:

  * Não seguir JSON corretamente
  * Gerar respostas imprecisas
* Uso limitado por memória RAM
* Sem memória de conversa (stateless)

---

## 🔥 Melhorias Futuras

* ✅ RAG com dados climáticos (IPCC)
* ✅ Memória de contexto
* ✅ Modelos mais robustos (GPU)
* ✅ Interface conversacional avançada
* ✅ Deploy em nuvem

---

## 🧪 Debug

### Verificar Ollama

```bash
ollama list
```

---

### Testar endpoint

```bash
curl http://localhost:11434/api/tags
```

---

### Problema comum

Erro:

```text
500 Internal Server Error
```

Solução:

* Usar modelo leve (`tinyllama`)
* Fechar processos antigos
* Verificar memória disponível

---

## 📌 Conclusão

Este projeto demonstra uma implementação completa de:

* Agente de IA local
* Arquitetura MCP
* Integração LLM + Tools
* Controle de domínio especializado

Ideal para estudos, pesquisa e aplicações offline de IA.

---

## 👨‍💻 Autor
Andson Andre Ribeiro

https://github.com/andsonandreribeiro09/mcp-climate-agent


Projeto desenvolvido para fins acadêmicos e experimentais em Engenharia de Software e Inteligência Artificial.

---
