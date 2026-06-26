# import cv2
# import time
# import numpy as np
# from collections import deque
# import sys,os

# sys.path.insert(0,os.path.dirname(os.path.dirname(__file__)))

# from poseModule import PoseDetector
# from utils import (
#     draw_hud,
#     show_timeout_screen
# )


# VIDEO_SOURCE = 1

# SESSION_TIME = 60

# ARM_DOWN = 105
# ARM_UP = 130

# MIN_HIP_MOVE = 12
# MIN_REP_GAP = 0.5

# KNEE_MIN = 120

# SMOOTH_SIZE = 5


# GREEN = (0,220,80)
# RED = (0,60,255)
# ORANGE = (0,165,255)


# class Smoother:

#     def __init__(self,size=SMOOTH_SIZE):
#         self.buf = deque(maxlen=size)


#     def update(self,value):

#         if value is None:
#             return None

#         self.buf.append(value)

#         return float(np.mean(self.buf))


# class PushupCounter:

#     def __init__(self):

#         self.count = 0
#         self.stage = "UP"
#         self.last_rep = 0
#         self.top_hip = None


#     def update(
#         self,
#         arm_angle,
#         hip_y,
#         knee_angle,
#         now
#     ):

#         if arm_angle is None or hip_y is None:
#             return


#         if self.top_hip is None:

#             self.top_hip = hip_y


#         hip_drop = hip_y-self.top_hip


#         if (
#             arm_angle < ARM_DOWN
#             and
#             hip_drop > MIN_HIP_MOVE
#             and
#             knee_angle > KNEE_MIN
#         ):

#             self.stage="DOWN"


#         if arm_angle > ARM_UP:


#             if (
#                 self.stage=="DOWN"
#                 and
#                 now-self.last_rep > MIN_REP_GAP
#             ):

#                 self.count += 1
#                 self.last_rep = now


#             self.stage="UP"
#             self.top_hip=hip_y


# def main():

#     cap=cv2.VideoCapture(
#         VIDEO_SOURCE
#     )


#     if not cap.isOpened():

#         print(
#             "Video not found:",
#             VIDEO_SOURCE
#         )

#         return


#     detector=PoseDetector(
#         detectionCon=0.6,
#         trackCon=0.6
#     )


#     smoother=Smoother()

#     counter=PushupCounter()


#     start_time=time.time()

#     prev_time=time.time()


#     WIN="Pushup Counter"


#     cv2.namedWindow(
#         WIN,
#         cv2.WINDOW_NORMAL
#     )


#     cv2.setWindowProperty(
#         WIN,
#         cv2.WND_PROP_FULLSCREEN,
#         cv2.WINDOW_FULLSCREEN
#     )


#     while True:


#         success,img=cap.read()


#         if not success:
#             break


#         img=cv2.resize(
#             img,
#             (1280,720)
#         )


#         img=cv2.flip(
#             img,
#             1
#         )


#         now=time.time()


#         fps=1/max(
#             now-prev_time,
#             0.001
#         )


#         prev_time=now


#         remaining=SESSION_TIME-(now-start_time)


#         if remaining<=0:
#             break


#         img=detector.findPose(
#             img,
#             True
#         )


#         lm=detector.findPosition(
#             img,
#             False
#         )


#         arm_angle=None
#         hip_y=None
#         knee_angle=None


#         if lm and len(lm)>28:


#             left_arm=detector.findAngle(
#                 img,
#                 11,
#                 13,
#                 15,
#                 False
#             )


#             right_arm=detector.findAngle(
#                 img,
#                 12,
#                 14,
#                 16,
#                 False
#             )


#             if left_arm and right_arm:

#                 arm_angle=smoother.update(
#                     (left_arm+right_arm)/2
#                 )


#             hip_y=(
#                 lm[23][2]+
#                 lm[24][2]
#             )/2


#             left_knee=detector.findAngle(
#                 img,
#                 23,
#                 25,
#                 27,
#                 False
#             )


#             right_knee=detector.findAngle(
#                 img,
#                 24,
#                 26,
#                 28,
#                 False
#             )


#             if left_knee and right_knee:

#                 knee_angle=(
#                     left_knee+
#                     right_knee
#                 )/2


#         counter.update(
#             arm_angle,
#             hip_y,
#             knee_angle,
#             now
#         )


#         draw_hud(
#             img,
#             "PUSHUP",
#             counter.count,
#             counter.stage,
#             remaining,
#             fps,
#             GREEN
#         )


#         cv2.imshow(
#             WIN,
#             img
#         )


#         key=cv2.waitKey(1)&0xff


#         if key==ord("q"):

#             break


#     cap.release()

#     cv2.destroyAllWindows()


#     show_timeout_screen(
#         "Pushups",
#         counter.count
#     )


#     print(
#         "Total Pushups:",
#         counter.count
#     )


# if __name__=="__main__":

    # main()
import cv2
import time
import numpy as np
from collections import deque
import sys, os

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from poseModule import PoseDetector
from utils import (
    draw_hud,
    show_timeout_screen
)

