# # import cv2
# # import numpy as np
# # import time
# # import sys, os
# # sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

# # from utils import draw_text_with_bg
# # from poseModule import PoseDetector

# # # ─── CONFIG (UNCHANGED) ───────────────────────────────────────────────────────
# # VIDEO_SOURCE = 0
# # SESSION_TIME = 60

# # GREEN = (0, 220, 80)
# # RED   = (0, 0, 255)

# # detector = PoseDetector()


# # def calculate_angle(a, b, c):
# #     a, b, c = np.array(a), np.array(b), np.array(c)
# #     ab = a - b
# #     bc = c - b
# #     denom = np.linalg.norm(ab) * np.linalg.norm(bc)
# #     if denom == 0:
# #         return 180
# #     cosine_angle = np.clip(np.dot(ab, bc) / denom, -1.0, 1.0)
# #     return np.degrees(np.arccos(cosine_angle))


# # def update_count(angle, stage, count):
# #     color = RED
# #     if angle > 160:
# #         stage = "up"
# #         color = RED
# #     elif angle < 120 and stage == "up":
# #         count += 1
# #         stage  = "down"
# #         color  = GREEN
# #     return stage, count, color


# # def main():
# #     cap = cv2.VideoCapture(VIDEO_SOURCE, cv2.CAP_DSHOW)
# #     cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
# #     cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

# #     if not cap.isOpened():
# #         print("Total Squats: 0")
# #         return

# #     for _ in range(10):
# #         cap.read()

# #     count      = 0
# #     stage      = None
# #     color      = RED
# #     start_time = time.time()

# #     while True:
# #         success, frame = cap.read()
# #         if not success:
# #             continue

# #         frame   = cv2.flip(frame, 1)
# #         elapsed = time.time() - start_time
# #         remaining = max(0, SESSION_TIME - elapsed)

# #         if remaining <= 0:
# #             break

# #         frame = detector.findPose(frame, draw=False)
# #         lm    = detector.findPosition(frame, draw=False)

# #         try:
# #             if lm and len(lm) > 28:
# #                 right_shoulder = lm[12][1:]
# #                 right_hip      = lm[24][1:]
# #                 right_knee     = lm[26][1:]
# #                 right_ankle    = lm[28][1:]

# #                 knee_angle = calculate_angle(right_hip, right_knee, right_ankle)
# #                 hip_angle  = calculate_angle(right_shoulder, right_hip, right_knee)

# #                 stage, count, color = update_count(knee_angle, stage, count)

# #                 cv2.line(frame, tuple(right_shoulder), tuple(right_hip), (255, 255, 255), 2)
# #                 cv2.line(frame, tuple(right_hip),      tuple(right_knee), color, 3)
# #                 cv2.line(frame, tuple(right_knee),     tuple(right_ankle), color, 3)

# #                 draw_text_with_bg(frame, f"Count: {count}", (50, 60),
# #                                   font_scale=1.5, thickness=3, bg_color=color)
# #                 draw_text_with_bg(frame, f"Knee: {int(knee_angle)}", tuple(right_knee),
# #                                   font_scale=0.8, thickness=2)
# #                 draw_text_with_bg(frame, f"Hip: {int(hip_angle)}",
# #                                   (right_hip[0] - 100, right_hip[1]),
# #                                   font_scale=0.8, thickness=2)
# #         except Exception:
# #             pass

# #         mins, secs = divmod(int(remaining), 60)
# #         draw_text_with_bg(frame, f"Time: {mins:02d}:{secs:02d}", (900, 60),
# #                           font_scale=1.2, thickness=2, bg_color=(0, 0, 0))

# #         resized = cv2.resize(frame, (960, 540))
# #         cv2.imshow("Squat Counter", resized)

# #         if cv2.waitKey(1) & 0xFF == ord('q'):
# #             break

# #     cap.release()
# #     cv2.destroyAllWindows()
# #     print(f"Total Squats: {count}")


# # if __name__ == "__main__":
# #     main()

