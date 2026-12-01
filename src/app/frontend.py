# src/app/frontend.py - Ticket Oracle | Estilo Power BI + Glasmorphism
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import streamlit as st
from dotenv import load_dotenv
import os
from data.triator import triagem
from app.ai_project import TRIAGEM_PROMPT
load_dotenv()
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

st.set_page_config(page_title="Ticket Oracle", page_icon="🎫", layout="centered")

# --- CSS Power BI + Glasmorphism ---
st.markdown("""
<style>
  .stApp { background: linear-gradient(135deg, #0F2027, #203A43, #2C5364); }
  .glass {
    background: rgba(255,255,255,0.10);
    backdrop-filter: blur(12px);
    border: 3px solid rgba(255,255,255,0.5);
    border-radius: 16px;
    padding: 20px;
    margin-bottom: 16px;
    color: white;
  }
  .metric-card {
    background: rgba(255,255,255,0.12);
    border-radius: 14px;
    padding: 14px;
    text-align: center;
    border: 3px solid rgba(255,255,255,0.5);
    margin-bottom: 16px;
    color: white;
  }
  .metric-card h2 { margin: 0; font-size: 28px; }
  .metric-card p { margin: 0; font-size: 12px; opacity: 0.8; }
  h1, h2, h3, p, label, span { color: white !important; }

  header[data-testid="stHeader"] { display: none !important; margin-top: 20px !important; }
  
  div[data-testid="stToolbar"] { display: none !important; }
  
  footer { display: none !important; }
  
  .block-container { padding-top: 1rem !important; }
</style>
""", unsafe_allow_html=True)

# --- Estado ---
if "historico" not in st.session_state:
  st.session_state.historico = []

# --- Header ---
st.markdown("""
<div class="glass">
  <h1>🎫 Ticket Oracle - Call Center</h1>
  <p>Modelo: gemini-3.5-flash-lite | Triador de Service Desk</p>
</div>
""", unsafe_allow_html=True)

# --- Métricas estilo Power BI ---
total = len(st.session_state.historico)
auto = sum(1 for h in st.session_state.historico if h["decisao"] == "AUTO_RESOLVER")
abrir = sum(1 for h in st.session_state.historico if h["decisao"] == "ABRIR_CHAMADO")
pedir = sum(1 for h in st.session_state.historico if h["decisao"] == "PEDIR_INFO")

c1, c2, c3, c4 = st.columns(4)
with c1: st.markdown(f'<div class="metric-card"><h2>{total}</h2><p>Total Triado</p></div>', unsafe_allow_html=True)
with c2: st.markdown(f'<div class="metric-card"><h2 style="color:#2ecc71;">{auto}</h2><p>AUTO_RESOLVER</p></div>', unsafe_allow_html=True)
with c3: st.markdown(f'<div class="metric-card"><h2 style="color:#f39c12;">{abrir}</h2><p>ABRIR_CHAMADO</p></div>', unsafe_allow_html=True)
with c4: st.markdown(f'<div class="metric-card"><h2 style="color:#3498db;">{pedir}</h2><p>PEDIR_INFO</p></div>', unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# --- Exemplos rápidos ---
st.write("**Testes rápidos:**")
ex1, ex2, ex3, ex4 = st.columns(4)
if ex1.button("🌐 Internet"): st.session_state.pergunta = "Posso reembolsar a Internet do meu Home Office?"
if ex2.button("🏠 Remoto"): st.session_state.pergunta = "Quero mais 5 dias de trabalho remoto. Como faço?"
if ex3.button("📚 Cursos"): st.session_state.pergunta = "Posso reembolsar cursos ou treinamentos?"
if ex4.button("🐾 Capivara"): st.session_state.pergunta = "Quantas capivaras tem no Rio Pinheiros?"

pergunta = st.text_input(
  "Digite sua pergunta:",
  value=st.session_state.get("pergunta", ""),
  placeholder="Ex: Posso reembolsar a internet?"
)

if st.button("🚀 Enviar para a IA", type="primary"):
  if not pergunta:
    st.warning("Digite uma pergunta primeiro.")
  else:
    with st.spinner("IA analisando..."):
      resultado = triagem(mensagem=pergunta, api_key=GOOGLE_API_KEY)

    st.session_state.historico.insert(0, {
      "pergunta": pergunta,
      "decisao": resultado["decisao"],
      "urgencia": resultado["urgencia"],
      "campos": resultado["campos_faltantes"],
    })

    cores = {
      "AUTO_RESOLVER": "#2ecc71",
      "ABRIR_CHAMADO": "#f39c12",
      "PEDIR_INFO": "#3498db",
    }
    cor = cores.get(resultado["decisao"], "#ffffff")
    icone = {
      "AUTO_RESOLVER": "✅",
      "ABRIR_CHAMADO": "🎫",
      "PEDIR_INFO": "❓",
    }.get(resultado["decisao"], "🤖")

    st.markdown(f"""
    <div class="glass">
      <h2>{icone} Decisão: <span style="color:{cor};">{resultado['decisao']}</span></h2>
      <p><b>Urgência:</b> {resultado['urgencia']}</p>
      <p><b>Campos faltantes:</b> {resultado['campos_faltantes']}</p>
    </div>
    """, unsafe_allow_html=True)

    if st.checkbox("Ver prompt renderizado"):
      st.code(f"--- SYSTEM ---\n{TRIAGEM_PROMPT}\n\n--- HUMAN ---\n{pergunta}")

# --- Histórico ---
if st.session_state.historico:
  st.markdown("### 📋 Histórico da Sessão")
  for h in st.session_state.historico:
    st.markdown(f"""
    <div class="glass" style="padding:12px;">
      <b>❓ {h['pergunta']}</b><br>
      → <b>{h['decisao']}</b> | Urgência: {h['urgencia']} | Campos: {h['campos']}
    </div>
    """, unsafe_allow_html=True)

  if st.button("🧹 Limpar histórico"):
    st.session_state.historico = []
    st.rerun()
    