VIDEO_SOURCE = 0
SESSION_TIME = 60

ARM_DOWN = 105
ARM_UP = 130

MIN_HIP_MOVE = 25
MIN_REP_GAP = 0.5

KNEE_MIN = 120
BODY_MIN = 150

SMOOTH_SIZE = 5

GREEN = (0, 220, 80)
RED = (0, 60, 255)
ORANGE = (0, 165, 255)


class Smoother:

    def __init__(self, size=SMOOTH_SIZE):
        self.buf = deque(maxlen=size)

    def update(self, value):

        if value is None:
            return None

        self.buf.append(value)

        return float(np.mean(self.buf))


class PushupCounter:

    def __init__(self):

        self.count = 0
        self.stage = "UP"
        self.last_rep = 0

        self.top_hip = None
        self.top_shoulder = None

    def update(
        self,
        arm_angle,
        hip_y,
        shoulder_y,
        knee_angle,
        body_angle,
        now
    ):

        if (
            arm_angle is None
            or hip_y is None
            or shoulder_y is None
            or knee_angle is None
            or body_angle is None
        ):
            return

        if self.top_hip is None:
            self.top_hip = hip_y

        if self.top_shoulder is None:
            self.top_shoulder = shoulder_y

        hip_drop = hip_y - self.top_hip
        shoulder_drop = shoulder_y - self.top_shoulder

        if (
            arm_angle < ARM_DOWN
            and shoulder_drop > 25
            and hip_drop > MIN_HIP_MOVE
            and knee_angle > KNEE_MIN
            and body_angle > BODY_MIN
        ):
            self.stage = "DOWN"

        if arm_angle > ARM_UP:

            if (
                self.stage == "DOWN"
                and now - self.last_rep > MIN_REP_GAP
            ):

                self.count += 1
                self.last_rep = now

            self.stage = "UP"
            self.top_hip = hip_y
            self.top_shoulder = shoulder_y


def main():

    cap = cv2.VideoCapture(
        VIDEO_SOURCE
    )

    if not cap.isOpened():

        print(
            "Video not found:",
            VIDEO_SOURCE
        )

        return

    detector = PoseDetector(
        detectionCon=0.6,
        trackCon=0.6
    )

    smoother = Smoother()

    counter = PushupCounter()

    start_time = time.time()

    prev_time = time.time()

    WIN = "Pushup Counter"

    cv2.namedWindow(
        WIN,
        cv2.WINDOW_NORMAL
    )

    cv2.setWindowProperty(
        WIN,
        cv2.WND_PROP_FULLSCREEN,
        cv2.WINDOW_FULLSCREEN
    )

    while True:

        success, img = cap.read()

        if not success:
            break

        img = cv2.resize(
            img,
            (1280, 720)
        )

        img = cv2.flip(
            img,
            1
        )

        now = time.time()

        fps = 1 / max(
            now - prev_time,
            0.001
        )

        prev_time = now

        remaining = SESSION_TIME - (now - start_time)

        if remaining <= 0:
            break

        img = detector.findPose(
            img,
            True
        )

        lm = detector.findPosition(
            img,
            False
        )

        arm_angle = None
        hip_y = None
        shoulder_y = None
        knee_angle = None
        body_angle = None

        if lm and len(lm) > 28:

            left_arm = detector.findAngle(
                img,
                11,
                13,
                15,
                False
            )

            right_arm = detector.findAngle(
                img,
                12,
                14,
                16,
                False
            )

            if left_arm is not None and right_arm is not None:

                arm_angle = smoother.update(
                    (left_arm + right_arm) / 2
                )

            hip_y = (
                lm[23][2] +
                lm[24][2]
            ) / 2

            shoulder_y = (
                lm[11][2] +
                lm[12][2]
            ) / 2

            left_knee = detector.findAngle(
                img,
                23,
                25,
                27,
                False
            )

            right_knee = detector.findAngle(
                img,
                24,
                26,
                28,
                False
            )

            if left_knee is not None and right_knee is not None:

                knee_angle = (
                    left_knee +
                    right_knee
                ) / 2

            left_body = detector.findAngle(
                img,
                11,
                23,
                27,
                False
            )

            right_body = detector.findAngle(
                img,
                12,
                24,
                28,
                False
            )

            if left_body is not None and right_body is not None:

                body_angle = (
                    left_body +
                    right_body
                ) / 2

        counter.update(
            arm_angle,
            hip_y,
            shoulder_y,
            knee_angle,
            body_angle,
            now
        )

        draw_hud(
            img,
            "PUSHUP",
            counter.count,
            counter.stage,
            remaining,
            fps,
            GREEN
        )

        cv2.imshow(
            WIN,
            img
        )

        key = cv2.waitKey(1) & 0xff

        if key == ord("q"):

            break

    cap.release()

    cv2.destroyAllWindows()

    show_timeout_screen(
        "Pushups",
        counter.count
    )

    print(
        "Total Pushups:",
        counter.count
    )


if __name__ == "__main__":

    main()
