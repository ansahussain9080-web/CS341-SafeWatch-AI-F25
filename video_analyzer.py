
import cv2
from pathlib import Path


# Get video information
def get_video_info(video_path):

    video_path = Path(video_path)

    if not video_path.exists():
        raise FileNotFoundError("Video file not found!")

    video = cv2.VideoCapture(str(video_path))

    if not video.isOpened():
        raise ValueError("Unable to open video!")

    fps = video.get(cv2.CAP_PROP_FPS)
    total_frames = int(video.get(cv2.CAP_PROP_FRAME_COUNT))
    width = int(video.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(video.get(cv2.CAP_PROP_FRAME_HEIGHT))

    duration = total_frames / fps if fps > 0 else 0

    video.release()

    return {
        "video_name": video_path.name,
        "fps": fps,
        "total_frames": total_frames,
        "width": width,
        "height": height,
        "duration": round(duration, 2)
    }


# Read and analyze video frames
def analyze_video(video_path):

    video = cv2.VideoCapture(str(video_path))

    if not video.isOpened():
        raise ValueError("Unable to open video!")

    frame_count = 0

    while True:
        success, frame = video.read()

        if not success:
            break

        frame_count += 1

    video.release()

    print("Video analysis completed!")

    return frame_count


# Run file directly for testing
if __name__ == "__main__":

    path = input("Enter CCTV video path: ")

    try:
        info = get_video_info(path)
        frames = analyze_video(path)

        print("\nVideo Information:")
        for key, value in info.items():
            print(f"{key}: {value}")

        print("Frames processed:", frames)

    except (FileNotFoundError, ValueError) as error:
        print("Error:", error)
