
import cv2

img = cv2.imread("input.jpg")
template = cv2.imread("watch.jpg")

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
temp = cv2.cvtColor(template, cv2.COLOR_BGR2GRAY)

result = cv2.matchTemplate(
    gray, temp, cv2.TM_CCOEFF_NORMED)

_, score, _, loc = cv2.minMaxLoc(result)

h, w = temp.shape

if score > 0.7:
    cv2.rectangle(img, loc,
                  (loc[0]+w, loc[1]+h),
                  (0,255,0), 2)
    print("Watch Detected")
else:
    print("Watch Not Detected")

cv2.imshow("Watch Detection", img)
cv2.waitKey(0)
cv2.destroyAllWindows()
