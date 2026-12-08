import streamlit as st

st.set_page_config(
    page_title="Processo Seletivo 2027 · Liga de Data Science",
    layout="wide",
)

pagina_inicio = st.Page(
    page="paginas/inicio.py",
    title="Início",
    default=True,
)

pagina_formulario = st.Page(
    page="paginas/formulario.py",
    title="Inscrição",
)

pagina_painel = st.Page(
    page="paginas/painel.py",
    title="Painel do RH",
)

pg = st.navigation(
    {
        "PROCESSO SELETIVO 2027": [pagina_inicio, pagina_formulario, pagina_painel],
    }
)

pg.run()
