
import streamlit as st

pg_intro= st.Page("intro.py",title="Introduccion")
#Paginas EDA

pg_eda_intro= st.Page("seccion_eda/intro_eda.py",title="Primeros pasos")
pg_eda_basico= st.Page("seccion_eda/estadisticos_basicos.py",title="Informacion Basica")

navigation_env=st.navigation(
    {
        "":[pg_intro],
        "EDA":[pg_eda_intro,pg_eda_basico]
     }
)
navigation_env.run()


