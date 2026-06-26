# import cv2
# import numpy as np


# # ─────────────────────────────────────────────
# # TEXT WITH BACKGROUND
# # ─────────────────────────────────────────────

# def draw_text_with_bg(
#     img,
#     text,
#     pos,
#     font_scale=0.6,
#     text_color=(255,255,255),
#     bg_color=(0,0,0),
#     thickness=2,
#     padding=6
# ):

#     x, y = pos

#     font = cv2.FONT_HERSHEY_SIMPLEX

#     (w, h), _ = cv2.getTextSize(
#         text,
#         font,
#         font_scale,
#         thickness
#     )


#     cv2.rectangle(
#         img,
#         (x-padding, y-h-padding),
#         (x+w+padding, y+padding),
#         bg_color,
#         cv2.FILLED
#     )


#     cv2.putText(
#         img,
#         text,
#         (x,y),
#         font,
#         font_scale,
#         text_color,
#         thickness,
#         cv2.LINE_AA
#     )



# # ─────────────────────────────────────────────
# # FPS
# # ─────────────────────────────────────────────

# def draw_fps(
#     img,
#     fps,
#     x=1150,
#     y=40
# ):

#     cv2.putText(
#         img,
#         f"FPS: {int(fps)}",
#         (x,y),
#         cv2.FONT_HERSHEY_SIMPLEX,
#         0.7,
#         (180,180,180),
#         2,
#         cv2.LINE_AA
#     )



# # ─────────────────────────────────────────────
# # TIMER
# # ─────────────────────────────────────────────

# def draw_timer(
#     img,
#     remaining
# ):

#     mins, secs = divmod(int(remaining),60)

#     cv2.putText(
#         img,
#         f"{mins}:{secs:02d}",
#         (570,60),
#         cv2.FONT_HERSHEY_SIMPLEX,
#         1.5,
#         (0,165,255),
#         3,
#         cv2.LINE_AA
#     )



# # ─────────────────────────────────────────────
# # PANEL
# # ─────────────────────────────────────────────

# def draw_panel(
#     img,
#     x,
#     y,
#     w,
#     h,
#     alpha=0.55
# ):

#     overlay = img.copy()

#     cv2.rectangle(
#         overlay,
#         (x,y),
#         (x+w,y+h),
#         (20,20,20),
#         cv2.FILLED
#     )

#     cv2.addWeighted(
#         overlay,
#         alpha,
#         img,
#         1-alpha,
#         0,
#         img
#     )



# # ─────────────────────────────────────────────
# # PROGRESS BAR
# # ─────────────────────────────────────────────

# def draw_progress_bar(
#     img,
#     x,
#     y,
#     width,
#     height,
#     value,
#     maximum,
#     color
# ):

#     cv2.rectangle(
#         img,
#         (x,y),
#         (x+width,y+height),
#         (50,50,50),
#         cv2.FILLED
#     )


#     if maximum:

#         fill = int(
#             min(value/maximum,1)
#             *
#             width
#         )

#         cv2.rectangle(
#             img,
#             (x,y),
#             (x+fill,y+height),
#             color,
#             cv2.FILLED
#         )



# # ─────────────────────────────────────────────
# # TIMEOUT RESULT WINDOW
# # ─────────────────────────────────────────────

# def show_timeout_screen(exercise, count):
#     w, h = 680, 320

#     result = np.zeros((h, w, 3), dtype=np.uint8)
#     result[:] = (18, 22, 36)

#     cv2.rectangle(result, (0, 0), (w, 5), (113, 113, 248), cv2.FILLED)

#     font = cv2.FONT_HERSHEY_SIMPLEX

#     cv2.putText(
#         result,
#         "Time's up!",
#         (40, 100),
#         font,
#         2.0,
#         (113, 113, 248),
#         3,
#         cv2.LINE_AA
#     )

#     cv2.putText(
#         result,
#         f"{exercise} Count: {count}",
#         (40, 170),
#         font,
#         0.9,
#         (125, 211, 252),
#         2,
#         cv2.LINE_AA
#     )

