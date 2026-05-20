import streamlit as st
import requests

# ---------------- CONFIG ---------------- #
API_URL = "http://localhost:8000/generate"

st.set_page_config(page_title="Jewelry Generator", page_icon="💍", layout="centered")

# ---------------- HEADER ---------------- #
st.title("💍 AI Jewelry Generator")
st.markdown("Generate jewelry designs using your FastAPI backend")

# ---------------- INPUTS ---------------- #
st.subheader("🧾 Design Inputs")

caption = st.text_input("Caption", placeholder="e.g., gold ring with diamond")

variations = st.slider("Variations", min_value=1, max_value=10, value=5)

strength = st.slider("Strength", min_value=0.1, max_value=1.0, value=0.65, step=0.05)

uploaded_file = st.file_uploader("Upload Reference Image", type=["png", "jpg", "jpeg"])

# ---------------- GENERATE ---------------- #
if st.button("✨ Generate"):

    if not caption:
        st.warning("Caption is required")
        st.stop()

    if not uploaded_file:
        st.warning("Please upload an image")
        st.stop()

    with st.spinner("Generating design... ⏳"):

        try:
            # -------- Prepare Request -------- #
            files = {
                "file": (
                    uploaded_file.name,
                    uploaded_file.getvalue(),
                    uploaded_file.type,
                )
            }

            data = {"caption": caption, "variations": variations, "strength": strength}

            # -------- API Call -------- #
            response = requests.post(
                API_URL,
                data=data,  # IMPORTANT: form-data
                files=files,  # IMPORTANT: file upload
            )

            # -------- Handle Response -------- #
            if response.status_code != 200:
                st.error(f"API Error: {response.text}")
                st.stop()

            result = response.json()

            # ---------------- OUTPUT ---------------- #
            col1, col2 = st.columns([1, 3])

            with col1:
                st.subheader("📥 Input")
                st.image(result["input_image"], width=200)

            with col2:
                st.subheader("🖼 Generated Designs")

                cols = st.columns(3)
                for i, img in enumerate(result["generated_images"]):
                    with cols[i % 3]:
                        st.image(img, width='stretch')

        except Exception as e:
            st.error(f"Error: {str(e)}")
