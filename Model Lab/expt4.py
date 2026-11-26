
import cv2

cap = cv2.VideoCapture("input.mp4")

fps = cap.get(cv2.CAP_PROP_FPS)
w = int(cap.get(3))
h = int(cap.get(4))

fourcc = cv2.VideoWriter_fourcc(*'mp4v')

slow = cv2.VideoWriter(
    "slow.mp4", fourcc, fps/2, (w,h))

fast = cv2.VideoWriter(
    "fast.mp4", fourcc, fps*2, (w,h))

while True:
    ret, frame = cap.read()

    if not ret:
        break

    slow.write(frame)
    fast.write(frame)

cap.release()
slow.release()
fast.release()

print("Videos Saved Successfully")
