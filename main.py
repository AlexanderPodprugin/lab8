import cv2
import time


def video_processing():

    cap = cv2.VideoCapture(0)

    down_points = (640, 480)

    while True:

        ret, frame = cap.read()

        if not ret:
            break

        frame = cv2.resize(frame, down_points)

        
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        
        contours, _ = cv2.findContours(gray,
                                       cv2.RETR_EXTERNAL,
                                       cv2.CHAIN_APPROX_SIMPLE)

        if len(contours) > 0:

            c = max(contours, key=cv2.contourArea)

            x, y, w, h = cv2.boundingRect(c)

            
            cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)

            
            text = f"X: {x} Y: {y}"

            # вывод координат в левом верхнем углу
            cv2.putText(frame,
                        text,
                        (10, 30),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        1,
                        (0, 255, 0),
                        2)

        cv2.imshow("frame", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

        time.sleep(0.1)

    cap.release()


if __name__ == "__main__":
    video_processing()

cv2.destroyAllWindows()