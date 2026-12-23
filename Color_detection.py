import cv2 as cv
import PIL.Image as Image
import numpy as np

def get_limits(color):
    c = np.uint8([[color]])
    
    hsv_color = cv.cvtColor(c,cv.COLOR_BGR2HSV)
    
    lower_limit = np.array([hsv_color[0][0][0] - 10,100,100])
    upper_limit = np.array([hsv_color[0][0][0] + 10,255,255])
    
    return lower_limit,upper_limit

def find_box(frame,color):
    hsv_frame = cv.cvtColor(frame,cv.COLOR_BGR2HSV)
    lower_limit,upper_limit = get_limits(color)

    mask = cv.inRange(hsv_frame,lower_limit,upper_limit)
    return Image.fromarray(mask).getbbox()

def draw_box(frame,color):
    bbox = find_box(frame,color)
    if bbox:
        x1,y1,x2,y2 = bbox
        cv.rectangle(frame,(x1,y1),(x2,y2),(0,255,0),3)
    return frame

def main():
    cap = cv.VideoCapture(0)
    Yellow = [0,255,255]
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        cv.imshow("frame",draw_box(frame,Yellow))

        if cv.waitKey(1) == ord('q'):
            break

    cap.release()
    cv.destroyAllWindows()

if __name__ == "__main__":
    main()
