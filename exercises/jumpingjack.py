import cv2
import time
import sys, os

sys.path.insert(
    0,
    os.path.dirname(os.path.dirname(__file__))
)

from poseModule import PoseDetector
from utils import (
    draw_hud,
    show_timeout_screen
)


VIDEO_SOURCE = 1
SESSION_TIME = 60

# Set to True while tuning -- shows live numbers on screen.
DEBUG = True

# Arm angle = angle AT THE SHOULDER between hip and wrist (not elbow bend).
# This tracks how high the arm is raised relative to the torso, so it
# triggers as soon as the arm passes roughly horizontal instead of needing
# to be fully overhead.
ARM_OPEN_THRESH = 80
ARM_CLOSE_THRESH = 50

# Leg "open" ratio = horizontal ankle gap / shoulder width.
LEG_OPEN_RATIO = 0.75
LEG_CLOSE_RATIO = 0.55

VIS_THRESH = 0.55
COOLDOWN_SEC = 0.4

REQUIRED_LANDMARKS = [11, 12, 15, 16, 23, 24, 27, 28]

GREEN = (0, 220, 80)
RED = (0, 60, 255)
YELLOW = (0, 255, 255)


class JumpingJackCounter:

    def __init__(self):
        self.count = 0
        self.stage = None  # "open" | "closed" | None
        self.last_count_t = 0.0

    def update(self, arm_angle, leg_ratio, now):
        if arm_angle is None or leg_ratio is None:
            return

        arms_open = arm_angle > ARM_OPEN_THRESH
        arms_close = arm_angle < ARM_CLOSE_THRESH
        legs_open = leg_ratio > LEG_OPEN_RATIO
        legs_close = leg_ratio < LEG_CLOSE_RATIO

        open_score = (1 if arms_open else 0) + (1 if legs_open else 0)
        close_score = (1 if arms_close else 0) + (1 if legs_close else 0)

        if open_score == 2 and self.stage != "open":
            self.stage = "open"

        elif close_score == 2 and self.stage == "open":
            if (now - self.last_count_t) >= COOLDOWN_SEC:
                self.stage = "closed"
                self.count += 1
                self.last_count_t = now

    def reset(self):
        self.__init__()


def get_arm_angle(detector, img):
    # Angle at the shoulder between hip and wrist -- tracks how raised the
    # arm is, independent of elbow bend.
    left = detector.findAngle(img, 23, 11, 15, False)
    right = detector.findAngle(img, 24, 12, 16, False)

    if left is None or right is None:
        return None

    return (left + right) / 2


def get_leg_ratio(detector):
    l_shoulder = detector.getPoint(11)
    r_shoulder = detector.getPoint(12)
    l_ankle = detector.getPoint(27)
    r_ankle = detector.getPoint(28)

    if not (l_shoulder and r_shoulder and l_ankle and r_ankle):
        return None

    shoulder_width = max(abs(l_shoulder[0] - r_shoulder[0]), 1)
    ankle_gap = abs(l_ankle[0] - r_ankle[0])

    return ankle_gap / shoulder_width


def fmt(v):
    return f"{v:.2f}" if v is not None else "None"


# def draw_debug(img, arm_angle, leg_ratio, stage):
#     line = f"arm={fmt(arm_angle)}  legRatio={fmt(leg_ratio)}  stage={stage}"
#     cv2.putText(img, line, (20, 705), cv2.FONT_HERSHEY_SIMPLEX, 0.6, YELLOW, 2)


def draw_visibility_warning(img):
    cv2.rectangle(img, (0, 0), (1280, 720), (0, 0, 180), 4)
    cv2.putText(
        img, "Body not fully visible - move back",
        (320, 680), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 100, 255), 2
    )


def main():
    cap = cv2.VideoCapture(VIDEO_SOURCE, cv2.CAP_DSHOW)
    cap.set(cv2.CAP_PROP_ZOOM, 100)
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1920)   # <-- add this
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 1080)  # <-- add this

    detector = PoseDetector(
        detectionCon=0.7,
        trackCon=0.7,
        smoothing_alpha=0.4
    )

    counter = JumpingJackCounter()

    start = time.time()
    prev = time.time()

    WIN = "Jumping Jack"

    cv2.namedWindow(WIN, cv2.WINDOW_NORMAL)
    cv2.setWindowProperty(WIN, cv2.WND_PROP_FULLSCREEN, cv2.WINDOW_FULLSCREEN)

    while True:
        ok, img = cap.read()
        if not ok:
            break

        img = cv2.resize(img, (1280, 720))
        img = cv2.flip(img, 1)

        now = time.time()
        fps = 1 / max(now - prev, 0.001)
        prev = now

        remaining = max(0, SESSION_TIME - (now - start))
        if remaining <= 0:
            break

        img = detector.findPose(img, True)
        lm = detector.findPosition(img, False)

        arm_angle = None
        leg_ratio = None
        visible = False

        if lm:
            visible = detector.areVisible(REQUIRED_LANDMARKS, VIS_THRESH)
            if visible:
                arm_angle = get_arm_angle(detector, img)
                leg_ratio = get_leg_ratio(detector)

        counter.update(arm_angle, leg_ratio, now)

        if lm and not visible:
            draw_visibility_warning(img)

        # if DEBUG:
        #     draw_debug(img, arm_angle, leg_ratio, counter.stage)

        draw_hud(
            img,
            "JUMPING JACK",
            counter.count,
            counter.stage.upper() if counter.stage else "WAITING",
            remaining,
            fps,
            GREEN
        )

        cv2.imshow(WIN, img)

        key = cv2.waitKey(1) & 0xff

        if key == ord("q"):
            break

        if key == ord("r"):
            counter.reset()

    cap.release()
    cv2.destroyAllWindows()

    show_timeout_screen("Jumping Jack", counter.count)
    print(f"Total Jumping Jacks: {counter.count}")


if __name__ == "__main__":
    main()