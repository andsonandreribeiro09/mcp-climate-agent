from client import MCPClient
import json
import re

client = MCPClient()

# =========================
# 🌍 SYSTEM PROMPT OTIMIZADO
# =========================
SYSTEM = """
Você é um agente especialista em mudanças climáticas globais.

Domínio:
- Aquecimento global
- Mudanças climáticas
- CO2, metano, efeito estufa
- Energia renovável
- IPCC, COP, ONU
- Impactos ambientais

REGRAS:
1. Só responda dentro desse domínio.
2. Fora do domínio:
{
  "tool": "unknown",
  "input": "fora_de_escopo_climatico"
}
3. Sempre responda em JSON válido.
4. Nunca invente ferramentas.
5. Nunca invente conceitos técnicos.
6. MCP = Model Context Protocol.

Ferramentas:
- calcular
- ler_arquivo

Formato:
{
  "tool": "...",
  "input": "..."
}
"""

# =========================
# 🌍 FILTRO RÁPIDO
# =========================
def is_climate_related(text: str):
    keywords = [
        "clima", "climático", "aquecimento global",
        "carbono", "co2", "emissões",
        "efeito estufa", "metano",
        "energia renovável", "ipcc", "cop",
        "desmatamento", "temperatura"
    ]
    return any(k in text.lower() for k in keywords)

# =========================
# 🧼 PARSER ROBUSTO
# =========================
def safe_parse(text):
    try:
        # tenta JSON direto
        return json.loads(text)
    except:
        # tenta extrair JSON do meio
        match = re.search(r"\{.*\}", text, re.DOTALL)
        if match:
            try:
                return json.loads(match.group())
            except:
                pass
    return {"tool": "unknown", "input": "parse_error"}

# =========================
# 🤖 AGENTE PRINCIPAL
# =========================
def agent(pergunta):

    # 🚫 bloqueio prévio
    if not is_climate_related(pergunta):
        return {
            "status": "blocked",
            "reason": "fora_de_escopo_climatico"
        }

    messages = [
        {"role": "system", "content": SYSTEM},
        {"role": "user", "content": pergunta}
    ]

    resposta = client.call_llm(messages)

    decision = safe_parse(resposta)

    tool = decision.get("tool", "unknown")
    input_data = decision.get("input", "")

    # =========================
    # 🔒 CONTROLE DE SEGURANÇA
    # =========================
    allowed_tools = ["calcular", "ler_arquivo"]

    if tool not in allowed_tools:
        return {
            "status": "fallback",
            "raw": resposta
        }

    # =========================
    # 🔧 EXECUÇÃO
    # =========================
    result = client.call_tool(tool, input_data)

    return {
        "tool": tool,
        "input": input_data,
        "result": result
    }


# =========================
# 💬 CLI (TESTE LOCAL)
# =========================
if __name__ == "__main__":
    while True:
        q = input("Você: ")
        r = agent(q)
        print("\n🤖:", r, "\n")