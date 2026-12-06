
from ultralytics import YOLO

# Load YOLO model
model = YOLO("yolo11n.pt")


def detect_objects(video_path):

    results = model.predict(
    source=video_path,
    save=False,
    conf=0.4,
    imgsz=416,
    vid_stride=2,
    verbose=False
    )

    detected_objects = set()
    max_people = 0

    print("\nObject Detection Started...")

    for result in results:

        person_count = 0

        if result.boxes is not None:

            for box in result.boxes:

                class_id = int(box.cls[0])
                object_name = model.names[class_id]

                if object_name == "person":
                    person_count += 1

                detected_objects.add(object_name)

        max_people = max(max_people, person_count)

    detected_objects = sorted(detected_objects)

    print("\nUnique Objects:", detected_objects)
    print("Maximum people in one frame:", max_people)
    print("Detection completed successfully!")

    return detected_objects, max_people
