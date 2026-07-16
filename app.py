import streamlit as st
import tensorflow as tf
import numpy as np
from PIL import Image
import json
import os

# --- Layout Setup ---
st.set_page_config(page_title="Pneumonia Detection", layout="wide")
st.title("🩺 Chest X-Ray Pneumonia Detection")
st.write("This application consumes a Deep Learning model trained via a PySpark data engineering pipeline.")

# --- Paths ---
MODEL_PATH = "models/classifier.keras"
METRICS_PATH = "artifacts/metrics.json"
CM_PATH = "artifacts/confusion_matrices.png"
IMG_SIZE = 150

# --- Caching the Model ---
# @st.cache_resource ensures the model is loaded only once and stays in memory
@st.cache_resource
def load_classifier():
    return tf.keras.models.load_model(MODEL_PATH)

try:
    model = load_classifier()
    model_loaded = True
except Exception as e:
    st.error(f"Error loading model: {e}. Ensure classifier.keras is in the models/ directory.")
    model_loaded = False

# --- Sidebar: Pipeline Artifacts ---
st.sidebar.header("Pipeline Artifacts")

if os.path.exists(METRICS_PATH):
    with open(METRICS_PATH, "r") as f:
        metrics = json.load(f)
    
    st.sidebar.subheader("Final Holdout Metrics")
    st.sidebar.text(f"Accuracy: {metrics['final_test_set_16']['accuracy']:.2%}")
    
    st.sidebar.subheader("Holdout Precision")
    st.sidebar.text(f"NORMAL: {metrics['final_test_set_16']['NORMAL']['precision']:.2f}")
    st.sidebar.text(f"PNEUMONIA: {metrics['final_test_set_16']['PNEUMONIA']['precision']:.2f}")

if os.path.exists(CM_PATH):
    st.sidebar.image(CM_PATH, caption="Validation & Test Matrices", use_container_width=True)

# --- Main Area: Inference ---
st.subheader("Upload X-Ray for Inference")
uploaded_file = st.file_uploader("Choose a JPEG image", type=["jpg", "jpeg", "png"])

if uploaded_file is not None and model_loaded:
    col1, col2 = st.columns(2)
    
    # 1. Display the uploaded image
    image = Image.open(uploaded_file).convert('RGB')
    with col1:
        st.image(image, caption="Uploaded X-Ray", width=350)
    
    # 2. Preprocess the image (Exact same steps as Kaggle Layer 2)
    img_resized = image.resize((IMG_SIZE, IMG_SIZE))
    img_array = np.array(img_resized)
    img_normalized = img_array.astype('float32') / 255.0
    
    # Keras expects batches, so we expand dimensions from (150, 150, 3) to (1, 150, 150, 3)
    img_batch = np.expand_dims(img_normalized, axis=0)
    
    # 3. Predict
    prediction_prob = model.predict(img_batch)[0][0]
    
    # 4. Display Results
    with col2:
        st.subheader("Prediction Result")
        
        if prediction_prob > 0.5:
            st.error("### 🚨 PNEUMONIA DETECTED")
            confidence = prediction_prob * 100
        else:
            st.success("### ✅ NORMAL (No Pneumonia)")
            confidence = (1 - prediction_prob) * 100
            
        st.write(f"**Confidence:** {confidence:.2f}%")
        st.progress(float(prediction_prob))
        st.caption("0 = Normal, 1 = Pneumonia")