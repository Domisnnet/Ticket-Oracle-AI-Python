import os
import sys
from pathlib import Path

from dotenv import load_dotenv

# Garante que o `src/` entre no path, independente de onde rodar
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from data.triator import triagem

load_dotenv()

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

if not GOOGLE_API_KEY:
  raise ValueError("A chave de API GOOGLE_API_KEY não foi encontrada. Verifique seu arquivo .env.")

testes = [
  "Posso reembolsar a internet?",
  "Quero mais 5 dias de trabalho remoto. Como faço?",
  "Posso reembolsar cursos ou treinamentos da Alura?",
  "Quantas capivaras tem no Rio Pinheiros?"
]

print("Iniciando testes do triador...")
for msg_teste in testes:
  print(f"Pergunta: {msg_teste}")
  print(f" -> Resposta: {triagem(mensagem=msg_teste, api_key=GOOGLE_API_KEY)}\n")
  print("--------------------------------------------------")
  