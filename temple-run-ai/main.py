import cv2

from pose.detector import PoseDetector
from utils.fps import FPSCounter


def main():

    detector = PoseDetector()
    fps_counter = FPSCounter()

    cap = cv2.VideoCapture(0)

    while True:

        success, frame = cap.read()

        if not success:
            break

        frame = cv2.flip(frame, 1)

        results = detector.detect(frame)

        frame = detector.draw(frame, results)

        fps = fps_counter.get_fps()

        cv2.putText(
            frame,
            f"FPS: {fps}",
            (20, 50),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 255, 0),
            2
        )

        cv2.imshow("Temple AI Run", frame)

        key = cv2.waitKey(1)

        if key == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()