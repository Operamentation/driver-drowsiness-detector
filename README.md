# Driver Drowsiness Detector
Detects driver fatigue from eye landmarks using Eye Aspect Ratio (EAR). If the eyes stay closed below a threshold for consecutive frames, an alert is triggered.

## Run the demo (no camera needed)
```bash
python3 detector.py
```
## Test
```bash
python3 -m unittest discover tests
```
## How it works
1. Facial landmarks give 6 points around each eye.
2. EAR = vertical eye distance / horizontal eye distance.
3. Low EAR for many frames in a row means drowsiness, so the system alerts.
## What I learned
Computer-vision concepts, geometry with landmark points, state machines (counting consecutive frames), and testing logic without hardware.
## Next steps
Connect a webcam with OpenCV and a face-landmark model, then tune the threshold on real video.

## Streamlit app (project-report code)
`app_streamlit.py` is the cleaned version of the code from my major project
report: upload a video, classify frames with a trained Keras model
(224x224 input), and optionally send a Twilio SMS alert.
```bash
pip install -r requirements.txt
streamlit run app_streamlit.py
```
Set `TWILIO_ACCOUNT_SID`, `TWILIO_AUTH_TOKEN`, `TWILIO_FROM_NUMBER` and
`ALERT_TO_NUMBER` as environment variables. Never commit secrets.
Test results from the report are in [RESULTS.md](RESULTS.md).
