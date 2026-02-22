import streamlit as st
import datetime
from utils.model import predict_fire
from utils.alert import save_alert, send_email_notification


def render(navigate_to, supabase):
    st.markdown("## 🤖 Prediction")

    # -----------------------------
    # Safe Session Initialization
    # -----------------------------
    if "prediction_result" not in st.session_state:
        st.session_state.prediction_result = None

    if "alert_sent" not in st.session_state:
        st.session_state.alert_sent = False

    # -----------------------------
    # Check Image
    # -----------------------------
    if st.session_state.get("compressed_image") is None:
        st.warning("⚠ Please upload an image first.")
        return

    image = st.session_state.compressed_image
    st.image(image, use_container_width=True)

    # -----------------------------
    # RUN MODEL BUTTON
    # -----------------------------
    if st.button("RUN MODEL"):
        result = predict_fire(image)

        if result is None:
            st.error("Model returned None.")
            return

        pred, conf = result

        # Store result
        st.session_state.prediction_result = (pred, conf)
        st.session_state.alert_sent = False

        # 🚨 Trigger Alert if FIRE
        if pred == "FIRE" and not st.session_state.alert_sent:
            location = st.session_state.get("selected_state", "Forest Region")

            save_alert(
                risk="HIGH FIRE RISK",
                location=location,
                image_name="uploaded_image"
            )

            send_email_notification(
                risk="HIGH FIRE RISK",
                location=location,
                confidence=conf
            )

            st.session_state.alert_sent = True

    # -----------------------------
    # SHOW RESULT SAFELY
    # -----------------------------
    if st.session_state.prediction_result is not None:
        pred, conf = st.session_state.prediction_result

        if pred == "FIRE":
            st.error(f"🔥 FIRE DETECTED ({conf:.2f}%)")
            st.warning("🚨 Alert Stored & Email Sent to Forest Officer")
        else:
            st.success(f"✅ NO FIRE ({conf:.2f}%)")

    # -----------------------------
    # RESET BUTTON
    # -----------------------------
    if st.button("NEW CHECK"):
        st.session_state.clear()
        navigate_to("home")