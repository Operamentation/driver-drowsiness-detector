import os,sys,unittest
sys.path.insert(0,os.path.join(os.path.dirname(__file__),".."))
from detector import eye_aspect_ratio,DrowsinessMonitor
class TestDetector(unittest.TestCase):
    def test_open_eye_higher_ear(self):
        open_eye=[(0,0),(1,2),(3,2),(4,0),(3,-2),(1,-2)]
        closed=[(0,0),(1,0.2),(3,0.2),(4,0),(3,-0.2),(1,-0.2)]
        self.assertGreater(eye_aspect_ratio(open_eye),eye_aspect_ratio(closed))
    def test_alert_after_closed_frames(self):
        m=DrowsinessMonitor(frames_to_alert=3)
        self.assertFalse(m.update(0.1)); self.assertFalse(m.update(0.1)); self.assertTrue(m.update(0.1))
    def test_open_eyes_reset_counter(self):
        m=DrowsinessMonitor(frames_to_alert=3)
        m.update(0.1); m.update(0.1); m.update(0.35)
        self.assertFalse(m.update(0.1))
if __name__=="__main__": unittest.main()
