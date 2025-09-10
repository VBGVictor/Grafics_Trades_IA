import streamlit as st
import numpy as np
from PIL import Image
import os
from sklearn.metrics.pairwise import cosine_similarity
import tensorflow as tf
import json
from tensorflow.keras.applications.vgg16 import VGG16, preprocess_input
from tensorflow.keras.models import Model

# --- Seção 1: As Receitas (Funções) ---

@st.cache_resource
def load_data():
    """
    Carrega os dados necessários para a aplicação (vetores, nomes e o modelo).
    O decorator @st.cache_resource garante que esta função rode apenas uma vez,
    tornando a aplicação muito mais rápida após a primeira carga.
    """
    # Carrega os vetores numéricos ("DNA" das imagens) do arquivo .npy
    embedding_vectors = np.load('embeddings.npy')
    
    # Carrega a lista de nomes de arquivos do arquivo .json
    with open('filenames.json', 'r') as f:
        file_names = json.load(f)
    
    # Carrega o modelo VGG16 que será usado para analisar novas imagens
    base_model = VGG16(weights='imagenet', include_top=False, input_shape=(224, 224, 3))
    feature_extractor = Model(inputs=base_model.input, outputs=base_model.get_layer('block5_pool').output)
    
    # Retorna os 3 itens que o resto do programa precisa
    return file_names, embedding_vectors, feature_extractor

def preprocess_image(img):
    """Prepara uma imagem enviada pelo usuário para ser analisada pelo modelo VGG16."""
    img = img.resize((224, 224)) # Garante que a imagem tenha o tamanho 224x224
    img_array = np.array(img)   # Converte a imagem para números
    img_array = np.expand_dims(img_array, axis=0) # Adiciona uma dimensão extra
    processed_img = preprocess_input(img_array) # Aplica a normalização de cores da VGG16
    return processed_img

def find_similar_images(uploaded_vector, all_vectors, all_names, top_n=6):
    """Compara o "DNA" da imagem do usuário com todos os outros e retorna os mais parecidos."""
    # Calcula a similaridade matemática (cosseno) entre a nova imagem e todas as outras
    similarities = cosine_similarity(uploaded_vector.reshape(1, -1), all_vectors)
    
    # Pega os índices das N imagens com a maior pontuação de similaridade
    similar_indices = similarities[0].argsort()[-top_n:][::-1]
    
    # Usa os índices para encontrar os nomes dos arquivos correspondentes
    return [all_names[i] for i in similar_indices]

# --- Seção 2: O Motor Principal (Execução do Script) ---

# Tenta carregar os dados. Se os arquivos não existirem, mostra uma mensagem de erro amigável.
try:
    file_names, embedding_vectors, feature_extractor = load_data()
except FileNotFoundError:
    st.error("Erro: Arquivos 'embeddings.npy' e/ou 'filenames.json' não encontrados.")
    st.info("Por favor, certifique-se de que os arquivos gerados na Fase 2 estão na mesma pasta que este script 'app.py'.")
    st.stop() # Para a execução do script se os arquivos não forem encontrados

# --- Seção 3: A Interface (O que o usuário vê) ---

st.title("🤖 Hermes MVP: Análise de Padrões Gráficos")
st.write("Faça o upload da imagem de um gráfico e a IA encontrará os padrões históricos mais similares.")

# Cria o componente para o usuário fazer upload de uma imagem
uploaded_file = st.file_uploader("Escolha uma imagem de um gráfico (.png, .jpg)", type=["png", "jpg", "jpeg"])

# Este bloco de código só roda se o usuário realmente enviou um arquivo
if uploaded_file is not None:
    # Abre e exibe a imagem que o usuário enviou
    img = Image.open(uploaded_file).convert('RGB')
    st.image(img, caption="Gráfico enviado para análise", use_column_width=True)
    st.write("")

    # Cria um botão. O código dentro deste 'if' só roda quando o botão é clicado.
    if st.button("Encontrar Padrões Similares"):
        with st.spinner("Analisando... A IA está comparando milhares de gráficos..."):
            
            # 1. Prepara a imagem do usuário para a IA
            processed_img = preprocess_image(img)
            
            # 2. Usa a IA para extrair o "DNA" da imagem do usuário
            uploaded_vector = feature_extractor.predict(processed_img).flatten()
            
            # 3. Encontra os arquivos dos gráficos mais similares
            similar_files = find_similar_images(uploaded_vector, embedding_vectors, file_names)
            
            st.success("Análise concluída! Estes são os padrões mais parecidos que encontrei:")
            
            # 4. Exibe os resultados em 3 colunas para ficar organizado
            cols = st.columns(3)
            for i, file in enumerate(similar_files):
                with cols[i % 3]:
                    image_path = os.path.join('imagens_graficos', file)
                    st.image(image_path, caption=file.replace('.png', ''), use_column_width=True)
