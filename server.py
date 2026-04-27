from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

from tools import calcular, ler_arquivo, falar, apresentar_video

app = FastAPI()

# =========================
# 🌐 CORS
# =========================
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# =========================
# 📦 REQUEST MCP
# =========================
class ToolRequest(BaseModel):
    tool_name: str
    input: str = ""


# =========================
# 🧠 REGISTRY DE TOOLS (IMPORTANTE)
# =========================
TOOLS = {
    "calcular": calcular,
    "ler_arquivo": ler_arquivo,
    "falar": falar,
    "apresentar_video": apresentar_video
}


# =========================
# ⚙️ EXECUTOR MCP
# =========================
@app.post("/execute")
def execute_tool(req: ToolRequest):
    try:
        tool = TOOLS.get(req.tool_name)

        if not tool:
            return {
                "result": f"Tool '{req.tool_name}' não encontrada"
            }

        result = tool(req.input)

        return {
            "tool": req.tool_name,
            "input": req.input,
            "result": result
        }

    except Exception as e:
        return {
            "result": f"Erro interno: {str(e)}"
        }
    
    
#   python -m uvicorn server:app --reload