# importa as bibliotecas necessárias
import os
from dotenv import load_dotenv
from src.triador import triagem

# Carrega as variáveis de ambiente do arquivo .env / Importação da API Key
load_dotenv()
GOOGLE_API_KEY = os.getenv('GOOGLE_API_KEY')

if not GOOGLE_API_KEY:
    raise ValueError("A chave de API GOOGLE_API_KEY não foi encontrada. Verifique seu arquivo .env.")

# Define e executa os testes
testes = [
    "Posso reembolsar a internet?",
    "Quero mais 5 dias de trabalho remoto. Como faço?",
    "Posso reembolsar cursos ou treinamentos da Alura?",
    "Quantas capivaras tem no Rio Pinheiros?"
]
# Executa os testes e imprime os resultados
print("Iniciando testes do triador...")
for msg_teste in testes:
    print(f"Pergunta: {msg_teste}")
    print(f" -> Resposta: {triagem(mensagem=msg_teste, api_key=GOOGLE_API_KEY)}\n")
    print("--------------------------------------------------")
