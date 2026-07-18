import streamlit as st
import tensorflow as tf
import numpy as np
from PIL import Image
import json
import os

# --- Configuration générale de l'interface ---
# Cette partie initialise la page Streamlit et le titre de l'application.
st.set_page_config(page_title="Pneumonia Detection", layout="wide")
st.title("🩺 Chest X-Ray Pneumonia Detection")
st.write(
    "Cette application utilise un modèle de deep learning entraîné à partir d'un pipeline de traitement de données PySpark."
)

# --- Chemins vers les fichiers du modèle et des métriques ---
# Le modèle entraîné doit être enregistré dans le dossier models/.
# Les métriques et les graphiques de performance sont lus dans artifacts/.
MODEL_PATH = "models/classifier.keras"
METRICS_PATH = "artifacts/metrics.json"
CM_PATH = "artifacts/confusion_matrices.png"
IMG_SIZE = 150

# --- Chargement du modèle une seule fois ---
# @st.cache_resource permet de garder le modèle en mémoire et d'éviter de le recharger à chaque interaction.
@st.cache_resource
def load_classifier():
    return tf.keras.models.load_model(MODEL_PATH)

# Tentative de chargement du modèle au démarrage de l'application.
try:
    model = load_classifier()
    model_loaded = True
except Exception as e:
    st.error(
        f"Erreur lors du chargement du modèle : {e}. Vérifiez que classifier.keras est bien présent dans le dossier models/."
    )
    model_loaded = False

# --- Affichage des artefacts du pipeline dans la barre latérale ---
# Cette zone permet de montrer les résultats obtenus pendant l'entraînement du modèle.
st.sidebar.header("Pipeline Artifacts")

if os.path.exists(METRICS_PATH):
    with open(METRICS_PATH, "r") as f:
        metrics = json.load(f)

    st.sidebar.subheader("Métriques finales")
    st.sidebar.text(f"Accuracy: {metrics['final_test_set_16']['accuracy']:.2%}")

    st.sidebar.subheader("Précision")
    st.sidebar.text(f"NORMAL: {metrics['final_test_set_16']['NORMAL']['precision']:.2f}")
    st.sidebar.text(f"PNEUMONIA: {metrics['final_test_set_16']['PNEUMONIA']['precision']:.2f}")

if os.path.exists(CM_PATH):
    st.sidebar.image(CM_PATH, caption="Matrices de confusion", use_container_width=True)

# --- Zone principale : classification d'une image ---
# L'utilisateur peut télécharger une image radiographique et l'application la classifie.
st.subheader("Téléverser une radiographie pour la prédiction")
uploaded_file = st.file_uploader("Choisir une image JPEG", type=["jpg", "jpeg", "png"])

if uploaded_file is not None and model_loaded:
    col1, col2 = st.columns(2)

    # 1. Lecture de l'image téléchargée
    # On convertit l'image en RGB pour avoir un format cohérent avec le modèle.
    image = Image.open(uploaded_file).convert("RGB")
    with col1:
        st.image(image, caption="Radiographie téléchargée", width=350)

    # 2. Prétraitement de l'image
    # Le modèle a été entraîné sur des images redimensionnées à 150x150 pixels
    # et normalisées entre 0 et 1.
    img_resized = image.resize((IMG_SIZE, IMG_SIZE))
    img_array = np.array(img_resized)
    img_normalized = img_array.astype("float32") / 255.0

    # Keras attend un batch d'images : on ajoute une dimension supplémentaire.
    img_batch = np.expand_dims(img_normalized, axis=0)

    # 3. Prédiction du modèle
    prediction_prob = model.predict(img_batch)[0][0]

    # 4. Affichage du résultat
    with col2:
        st.subheader("Résultat de la prédiction")

        if prediction_prob > 0.5:
            st.error("### 🚨 PNEUMONIE DETECTÉE")
            confidence = prediction_prob * 100
        else:
            st.success("### ✅ NORMAL (pas de pneumonie)")
            confidence = (1 - prediction_prob) * 100

        st.write(f"**Confiance :** {confidence:.2f}%")
        st.progress(float(prediction_prob))
        st.caption("0 = Normal, 1 = Pneumonie")