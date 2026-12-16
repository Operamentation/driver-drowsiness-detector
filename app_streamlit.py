"""Drowsiness Detection App (Streamlit) - cleaned version of the project-report code.

Upload a video; each frame is resized to 224x224, normalised, and passed to a
trained Keras model (model.h5) that classifies frames as awake/drowsy.
If drowsiness is detected, an SMS alert can be sent with Twilio.

Secrets are read from environment variables - never hard-code them:
  TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN, TWILIO_FROM_NUMBER, ALERT_TO_NUMBER

Run: streamlit run app_streamlit.py
"""
import os
import tempfile

import cv2
import numpy as np
import streamlit as st

MODEL_PATH = os.getenv("MODEL_PATH", "model.h5")


@st.cache_resource
def load_classifier():
    from tensorflow.keras.models import load_model
    return load_model(MODEL_PATH)


def send_sms_alert(location_text=""):
    from twilio.rest import Client
    sid = os.environ["TWILIO_ACCOUNT_SID"]
    token = os.environ["TWILIO_AUTH_TOKEN"]
    client = Client(sid, token)
    return client.messages.create(
        body=f"Drowsiness detected. {location_text}".strip(),
        from_=os.environ["TWILIO_FROM_NUMBER"],
        to=os.environ["ALERT_TO_NUMBER"],
    )


def main():
    st.title("Drowsiness Detection App")
    st.write("Upload a video file to detect drowsiness and send alerts.")
    video_file = st.file_uploader("Upload a video", type=["mp4", "avi"])
    if video_file is None:
        return

    if not os.path.exists(MODEL_PATH):
        st.error(f"Trained model not found at {MODEL_PATH}. Add model.h5 or set MODEL_PATH.")
        return
    model = load_classifier()

    # cv2.VideoCapture needs a file path, so save the upload to a temp file
    with tempfile.NamedTemporaryFile(delete=False, suffix=".mp4") as tmp:
        tmp.write(video_file.read())
        video_path = tmp.name

    cap = cv2.VideoCapture(video_path)
    drowsy_detected = False
    frame_placeholder = st.empty()
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        resized = cv2.resize(frame, (224, 224))
        normalised = resized / 255.0
        predictions = model.predict(np.expand_dims(normalised, axis=0), verbose=0)
        # predictions shape (1, 2): [awake, drowsy]
        label = "DROWSY" if predictions[0][1] > predictions[0][0] else "AWAKE"
        if label == "DROWSY":
            drowsy_detected = True
        cv2.putText(frame, label, (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1,
                    (0, 255, 255), 3, cv2.LINE_4)
        frame_placeholder.image(frame, channels="BGR")
    cap.release()
    cv2.destroyAllWindows()
    os.unlink(video_path)

    if drowsy_detected:
        st.warning("Drowsiness detected in this video.")
        if os.getenv("TWILIO_ACCOUNT_SID"):
            try:
                send_sms_alert()
                st.success("Alert sent successfully!")
            except Exception as e:
                st.error(f"Failed to send alert: {e}")


if __name__ == "__main__":
    main()
