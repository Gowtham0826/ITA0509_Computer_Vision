from pathlib import Path

import cv2


video_path = Path(__file__).resolve().parent / "sample.mp4"
video = cv2.VideoCapture(str(video_path))

if not video.isOpened():
    raise SystemExit(f"Could not open video: {video_path}")

fps = video.get(cv2.CAP_PROP_FPS)
if fps <= 0:
    fps = 30

sample_frames = []
for frame_number, title in ((0, "Normal"), (18, "Slow"), (45, "Fast")):
    video.set(cv2.CAP_PROP_POS_FRAMES, frame_number)
    success, frame = video.read()
    if not success:
        raise SystemExit(f"Could not read video frame {frame_number}: {video_path}")
    cv2.putText(frame, f"{title} motion", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
    sample_frames.append(frame)

output_path = video_path.parent / "Exp7_Video_Slow_Fast_Motion_Output.jpg"
if not cv2.imwrite(str(output_path), cv2.hconcat(sample_frames)):
    raise SystemExit(f"Could not save output image: {output_path}")

video.set(cv2.CAP_PROP_POS_FRAMES, 0)
speeds = {"n": ("Normal", 1), "s": ("Slow", 0.25), "f": ("Fast", 2)}
speed_key = "n"
print("Playback: n = normal, s = slow, f = fast, q = quit")

while True:
    success, frame = video.read()
    if not success:
        video.set(cv2.CAP_PROP_POS_FRAMES, 0)
        continue

    title, multiplier = speeds[speed_key]
    cv2.putText(frame, f"{title} motion", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
    cv2.imshow("Video Playback (n/s/f to change speed, q to quit)", frame)
    key = cv2.waitKey(max(1, int(1000 / (fps * multiplier)))) & 0xFF

    if key == ord("q"):
        break
    if key in (ord("n"), ord("s"), ord("f")):
        speed_key = chr(key)

video.release()
cv2.destroyAllWindows()
