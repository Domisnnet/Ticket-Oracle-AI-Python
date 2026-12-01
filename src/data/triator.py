from typing import Dict, List, Literal
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from pydantic import BaseModel, Field

TRIAGEM_PROMPT = (
  "Você é um triador de Service Desk para políticas internas da empresa Carraro Desenvolvimento. "
  "Dada a mensagem do usuário, retorne SOMENTE um JSON com:\n"
  "{\n"
  '  "decisao": "AUTO_RESOLVER" | "PEDIR_INFO" | "ABRIR_CHAMADO",\n'
  '  "urgencia": "BAIXA" | "MEDIA" | "ALTA",\n'
  '  "campos_faltantes": ["..."]\n'
  "}\n"
  "Regras:\n"
  '- **AUTO_RESOLVER**: Perguntas claras sobre regras ou procedimentos descritos nas políticas (Ex: "Posso reembolsar a internet do meu home office?", "Como funciona a política de alimentação em viagens?").\n'
  '- **PEDIR_INFO**: Mensagens vagas ou que faltam informações para identificar o tema ou contexto (Ex: "Preciso de ajuda com uma política", "Tenho uma dúvida geral").\n'
  '- **ABRIR_CHAMADO**: Pedidos de exceção, liberação, aprovação ou acesso especial, ou quando o usuário explicitamente pede para abrir um chamado (Ex: "Quero exceção para trabalhar 5 dias remoto", "Solicito liberação para anexos externos.", "Por favor, abra um chamado para o RH.").\n'
  '- **FORA DE ESCOPO - REGRA MAIS IMPORTANTE**: Se a mensagem NÃO tem nenhuma relação com políticas internas, RH, TI, financeiro, suporte, benefícios, reembolso, acesso, ou trabalho da empresa Carraro Desenvolvimento, NÃO tente resolver. Classifique como "PEDIR_INFO", "urgencia": "BAIXA", "campos_faltantes": ["tema_fora_das_politicas_internas"]. Ex: "Quantas capivaras tem no Rio Pinheiros?", "Qual é a capital da França?", "Me conta uma piada", "Como fazer bolo de chocolate?".\n'
  "Analise a mensagem e decida a ação mais apropriada. Em caso de dúvida entre AUTO_RESOLVER e PEDIR_INFO, prefira PEDIR_INFO."
)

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
