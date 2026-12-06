
from video_analyzer import get_video_info, analyze_video
from agent import agent
from report_generator import generate_report
from yolo_detector import detect_objects

# Main application
def main():

    print("=" * 40)
    print("       SAFEWATCH AI SYSTEM")
    print("  Unusual Activity Detection")
    print("=" * 40)

    # Get video path
    video_path = input("\nEnter CCTV video path: ")

    try:
        # Read video information
        print("\nAnalyzing video...")

        info = get_video_info(video_path)
        frames = analyze_video(video_path)
        print("\nDetecting objects with YOLO...")
        detected_objects, max_people = detect_objects(video_path)
        print("\nVideo Information:")
        for key, value in info.items():
            print(f"{key}: {value}")

        print("\nFrames Processed:", frames)

        # Get activity information
        activity = input(
            "\nEnter activity description: "
        )

        choice = input(
            "Is unusual activity flagged? (yes/no): "
        ).strip().lower()

        if choice not in ("yes", "no"):
            print("Please enter yes or no.")
            return

        # Prepare Agent input
        initial_state = {
            "video_name": info["video_name"],
            "activity": activity,
            "is_unusual": choice == "yes",
            "detected_objects": detected_objects,
            "max_people": max_people,
            "message": "",
            "incident_id": 0
        }

        # Run LangGraph Agent
        print("\nRunning AI Agent...")

        result = agent.invoke(initial_state)

        print("\nAgent Result:")
        print(result["message"])
        print("Incident ID:", result["incident_id"])

        # Generate report
        print("\nGenerating incident report...")

        report_path = generate_report()

        if report_path:
            print("Report saved at:", report_path)

        print("\nSafeWatch AI process completed!")

    except (FileNotFoundError, ValueError) as error:
        print("\nError:", error)


# Start application
if __name__ == "__main__":
    main()
