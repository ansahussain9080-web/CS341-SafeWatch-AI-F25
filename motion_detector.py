
import cv2


def detect_objects(video_path):

    detected_objects = set()
    max_motion_regions = 0

    cap = cv2.VideoCapture(video_path)

    if not cap.isOpened():
        raise ValueError("Unable to open video file.")

    print("\nBasic AI Motion Analysis Started...")

    frame_count = 0
    previous_gray = None

    # Noise removal kernel
    kernel = cv2.getStructuringElement(
        cv2.MORPH_ELLIPSE,
        (5, 5)
    )

    while True:

        ret, frame = cap.read()

        if not ret:
            break

        frame_count += 1

        # Process every second frame
        if frame_count % 2 != 0:
            continue

        # Convert frame to grayscale
        gray = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2GRAY
        )

        # Reduce noise
        gray = cv2.GaussianBlur(
            gray,
            (5, 5),
            0
        )

        # First frame becomes reference
        if previous_gray is None:
            previous_gray = gray
            continue

        # Compare consecutive frames
        frame_difference = cv2.absdiff(
            previous_gray,
            gray
        )

        # Detect significant differences
        _, threshold = cv2.threshold(
            frame_difference,
            25,
            255,
            cv2.THRESH_BINARY
        )

        # Remove small noise
        threshold = cv2.morphologyEx(
            threshold,
            cv2.MORPH_OPEN,
            kernel
        )

        # Find moving regions
        contours, _ = cv2.findContours(
            threshold,
            cv2.RETR_EXTERNAL,
            cv2.CHAIN_APPROX_SIMPLE
        )

        motion_regions = 0

        for contour in contours:

            area = cv2.contourArea(contour)

            if area > 800:
                motion_regions += 1

        max_motion_regions = max(
            max_motion_regions,
            motion_regions
        )

        if motion_regions > 0:
            detected_objects.add("Motion")

        # Update reference frame
        previous_gray = gray

    cap.release()

    detected_objects = sorted(detected_objects)

    print("\nDetected Activity:", detected_objects)
    print("Maximum Moving Regions:", max_motion_regions)
    print("Motion Analysis Completed!")

    return detected_objects, max_motion_regions