#     cv2.putText(
#         result,
#         "Session Finished",
#         (40, 230),
#         font,
#         0.7,
#         (240, 240, 240),
#         2,
#         cv2.LINE_AA
#     )

#     cv2.namedWindow("Result", cv2.WINDOW_NORMAL)
#     cv2.imshow("Result", result)

#     cv2.waitKey(5000)

#     try:
#         cv2.destroyWindow("Result")
#     except:
#         pass


import cv2
import numpy as np


def draw_text_with_bg(
    img,
    text,
    pos,
    font_scale=0.6,
    text_color=(255,255,255),
    bg_color=(0,0,0),
    thickness=2,
    padding=6
):

    x,y = pos

    font = cv2.FONT_HERSHEY_SIMPLEX

    (w,h),_ = cv2.getTextSize(
        text,
        font,
        font_scale,
        thickness
    )

    cv2.rectangle(
        img,
        (x-padding,y-h-padding),
        (x+w+padding,y+padding),
        bg_color,
        cv2.FILLED
    )

    cv2.putText(
        img,
        text,
        (x,y),
        font,
        font_scale,
        text_color,
        thickness,
        cv2.LINE_AA
    )



def draw_panel(
    img,
    x,
    y,
    w,
    h,
    alpha=0.55
):

    overlay = img.copy()

    cv2.rectangle(
        overlay,
        (x,y),
        (x+w,y+h),
        (15,15,15),
        cv2.FILLED
    )

    cv2.addWeighted(
        overlay,
        alpha,
        img,
        1-alpha,
        0,
        img
    )



def draw_fps(
    img,
    fps
):

    draw_text_with_bg(
        img,
        f"FPS : {int(fps)}",
        (1120,45),
        font_scale=0.7,
        text_color=(180,180,180)
    )



def draw_timer(
    img,
    remaining
):

    mins,secs = divmod(
        int(remaining),
        60
    )

    draw_text_with_bg(
        img,
        f"{mins}:{secs:02d}",
        (590,65),
        font_scale=1.5,
        text_color=(0,165,255),
        thickness=3
    )



def draw_hud(
    img,
    exercise,
    count,
    state,
    remaining,
    fps,
    color=(0,220,80)
):

    h,w = img.shape[:2]




    draw_text_with_bg(
        img,
        exercise.upper(),
        (40,65),
        font_scale=1.2,
        text_color=(0,165,255),
        thickness=3
    )


    draw_text_with_bg(
        img,
        f"SCORE : {count}",
        (40,125),
        font_scale=1.5,
        text_color=color,
        thickness=3
    )


    draw_text_with_bg(
        img,
        f"STATE : {state}",
        (40,175),
        font_scale=0.8,
        text_color=(255,255,255)
    )


    draw_timer(
        img,
        remaining
    )


    draw_fps(
        img,
        fps
    )





def show_timeout_screen(
    exercise,
    count
):

    w,h = 700,350

    result = np.zeros(
        (h,w,3),
        dtype=np.uint8
    )


    result[:] = (18,22,36)


    cv2.rectangle(
        result,
        (0,0),
        (w,6),
        (0,165,255),
        cv2.FILLED
    )


    cv2.putText(
        result,
        "SESSION COMPLETE",
        (45,100),
        cv2.FONT_HERSHEY_SIMPLEX,
        1.8,
        (0,165,255),
        3,
        cv2.LINE_AA
    )


    cv2.putText(
        result,
        f"{exercise.upper()} : {count}",
        (45,175),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0,220,80),
        3,
        cv2.LINE_AA
    )


    cv2.putText(
        result,
        "Good Work!",
        (45,240),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (240,240,240),
        2,
        cv2.LINE_AA
    )


    cv2.namedWindow(
        "Result",
        cv2.WINDOW_NORMAL
    )

    cv2.imshow(
        "Result",
        result
    )

    cv2.waitKey(5000)

    cv2.destroyAllWindows()