import argparse
import time
from pathlib import Path
import cv2

p = argparse.ArgumentParser()
p.add_argument('--name', required=True)
p.add_argument('--count', type=int, default=120)
p.add_argument('--device', type=int, default=1)
args = p.parse_args()

out = Path.home() / 'dataset' / args.name
out.mkdir(parents=True, exist_ok=True)

cap = cv2.VideoCapture(args.device, cv2.CAP_V4L2)
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

if not cap.isOpened():
    raise SystemExit('Cannot open camera')

count = len(list(out.glob('*.jpg')))
window = 'Group 10 - Dataset Capture'
cv2.namedWindow(window, cv2.WINDOW_NORMAL)
cv2.resizeWindow(window, 960, 720)

try:
    while count < args.count:
        ok, frame = cap.read()
        if not ok:
            print('Cannot read camera frame')
            break

        preview = frame.copy()

        cv2.rectangle(preview, (0, 0), (640, 65), (0, 0, 0), -1)

        cv2.putText(
            preview,
            f'{args.name}: {count}/{args.count}',
            (10, 25),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7, (0, 255, 0), 2
        )

        cv2.putText(
            preview,
            'SPACE: Capture | Q: Quit',
            (10, 52),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6, (255, 255, 255), 1
        )

        cv2.imshow(window, preview)
        key = cv2.waitKey(1) & 0xFF

        if key == ord('q') or key == 27:
            break

        if key == 32:
            filename = out / f'{args.name}_{time.time_ns()}.jpg'
            if cv2.imwrite(str(filename), frame):
                count += 1
                print(f'Captured {count}/{args.count}', flush=True)
            else:
                print('Image saving failed', flush=True)

finally:
    cap.release()
    cv2.destroyAllWindows()
    print(f'Total images: {count}')