# import cv2
# import numpy as np
# import time
# import sys, os

# sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

# from poseModule import PoseDetector
# from utils import draw_text_with_bg, show_timeout_screen

# # ─── CONFIG (UNCHANGED) ───────────────────────────────────────────────────────
# VIDEO_SOURCE = 0
# SESSION_TIME = 60

# GREEN = (0, 220, 80)
# RED = (0, 0, 255)
# WHITE = (240, 240, 240)

# detector = PoseDetector()


# def calculate_angle(a, b, c):
#     a, b, c = np.array(a), np.array(b), np.array(c)
#     ab = a - b
#     bc = c - b
#     denom = np.linalg.norm(ab) * np.linalg.norm(bc)
#     if denom == 0:
#         return 180
#     cosine_angle = np.clip(np.dot(ab, bc) / denom, -1.0, 1.0)
#     return np.degrees(np.arccos(cosine_angle))


# def update_count(angle, stage, count):
#     color = RED

#     if angle > 160:
#         stage = "up"
#         color = RED

#     elif angle < 120 and stage == "up":
#         count += 1
#         stage = "down"
#         color = GREEN

#     return stage, count, color


# def main():
#     cap = cv2.VideoCapture(VIDEO_SOURCE, cv2.CAP_DSHOW)

#     cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
#     cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

#     if not cap.isOpened():
#         print("Total Squats: 0")
#         return

#     for _ in range(10):
#         cap.read()

#     count = 0
#     stage = None
#     color = RED

#     start_time = time.time()

#     WIN = "Squat Counter"

#     cv2.namedWindow(WIN, cv2.WINDOW_NORMAL)
#     cv2.setWindowProperty(WIN, cv2.WND_PROP_FULLSCREEN, cv2.WINDOW_FULLSCREEN)

#     while True:

#         success, frame = cap.read()

#         if not success:
#             continue

#         frame = cv2.flip(frame, 1)

#         elapsed = time.time() - start_time
#         remaining = max(0, SESSION_TIME - elapsed)

#         if remaining <= 0:
#             break

#         frame = detector.findPose(frame, draw=True)

#         lm = detector.findPosition(frame, draw=False)

#         knee_angle = None
#         hip_angle = None

#         try:

#             if lm and len(lm) > 28:

#                 right_shoulder = lm[12][1:]
#                 right_hip = lm[24][1:]
#                 right_knee = lm[26][1:]
#                 right_ankle = lm[28][1:]

#                 knee_angle = calculate_angle(
#                     right_hip,
#                     right_knee,
#                     right_ankle
#                 )

#                 hip_angle = calculate_angle(
#                     right_shoulder,
#                     right_hip,
#                     right_knee
#                 )

#                 stage, count, color = update_count(
#                     knee_angle,
#                     stage,
#                     count
#                 )

#                 cv2.line(
#                     frame,
#                     tuple(right_shoulder),
#                     tuple(right_hip),
#                     WHITE,
#                     2
#                 )

#                 cv2.line(
#                     frame,
#                     tuple(right_hip),
#                     tuple(right_knee),
#                     color,
#                     3
#                 )

#                 cv2.line(
#                     frame,
#                     tuple(right_knee),
#                     tuple(right_ankle),
#                     color,
#                     3
#                 )

#                 draw_text_with_bg(
#                     frame,
#                     f"COUNT: {count}",
#                     (40, 70),
#                     font_scale=1.6,
#                     thickness=3,
#                     bg_color=color
#                 )

#                 draw_text_with_bg(
#                     frame,
#                     f"Knee: {int(knee_angle)}",
#                     tuple(right_knee),
#                     font_scale=0.8,
#                     thickness=2
#                 )

#                 draw_text_with_bg(
#                     frame,
#                     f"Hip: {int(hip_angle)}",
#                     (right_hip[0]-100, right_hip[1]),
#                     font_scale=0.8,
#                     thickness=2
#                 )

#         except Exception:
#             pass

