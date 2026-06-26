import cv2
import time
import numpy as np
from collections import deque
import sys, os

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from poseModule import PoseDetector
from utils import draw_hud, show_timeout_screen

VIDEO_SOURCE = 1

SESSION_TIME = 60

VIS_THRESH = 0.12


GREEN = (0, 220, 80)
ORANGE = (0, 150, 255)
RED = (30, 30, 220)
WHITE = (240, 240, 240)


class Smoother:

    def __init__(self):

        self.buf = deque(maxlen=7)

    def update(self, v):

        if v is None:

            return None

        self.buf.append(v)

        return float(np.median(self.buf))


class JumpDetector:

    def __init__(self):

        self.state = "ready"

        self.count = 0

        self.base_buf = deque(maxlen=30)

        self.base = None

        self.prev_rel = None

        self.up_frames = 0

        self.peak = None

        self.last_time = 0

        self.jump_up_thresh = 2.8

        self.min_height = 8

        self.min_gap = 0.4

    def get_rel(self, lm):

        keys = [11, 12, 23, 24, 27, 28]

        if not all(k in lm for k in keys):

            return None

        shoulder = (lm[11][1] + lm[12][1]) / 2

        hip = (lm[23][1] + lm[24][1]) / 2

        ankle = (lm[27][1] + lm[28][1]) / 2

        return (shoulder + hip + ankle) / 3

    def reset(self):

        self.state = "ready"

        self.base_buf.clear()

        self.prev_rel = None

        self.up_frames = 0

        self.peak = None

    def update(self, lm, now):

        rel = self.get_rel(lm)

        if rel is None:

            return 0

        if self.state == "ready":

            self.base_buf.append(rel)

            self.base = np.mean(self.base_buf)

        if self.prev_rel is None:

            self.prev_rel = rel

            return 0

        vel = self.prev_rel - rel

        self.prev_rel = rel

        if abs(vel) < 1.2:

            vel = 0

        jump_signal = self.base - rel if self.base else 0

        if self.state == "ready":

            if vel > self.jump_up_thresh or jump_signal > 2.5:

                self.up_frames += 1

            else:

                self.up_frames = max(0, self.up_frames - 1)

            if self.up_frames >= 2:

                self.state = "air"

                self.peak = rel

        elif self.state == "air":

            if vel > 0:

                self.peak = min(self.peak, rel)

            else:

                height = self.base - self.peak

                if height >= self.min_height:

                    self.state = "land"

                else:

                    self.reset()

        elif self.state == "land":

            if rel >= self.base - 4:

                if now - self.last_time >= self.min_gap:

                    self.count += 1

                    self.last_time = now

                self.reset()

        return vel


def main():

    cap = cv2.VideoCapture(VIDEO_SOURCE)

    detector = PoseDetector(detectionCon=0.6, trackCon=0.6)

    jumper = JumpDetector()

    start = time.time()

    prev = time.time()

    WIN = "Skipping Counter"

    cv2.namedWindow(WIN, cv2.WINDOW_NORMAL)

    cv2.setWindowProperty(WIN, cv2.WND_PROP_FULLSCREEN, cv2.WINDOW_FULLSCREEN)

    while True:

        ok, img = cap.read()

        if not ok:

            break

        img = cv2.resize(img, (1280, 720))

        now = time.time()

        fps = 1 / max(now - prev, 0.001)

        prev = now

        remaining = max(0, SESSION_TIME - (now - start))

        if remaining <= 0:

            break

        img = detector.findPose(img, True)

        detector.findPosition(img, False)

        lm = detector.lm_map

        pose_ok = lm is not None and detector.areVisible(
            [11, 12, 23, 24, 27, 28], VIS_THRESH
        )

        if pose_ok:

            jumper.update(lm, now)

        draw_hud(img, "SKIPPING", jumper.count, jumper.state, remaining, fps, GREEN)

        cv2.imshow(WIN, img)

        key = cv2.waitKey(1) & 0xFF

        if key == ord("q"):

            break

    cap.release()

    cv2.destroyAllWindows()

    show_timeout_screen("Skipping", jumper.count)

    print(f"Total Skips: {jumper.count}")


if __name__ == "__main__":

    main()
