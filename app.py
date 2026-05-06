import streamlit as st
import pandas as pd
from datetime import datetime

# Configuração da Página
st.set_page_config(page_title="Sistema BP Pro", layout="wide")

# Inicialização do Banco de Dados Virtual
if 'db' not in st.session_state:
    st.session_state.db = pd.DataFrame(columns=['Data', 'Área', 'Tema', 'Status', 'Descrição', 'Arquivo'])

# Título do Site
st.title("💼 Portal de Gestão BP")
st.markdown("---")

# Menu Lateral
menu = st.sidebar.radio("Navegação", ["Novo Atendimento", "Visualizar Histórico", "Dashboard"])

if menu == "Novo Atendimento":
    st.header("📝 Registrar Atendimento")
    with st.form("form_atendimento", clear_on_submit=True):
        col1, col2 = st.columns(2)
        with col1:
            area = st.selectbox("Área/Cliente", ["TI", "Marketing", "Vendas", "RH", "Financeiro", "Operações"])
            tema = st.selectbox("Tema Tratado", ["Clima", "Performance", "Conflito", "Movimentação", "Treinamento"])
        with col2:
            status = st.selectbox("Status", ["Pendente", "Em Análise", "Concluído"])
            arquivo = st.file_uploader("Upload de Documentos")
        
        descricao = st.text_area("Notas e Diagnóstico")
        
        enviar = st.form_submit_button("Salvar Registro")
        
        if enviar:
            nova_linha = {
                'Data': datetime.now().strftime("%d/%m/%Y %H:%M"),
                'Área': area, 'Tema': tema, 'Status': status, 
                'Descrição': descricao, 'Arquivo': arquivo.name if arquivo else "Nenhum"
            }
            st.session_state.db = pd.concat([st.session_state.db, pd.DataFrame([nova_linha])], ignore_index=True)
            st.success("Registro salvo com sucesso no site!")

elif menu == "Visualizar Histórico":
    st.header("📂 Histórico de Processos")
    if st.session_state.db.empty:
        st.info("Nenhum atendimento registrado ainda.")
    else:
        st.dataframe(st.session_state.db, use_container_width=True)

elif menu == "Dashboard":
    st.header("📊 Indicadores de Atendimento")
    if not st.session_state.db.empty:
        c1, c2 = st.columns(2)
        with c1:
            st.subheader("Atendimentos por Área")
            st.bar_chart(st.session_state.db['Área'].value_counts())
        with c2:
            st.subheader("Temas Recorrentes")
            st.pie_chart(st.session_state.db['Tema'].value_counts())
    else:
        st.info("Aguardando dados para gerar gráficos.")
