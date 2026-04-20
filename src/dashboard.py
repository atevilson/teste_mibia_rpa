import streamlit as st
import sqlite3
import pandas as pd
import os

st.set_page_config(page_title="Empresa Teste RPA - Dashboard", layout="wide")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "..", "empresa_fake.db")

st.sidebar.header("Filtros")
filtro_selecionado = st.sidebar.selectbox(
    "Filtrar por tipo de arquivo:",
    ["Todos", "XML", "NF", "Extrato"]
)

def carregar_dados():
    if not os.path.exists(DB_PATH):
        return pd.DataFrame()

    query = "select * from monitoramento order by data_hora desc"
    params = ()

    if filtro_selecionado != "Todos":
        query = """
            select * from monitoramento
            where tipo_arquivo = ?
           order by data_hora desc
        """
        params = (filtro_selecionado,)

    with sqlite3.connect(DB_PATH) as conexao:
        return pd.read_sql_query(query, conexao, params=params)

st.title("📊 Monitoramento de Processamento RPA")
st.markdown("Acompanhamento em tempo real dos uploads realizados pelo robô.")

if st.button("🔄 Atualizar Dados"):
    st.rerun()

df = carregar_dados()

if df.empty:
    st.warning("Nenhum dado encontrado. Aguardando o primeiro processamento do robô...")
else:
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Total Processado", len(df))
    with col2:
        sucessos = len(df[df["status"] == "Sucesso"])
        st.metric("Sucessos ✅", sucessos)
    with col3:
        erros = len(df[df["status"] == "Erro"])
        st.metric("Erros ❌", erros)

    st.divider()
    st.subheader("Lista de Arquivos Processados")

    df_exibicao = df[["arquivo_dest", "data_hora", "status", "tipo_arquivo"]].copy()
    df_exibicao.rename(columns={
        "arquivo_dest": "Arquivos processados",
        "data_hora": "Data/Hora",
        "status": "Status",
        "tipo_arquivo": "Tipo"
    }, inplace=True)

    st.dataframe(
        df_exibicao,
        hide_index=True,
        width="stretch"
)