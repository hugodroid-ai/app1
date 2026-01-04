import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


df=pd.read_csv("bike_dataset_hour.csv")

st.markdown ("## Datos crudos del dataset")
st.dataframe(df.head(100))

st.markdown ("## Datos sobre  el dataset")
st.dataframe(df.describe().T)

st.markdown ("## Estadisticos basicos")
st.dataframe(df[["temp","hum","windspeed","cnt"]].describe().T[["count",'std',"mean"]])
st.markdown ("## Distribucion de las variables ")

cols= st.columns(3)
with cols[0]:
    fig,ax=plt.subplots()
    sns.histplot(df["temp"], kde=True)
    plt.title("Distribucion de la Temperatura")
    st.pyplot(fig)

with cols[1]:
    fig,ax=plt.subplots()
    sns.histplot(df["hum"], kde=True)
    plt.title("Distribucion de la humedad")
    st.pyplot(fig)

with cols[2]:
    fig,ax=plt.subplots()
    sns.histplot(df["windspeed"], kde=True)
    plt.title("Distribucion de la velocidad del viento")
    st.pyplot(fig)
st.markdown ("-------")

cols_target,= st.columns(1)

with cols_target:
    fig,ax=plt.subplots()
    sns.histplot(df["cnt"], kde=True)
    plt.title("Distribucion del conteo de bicicletas alquiladas")
    st.pyplot(fig)
st.markdown ("-------")

st.markdown ("## Matriz de Correlacion")
cols_interes=["temp","hum","windspeed",'casual',"cnt"]
matriz_correlacion=df[cols_interes].corr()

col,=st.columns(1)
with col:
    fig,ax=plt.subplots()
    sns.heatmap(matriz_correlacion,annot=True)
    plt.title("Matriz de Correlacion con cnt")
    st.pyplot(fig)

