import requests
import json
import re


class MCPClient:
    def __init__(
        self,
        mcp_url="http://127.0.0.1:8000",
        llm_url="http://127.0.0.1:11434/api/generate",
        model_name="tinyllama"# 🔥 modelo quantizado recomendado
    ):
        self.mcp_url = mcp_url
        self.llm_url = llm_url
        self.model_name = model_name
        print("🔥 USANDO LLM URL:", self.llm_url)
    # =========================
    # 🌍 FILTRO CLIMÁTICO
    # =========================
    def is_climate_related(self, text: str):
        keywords = [
            "clima", "climático", "mudança climática",
            "aquecimento global", "efeito estufa",
            "carbono", "co2", "metano", "emissões",
            "energia renovável", "desmatamento",
            "ipcc", "cop", "temperatura global",
            "atmosfera", "poluição", "sustentabilidade"
        ]

        return any(k in text.lower() for k in keywords)

    # =========================
    # 🧠 LLM CALL (OLLAMA CORRETO)
    # =========================
    def call_llm(self, messages):
        # 🔥 converte messages → prompt
        prompt = ""
        for m in messages:
            if m["role"] == "system":
                prompt += f"[SYSTEM]\n{m['content']}\n\n"
            elif m["role"] == "user":
                prompt += f"[USER]\n{m['content']}\n\n"

        payload = {
            "model": self.model_name,
            "prompt": prompt,
            "stream": False,
            "options": {
                "temperature": 0.2,
                "top_p": 0.9,
                "num_predict": 512
            }
        }

        try:
            r = requests.post(self.llm_url, json=payload, timeout=120)
            r.raise_for_status()
            return r.json().get("response", "")

        except Exception as e:
            return json.dumps({
                "tool": "unknown",
                "input": f"LLM_ERROR: {str(e)}"
            })

    # =========================
    # 🧼 NORMALIZAÇÃO ROBUSTA
    # =========================
    def normalize_response(self, text: str):

        if not text:
            return {"tool": "unknown", "input": "empty_response"}

        text = text.strip()

        if "fora_de_escopo" in text.lower():
            return {"tool": "unknown", "input": "fora_de_escopo_climatico"}

        try:
            json_match = re.search(r"\{.*\}", text, re.DOTALL)

            if json_match:
                data = json.loads(json_match.group())

                allowed_tools = [
                    "calcular",
                    "ler_arquivo",
                    "falar",
                    "apresentar_video"
                ]

                if data.get("tool") not in allowed_tools:
                    return {"tool": "unknown", "input": "tool_nao_permitida"}

                return data

        except Exception:
            pass

        return {"tool": "unknown", "input": text}

    # =========================
    # 🔧 TOOL EXECUTION
    # =========================
    def call_tool(self, tool_name, input_data):
        try:
            r = requests.post(
                f"{self.mcp_url}/execute",
                json={
                    "tool_name": tool_name,
                    "input": input_data
                },
                timeout=60
            )

            r.raise_for_status()
            return r.json().get("result", "Sem resposta do MCP")

        except Exception as e:
            return f"Erro MCP: {str(e)}"

    # =========================
    # 🤖 PROMPT OTIMIZADO
    # =========================
    def build_messages(self, question):

        system_prompt = """
Você é um agente especialista em mudanças climáticas globais.

Seu domínio é EXCLUSIVO para:
- Aquecimento global
- Mudanças climáticas
- Emissões de gases de efeito estufa
- Energia renovável
- IPCC, COP, políticas climáticas
- Impactos ambientais

REGRAS:
1. Responda SOMENTE dentro do domínio climático.
2. Se for fora do domínio:
{
  "tool": "unknown",
  "input": "fora_de_escopo_climatico"
}
3. Sempre responda em JSON válido.
4. Nunca invente ferramentas.
5. Nunca invente conceitos técnicos.
6. MCP significa Model Context Protocol.

Ferramentas disponíveis:
- calcular
- ler_arquivo
- falar
- apresentar_video

Formato obrigatório:
{
  "tool": "...",
  "input": "..."
}
"""

        return [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": question}
        ]

    # =========================
    # 🚀 PIPELINE PRINCIPAL
    # =========================
    def run(self, question: str):

        if not self.is_climate_related(question):
            return json.dumps({
                "tool": "unknown",
                "input": "fora_de_escopo_climatico"
            }, ensure_ascii=False)

        messages = self.build_messages(question)
        llm_response = self.call_llm(messages)

        decision = self.normalize_response(llm_response)

        tool = decision.get("tool", "unknown")
        input_data = decision.get("input", "")

        # 🔥 fallback inteligente
        if tool == "unknown":
            return json.dumps({
                "status": "fallback",
                "raw": llm_response
            }, ensure_ascii=False)

        return self.call_tool(tool, input_data)
    

    #  python -m pip install ollama