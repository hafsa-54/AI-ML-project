import cv2
import cv2, requests
import time, threading, pygame
import os

API_KEY = os.getenv("API_KEY")
API_SECRET = os.getenv("API_SECRET")

URL = "https://api-us.faceplusplus.com/facepp/v3/detect"
# send frame to api for face landmarks
def get_ear(frame):
    # shrink the picture so it uploads fast
    h, w = frame.shape[:2]
    frame = cv2.resize(frame, (480, int(h * 480 / w)))
    _, buf = cv2.imencode(".jpg", frame, [cv2.IMWRITE_JPEG_QUALITY, 70])
    try:
        r = requests.post(URL,
            data={"api_key": API_KEY, "api_secret": API_SECRET, "return_landmark": 2},
            files={"image_file": buf.tobytes()}, timeout=(5, 20))
    except requests.exceptions.RequestException:
        print("Network slow, skipping this frame")
        return None
    data = r.json()
    if "error_message" in data:
        print("Face++ error:", data["error_message"])
        return None
    faces = data.get("faces", [])
    if not faces:
        print("No face found")
        return None
    lm = faces[0]["landmark"]
    def eye(side):
        top, bot = lm[f"{side}_eye_top"], lm[f"{side}_eye_bottom"]
        left, right = lm[f"{side}_eye_left_corner"], lm[f"{side}_eye_right_corner"]
        return abs(top["y"] - bot["y"]) / max(abs(left["x"] - right["x"]), 1)
    return (eye("left") + eye("right")) / 2

pygame.mixer.init()
alarm = pygame.mixer.Sound("mixkit-alert-alarm-1005.wav")

THRESHOLD = 0.19
SECONDS = 2.5
latest_ear = None      # newest result from the thread
busy = False           # is an API call running?

def worker(frame):
    global latest_ear, busy
    latest_ear = get_ear(frame)
    busy = False

closed_since, status = None, "Awake"
cap = cv2.VideoCapture(1)

while True:
    ok, frame = cap.read()
    if not ok: break

    # start a new API call only if the last one finished
    if not busy:
        busy = True
        threading.Thread(target=worker, args=(frame.copy(),), daemon=True).start()

    ear = latest_ear
    if ear is not None:
        print("EAR:", ear)
        if ear < THRESHOLD:
            if closed_since is None:
                closed_since = time.time()
            if time.time() - closed_since >= SECONDS:
                status = "DROWSY! WAKE UP!"
                if not pygame.mixer.get_busy():
                    alarm.play()
        else:
            closed_since, status = None, "Awake"
            alarm.stop()
    # if ear is None: do nothing, keep the old state

    cv2.putText(frame, status, (20, 50), cv2.FONT_HERSHEY_SIMPLEX, 1.2,
                (0, 0, 255) if "DROWSY" in status else (0, 200, 0), 3)
    cv2.imshow("Driver Alert", frame)
    if cv2.waitKey(1) & 0xFF == ord("q"): break

cap.release(); 
cv2.destroyAllWindows()


# import time, pygame
# pygame.mixer.init()
# alarm = pygame.mixer.Sound("mixkit-alert-alarm-1005.wav")

# THRESHOLD = 0.19      # Step 5 mein set hoga
# SECONDS = 2.5         # itni der aankhen band to alarm
# closed_since, last_call, status = None, 0, "Awake"

# cap = cv2.VideoCapture(0)
# while True:
#     ok, frame = cap.read()
#     if not ok: break
   

#     if time.time() - last_call > 0.7:      # har frame par API nahi
#         last_call = time.time()
#         ear = get_ear(frame)
#         print("EAR:", ear)
#         if ear is not None and ear < THRESHOLD:
#             if closed_since is None:
#                 closed_since = time.time()
#             if time.time() - closed_since >= SECONDS:
#                 status = "DROWSY! WAKE UP!"
#                 if not pygame.mixer.get_busy():
#                     alarm.play()
#         else:
#             closed_since, status = None, "Awake"
#             alarm.stop()

#     cv2.putText(frame, status, (20, 50), cv2.FONT_HERSHEY_SIMPLEX, 1.2,
#                 (0, 0, 255) if "DROWSY" in status else (0, 200, 0), 3)
#     cv2.imshow("Driver Alert", frame)
#     if cv2.waitKey(1) & 0xFF == ord("q"): break
# cap.release(); cv2.destroyAllWindows()
# cap = cv2.VideoCapture(0)   # video file ho to "video.mp4"
# while True:
#     ok, frame = cap.read()
#     if not ok: break
#     cv2.imshow("Camera", frame)
#     if cv2.waitKey(1) & 0xFF == ord("q"): break
# cap.release(); cv2.destroyAllWindows()