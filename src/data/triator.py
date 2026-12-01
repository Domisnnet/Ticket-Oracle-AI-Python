from typing import Dict, List, Literal
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from pydantic import BaseModel, Field
from app.ai_project import TRIAGEM_PROMPT

class TriagemOut(BaseModel):
  decisao: Literal["AUTO_RESOLVER", "PEDIR_INFO", "ABRIR_CHAMADO"]
  urgencia: Literal["BAIXA", "MEDIA", "ALTA"]
  campos_faltantes: List[str] = Field(default_factory=list)

def triagem(mensagem: str, api_key: str) -> Dict:
  llm_triagem = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite", api_key=api_key)
  triagem_chain = llm_triagem.with_structured_output(TriagemOut)
  saida: TriagemOut = triagem_chain.invoke([
    SystemMessage(content=TRIAGEM_PROMPT),
    HumanMessage(content=mensagem)
  ])
  return saida.model_dump()
