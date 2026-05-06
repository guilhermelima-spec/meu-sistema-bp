import streamlit as st
import pandas as pd
from datetime import datetime

# 1. CONFIGURAÇÃO DE ESTÉTICA (Cores: Laranja, Preto e Branco)
st.set_page_config(page_title="Portal BP Estratégico", layout="wide")

st.markdown("""
    <style>
    .main { background-color: #000000; color: #ffffff; }
    .stButton>button { background-color: #FF6600; color: white; border-radius: 5px; }
    .stTextInput>div>div>input { background-color: #1e1e1e; color: white; }
    h1, h2, h3 { color: #FF6600 !important; }
    .stSelectbox label, .stTextArea label, .stDateInput label { color: #ffffff !important; }
    </style>
    """, unsafe_allow_html=True)

# 2. INICIALIZAÇÃO DO BANCO DE DADOS
if 'db_bp' not in st.session_state:
    st.session_state.db_bp = pd.DataFrame(columns=[
        'Data', 'Cliente', 'Tema', 'Tratativa', 'Status', 'Prazo', 'Descricao', 'Foto'
    ])

# 3. INTERFACE LATERAL
st.sidebar.image("https://via.placeholder.com/150x50/000000/FF6600?text=SISTEMA+BP", width=200)
menu = st.sidebar.radio("Navegação", ["Atendimento ao Cliente", "Histórico e Tratativas", "Dashboards", "Projetos Futuros"])

# --- MÓDULO 1: ATENDIMENTO ---
if menu == "Atendimento ao Cliente":
    st.title("🚀 Novo Atendimento BP")
    
    with st.form("atendimento_form", clear_on_submit=True):
        col1, col2 = st.columns(2)
        
        with col1:
            cliente = st.selectbox("Selecione o Cliente", ["Chocolatarias", "Belém", "Macapá"])
            tema = st.selectbox("Tema Abordado", [
                "Clima", "Turnover", "Rescisão", "Contratação", "HC", 
                "Gupy", "Educorp", "Quansa", "Metas", "Ouvidoria", "Processos"
            ])
            status = st.select_slider("Status da Demanda", options=["Pendente", "Em Tratativa", "Concluído"])
            
        with col2:
            prazo = st.date_input("Prazo para Resolução")
            tratativa = st.text_input("Tratativa (Ação Curta)")
            foto_visita = st.file_uploader("Upload de foto da visita", type=['png', 'jpg', 'jpeg'])

        descricao = st.text_area("Descrição detalhada do atendimento / Diagnóstico")
        
        submit = st.form_submit_button("Registrar Atendimento")
        
        if submit:
            nova_entrada = {
                'Data': datetime.now().strftime("%d/%m/%Y"),
                'Cliente': cliente, 'Tema': tema, 'Tratativa': tratativa,
                'Status': status, 'Prazo': prazo.strftime("%d/%m/%Y"),
                'Descricao': descricao, 'Foto': foto_visita.name if foto_visita else "Sem foto"
            }
            st.session_state.db_bp = pd.concat([st.session_state.db_bp, pd.DataFrame([nova_entrada])], ignore_index=True)
            st.success(f"Atendimento para {cliente} registrado com sucesso!")

# --- MÓDULO 2: HISTÓRICO ---
elif menu == "Histórico e Tratativas":
    st.title("📂 Gestão de Casos e Prazos")
    if st.session_state.db_bp.empty:
        st.info("Nenhum registro encontrado.")
    else:
        # Filtro rápido
        filtro_cliente = st.multiselect("Filtrar por Cliente", ["Chocolatarias", "Belém", "Macapá"], default=["Chocolatarias", "Belém", "Macapá"])
        df_filtrado = st.session_state.db_bp[st.session_state.db_bp['Cliente'].isin(filtro_cliente)]
        st.dataframe(df_filtrado, use_container_width=True)

# --- MÓDULO 3: DASHBOARDS ---
elif menu == "Dashboards":
    st.title("📊 Indicadores de Atendimento")
    if not st.session_state.db_bp.empty:
        col_c1, col_c2 = st.columns(2)
        
        with col_c1:
            st.subheader("Demandas por Cliente")
            st.bar_chart(st.session_state.db_bp['Cliente'].value_counts())
            
        with col_c2:
            st.subheader("Temas mais Acionados")
            st.write(st.session_state.db_bp['Tema'].value_counts())
            
        st.subheader("Status dos Prazos")
        st.line_chart(st.session_state.db_bp['Status'].value_counts())
    else:
        st.warning("Sem dados para gerar dashboards.")

# --- MÓDULO 4: PROJETOS FUTUROS ---
elif menu == "Projetos Futuros":
    st.title("🎯 Roadmap e Próximos Passos")
    st.markdown("""
    - [ ] Integração automática com API da Gupy.
    - [ ] Dashboard preditivo de Turnover para Belém.
    - [ ] Sistema de alertas por e-mail para prazos vencidos.
    - [ ] Relatórios automáticos mensais para os Diretores Regionais.
    """)
