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