#         mins, secs = divmod(int(remaining), 60)

#         draw_text_with_bg(
#             frame,
#             f"TIME: {mins:02d}:{secs:02d}",
#             (950, 60),
#             font_scale=1.2,
#             thickness=2,
#             bg_color=(0,0,0)
#         )

#         draw_text_with_bg(
#             frame,
#             "Q = QUIT",
#             (500, 700),
#             font_scale=0.6,
#             thickness=2
#         )

#         cv2.imshow(WIN, frame)

#         if cv2.waitKey(1) & 0xFF == ord('q'):
#             break

#     cap.release()
#     cv2.destroyAllWindows()

#     show_timeout_screen(
#         "Squat",
#         count
#     )

#     print(f"Total Squats: {count}")


# if __name__ == "__main__":
#     main()

import cv2
import numpy as np
import time
import sys, os

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from poseModule import PoseDetector
from utils import draw_hud, show_timeout_screen

VIDEO_SOURCE = 1
SESSION_TIME = 60


GREEN = (0, 220, 80)
RED = (0, 0, 255)
WHITE = (240, 240, 240)


detector = PoseDetector()


def calculate_angle(a, b, c):

    a = np.array(a)
    b = np.array(b)
    c = np.array(c)

    ab = a - b
    bc = c - b

    denom = np.linalg.norm(ab) * np.linalg.norm(bc)

    if denom == 0:
        return 180

    cosine = np.dot(ab, bc) / denom

    cosine = np.clip(cosine, -1.0, 1.0)

    return np.degrees(np.arccos(cosine))


def update_count(angle, stage, count):

    color = RED

    if angle > 160:

        stage = "UP"
        color = RED

    elif angle < 120 and stage == "UP":

        count += 1

        stage = "DOWN"

        color = GREEN

    return stage, count, color


def main():

    cap = cv2.VideoCapture(VIDEO_SOURCE, cv2.CAP_DSHOW)

    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)

    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

    if not cap.isOpened():

        print("Total Squats: 0")

        return

    for _ in range(10):

        cap.read()

    count = 0

    stage = "UP"

    color = RED

    start_time = time.time()

    prev = time.time()

    WIN = "Squat Counter"

    cv2.namedWindow(WIN, cv2.WINDOW_NORMAL)

    cv2.setWindowProperty(WIN, cv2.WND_PROP_FULLSCREEN, cv2.WINDOW_FULLSCREEN)

    while True:

        success, frame = cap.read()

        if not success:

            continue

        frame = cv2.flip(frame, 1)

        now = time.time()

        fps = 1 / max(now - prev, 0.001)

        prev = now

        remaining = max(0, SESSION_TIME - (now - start_time))

        if remaining <= 0:

            break

        frame = detector.findPose(frame, True)

        lm = detector.findPosition(frame, False)

        knee_angle = None

        hip_angle = None

        try:

            if lm and len(lm) > 28:

                right_shoulder = lm[12][1:]

                right_hip = lm[24][1:]

                right_knee = lm[26][1:]

                right_ankle = lm[28][1:]

                knee_angle = calculate_angle(right_hip, right_knee, right_ankle)

                hip_angle = calculate_angle(right_shoulder, right_hip, right_knee)

                stage, count, color = update_count(knee_angle, stage, count)

                cv2.line(frame, tuple(right_shoulder), tuple(right_hip), WHITE, 2)

                cv2.line(frame, tuple(right_hip), tuple(right_knee), color, 3)

                cv2.line(frame, tuple(right_knee), tuple(right_ankle), color, 3)

        except:

            pass

        draw_hud(frame, "SQUAT", count, stage, remaining, fps, color)

        cv2.imshow(WIN, frame)

        key = cv2.waitKey(1) & 0xFF

        if key == ord("q"):

            break

    cap.release()

    cv2.destroyAllWindows()

    show_timeout_screen("Squat", count)

    print(f"Total Squats: {count}")


if __name__ == "__main__":

    main()
