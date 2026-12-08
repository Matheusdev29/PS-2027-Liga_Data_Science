from datetime import datetime
import hmac
from pathlib import Path

import pandas as pd
import streamlit as st

from core.dados import ler_inscricoes

AREAS = ["RH", "Projetos", "Marketing", "Training"]

MAPA_COLUNAS_AREA = {
    "RH": "Pontos_RH",
    "Projetos": "Pontos_Projetos",
    "Marketing": "Pontos_Marketing",
    "Training": "Pontos_Training",
}

LOGO_DS_SVG = """
<div style="display:flex; justify-content:center; margin-bottom:0.75rem;">
  <div style="
    width:46px; height:46px; border-radius:8px; background-color:#FED531;
    display:flex; align-items:center; justify-content:center;
    font-weight:800; font-size:18px; color:#1A1A1A; border:2px solid #1A1A1A;
  ">DS</div>
</div>
"""

st.markdown(
    """
    <style>
    h1 { color: #1A1A1A !important; font-weight: 800 !important; }
    h2, h3 { color: #0C6980 !important; }
    [data-testid="stMetric"] {
        background-color: #F8F9FB;
        border: 1px solid #E6E9EF;
        border-radius: 10px;
        padding: 0.75rem 1rem;
    }
    [data-testid="stMetricLabel"] { color: #6B7280 !important; }
    [data-testid="stMetricValue"] {
        color: #0C6980 !important;
        font-weight: 800 !important;
        font-size: 1.75rem !important;
    }
    button[kind="primaryFormSubmit"], button[kind="primary"] {
        background-color: #FED531 !important;
        color: #1A1A1A !important;
        border: none !important;
        font-weight: 700 !important;
    }
    button[kind="primaryFormSubmit"]:hover, button[kind="primary"]:hover {
        background-color: #FFE684 !important;
        color: #1A1A1A !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


def verificar_login() -> bool:
    """Mostra a tela de login se o usuario ainda nao estiver logado."""
    if "logado" not in st.session_state:
        st.session_state["logado"] = False

    if st.session_state["logado"]:
        return True

    st.markdown(
        '<h1 style="text-align: center;">Painel do RH</h1>',
        unsafe_allow_html=True,
    )

    try:
        senha_correta = str(st.secrets["senha_rh"])
    except Exception:
        st.error("Chave `senha_rh` nao encontrada em `.streamlit/secrets.toml`.")
        st.stop()

    _, coluna_centro, _ = st.columns([1.3, 1.4, 1.3])
    with coluna_centro:
        with st.container(border=True):
            st.markdown(LOGO_DS_SVG, unsafe_allow_html=True)
            with st.form("form_login_rh", border=False):
                senha_digitada = st.text_input(
                    "Senha do RH",
                    type="password",
                    placeholder="Digite a senha",
                )
                entrou = st.form_submit_button("Entrar", type="primary", width="stretch")

            st.caption("Acesso restrito à diretoria de RH. A senha fica em st.secrets, nunca no código.")

            if entrou:
                if hmac.compare_digest(senha_digitada, senha_correta):
                    st.session_state["logado"] = True
                    st.rerun()
                else:
                    st.error("Senha incorreta. Tente novamente.")

    return False


@st.cache_data(ttl=60, show_spinner=False)
def carregar_inscricoes() -> pd.DataFrame:
    """Busca as inscricoes do Google Sheets e guarda em cache por 60 segundos."""
    return ler_inscricoes()


def obter_score_area_sugerida(linha: pd.Series) -> float:
    """Devolve a pontuacao da area sugerida daquela linha."""
    area = str(linha.get("Area_Sugerida", "")).strip()
    coluna = MAPA_COLUNAS_AREA.get(area)
    if coluna and coluna in linha:
        return float(linha[coluna])
    return 0.0


def preparar_dados(df_bruto: pd.DataFrame) -> pd.DataFrame:
    """Padroniza colunas numericas, numero da inscricao e score da area sugerida."""
    tabela = df_bruto.copy()
    tabela["numero"] = [f"#{i:03d}" for i in range(1, len(tabela) + 1)]

    for coluna in MAPA_COLUNAS_AREA.values():
        if coluna not in tabela.columns:
            tabela[coluna] = 0
        tabela[coluna] = pd.to_numeric(tabela[coluna], errors="coerce").fillna(0)

    for coluna_texto in ["nome", "curso", "Fit_Valores", "Area_Sugerida", "data_inscricao"]:
        if coluna_texto not in tabela.columns:
            tabela[coluna_texto] = ""
        tabela[coluna_texto] = tabela[coluna_texto].fillna("").astype(str).str.strip()

    tabela["score_area_sugerida"] = tabela.apply(obter_score_area_sugerida, axis=1)
    return tabela


def formatar_ultima_inscricao(tabela: pd.DataFrame) -> str:
    """Formata a data/hora da inscricao mais recente."""
    if tabela.empty or "data_inscricao" not in tabela.columns:
        return "-"

    serie = tabela["data_inscricao"]
    datas = pd.to_datetime(serie, format="%Y-%m-%d %H:%M:%S", errors="coerce").dropna()
    if datas.empty:
        datas = pd.to_datetime(serie, format="%d/%m/%Y %H:%M:%S", errors="coerce").dropna()
    if datas.empty:
        datas = pd.to_datetime(serie, dayfirst=True, errors="coerce").dropna()
    if datas.empty:
        return "-"

    mais_recente = datas.max()
    if mais_recente.date() == datetime.now().date():
        return mais_recente.strftime("hoje %H:%M")
    return mais_recente.strftime("%d/%m %H:%M")


def filtrar_e_ordenar(
    tabela: pd.DataFrame,
    area_escolhida: str,
    fit_escolhido: str,
    curso_escolhido: str,
    ordem_escolhida: str,
) -> pd.DataFrame:
    """Aplica os 4 filtros e ordena a tabela conforme escolha do RH."""
    filtrada = tabela.copy()

    if area_escolhida != "Todas":
        filtrada = filtrada[filtrada["Area_Sugerida"] == area_escolhida]

    if fit_escolhido != "Todos":
        filtrada = filtrada[filtrada["Fit_Valores"] == fit_escolhido]

    if curso_escolhido != "Todos":
        filtrada = filtrada[filtrada["curso"] == curso_escolhido]

    mapa_ordenacao = {
        "Score da área sugerida": "score_area_sugerida",
        "RH": "Pontos_RH",
        "Projetos": "Pontos_Projetos",
        "Marketing": "Pontos_Marketing",
        "Training": "Pontos_Training",
        "Mais recentes": "numero",
    }
    coluna_ordem = mapa_ordenacao.get(ordem_escolhida, "score_area_sugerida")
    return filtrada.sort_values(by=[coluna_ordem, "numero"], ascending=[False, False])


def destacar_area_sugerida(valor: object) -> str:
    """Aplica destaque amarelo claro (#FFE684) na coluna de area sugerida."""
    if str(valor).strip() in AREAS:
        return "background-color: #FFE684; color: #1A1A1A; font-weight: 600;"
    return ""


def destacar_fit(valor: object) -> str:
    """Destaca Sim em verde e Nao em vermelho."""
    texto = str(valor).strip()
    if texto == "Sim":
        return "color: #1B7F4B; font-weight: 600;"
    if texto == "Não":
        return "color: #C62828; font-weight: 600;"
    return ""


with st.sidebar:
    st.caption("Área de RH - v1.0")
    if st.session_state.get("logado"):
        if st.button("Sair do painel", width="stretch"):
            st.session_state["logado"] = False
            st.rerun()

if not verificar_login():
    st.stop()

st.title("Painel do RH · Inscritos")

# Carregamento dos dados via Google Sheets (ler_inscricoes)
try:
    df_bruto = carregar_inscricoes()
except Exception as erro:
    st.error(f"Não foi possível ler os dados do Google Sheets: {erro}")
    usar_exemplo = st.checkbox("Visualizar com o CSV de exemplo local (apenas para testar o layout)")
    if not usar_exemplo:
        st.stop()
    caminho_csv = Path(__file__).resolve().parent.parent / "candidatos_teste.csv"
    df_bruto = pd.read_csv(caminho_csv)

if df_bruto is None or df_bruto.empty:
    st.warning("Nenhuma inscrição encontrada no momento.")
    st.stop()

tabela = preparar_dados(df_bruto)

# 3 Metricas no topo + botao Atualizar a direita (layout da Tela 6)
total_inscritos = len(tabela)
total_com_fit = int((tabela["Fit_Valores"] == "Sim").sum())
ultima_inscricao = formatar_ultima_inscricao(tabela)

col_m1, col_m2, col_m3, col_espaco, col_atualizar = st.columns([1.0, 1.35, 1.55, 1.3, 0.8])
col_m1.metric("Inscritos", total_inscritos)
col_m2.metric("Com fit de valores", total_com_fit)
col_m3.metric("Última inscrição", ultima_inscricao)
with col_atualizar:
    st.write("")
    if st.button("Atualizar", width="stretch"):
        carregar_inscricoes.clear()
        ler_inscricoes.clear()
        st.rerun()

# 4 Filtros em linha
cursos_disponiveis = sorted({c for c in tabela["curso"] if c})

col_f1, col_f2, col_f3, col_f4 = st.columns(4)
with col_f1:
    area_escolhida = st.selectbox("Área sugerida", ["Todas"] + AREAS)
with col_f2:
    fit_escolhido = st.selectbox("Fit de valores", ["Todos", "Sim", "Não"])
with col_f3:
    curso_escolhido = st.selectbox("Curso", ["Todos"] + cursos_disponiveis)
with col_f4:
    opcoes_ordem = [
        "Score da área sugerida",
        "RH",
        "Projetos",
        "Marketing",
        "Training",
        "Mais recentes",
    ]
    ordem_escolhida = st.selectbox("Ordenar por", opcoes_ordem)

tabela_filtrada = filtrar_e_ordenar(
    tabela, area_escolhida, fit_escolhido, curso_escolhido, ordem_escolhida
)

colunas_exibidas = [
    "numero",
    "nome",
    "curso",
    "Fit_Valores",
    "Pontos_RH",
    "Pontos_Projetos",
    "Pontos_Marketing",
    "Pontos_Training",
    "Area_Sugerida",
]

if tabela_filtrada.empty:
    st.info("Nenhum candidato encontrado para os filtros selecionados.")
else:
    tabela_estilizada = (
        tabela_filtrada[colunas_exibidas]
        .style.map(destacar_area_sugerida, subset=["Area_Sugerida"])
        .map(destacar_fit, subset=["Fit_Valores"])
    )

    st.dataframe(
        tabela_estilizada,
        hide_index=True,
        width="stretch",
        column_config={
            "numero": "Nº",
            "nome": "Nome",
            "curso": "Curso",
            "Fit_Valores": "Fit",
            "Pontos_RH": st.column_config.ProgressColumn("RH", min_value=0, max_value=15, format="%.0f/15"),
            "Pontos_Projetos": st.column_config.ProgressColumn("Proj.", min_value=0, max_value=15, format="%.0f/15"),
            "Pontos_Marketing": st.column_config.ProgressColumn("Mkt", min_value=0, max_value=15, format="%.0f/15"),
            "Pontos_Training": st.column_config.ProgressColumn("Train.", min_value=0, max_value=15, format="%.0f/15"),
            "Area_Sugerida": "Área sugerida",
        },
    )

colunas_exportacao = [c for c in tabela_filtrada.columns if c not in ("numero", "score_area_sugerida")]
csv_bytes = tabela_filtrada[colunas_exportacao].to_csv(index=False).encode("utf-8-sig")
st.download_button(
    label="Baixar CSV",
    data=csv_bytes,
    file_name="inscritos_rh.csv",
    mime="text/csv",
    disabled=tabela_filtrada.empty,
)
