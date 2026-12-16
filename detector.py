"""Driver Drowsiness Detector - core logic.
Eye Aspect Ratio (EAR) measures how open an eye is from 6 landmark points.
When EAR stays below a threshold for several frames, the driver is alerted.
The camera/OpenCV part is optional; the logic below is fully testable.
"""
import math
def _dist(a,b): return math.hypot(a[0]-b[0],a[1]-b[1])
def eye_aspect_ratio(eye):
    """eye: 6 (x,y) points. Lower EAR = eye more closed."""
    if len(eye)!=6: raise ValueError("need exactly 6 eye landmark points")
    vertical=_dist(eye[1],eye[5])+_dist(eye[2],eye[4])
    horizontal=2*_dist(eye[0],eye[3])
    return vertical/horizontal if horizontal else 0.0

class DrowsinessMonitor:
    def __init__(self,ear_threshold=0.25,frames_to_alert=20):
        self.threshold=ear_threshold; self.frames_to_alert=frames_to_alert; self.closed_frames=0
    def update(self,ear):
        """Feed one frame's EAR. Returns True when an alert should sound."""
        if ear<self.threshold: self.closed_frames+=1
        else: self.closed_frames=0
        return self.closed_frames>=self.frames_to_alert

def demo():
    monitor=DrowsinessMonitor(frames_to_alert=5)
    print("Simulating eyes closing...")
    for frame,ear in enumerate([0.32,0.30,0.20,0.18,0.17,0.16,0.15,0.15],1):
        alert=monitor.update(ear)
        print(f"frame {frame}: EAR={ear:.2f} {'ALERT: wake up!' if alert else ''}")
if __name__=="__main__": demo()
