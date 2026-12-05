
from database import add_incident, get_all_incidents, update_review_status


# Generate a new alert
def generate_alert(video_name, activity):

    if not video_name or not activity:
        raise ValueError("Video name and activity are required!")

    incident_id = add_incident(video_name, activity)

    print("New alert generated!")
    print("Incident ID:", incident_id)
    print("Activity:", activity)
    print("Review Status: Pending")

    return incident_id


# Get all alerts
def get_alerts():

    alerts = get_all_incidents()

    return alerts


# Review an alert
def review_alert(incident_id, status):

    updated = update_review_status(incident_id, status)

    if updated:
        print("Alert review updated successfully!")
    else:
        print("Alert not found!")

    return updated


# Test the alert system
if __name__ == "__main__":

    try:
        alert_id = generate_alert(
            "sample_cctv.mp4",
            "Unusual activity"
        )

        print("\nAll Alerts:")
        for alert in get_alerts():
            print(alert)

        review_alert(alert_id, "Confirmed")

        print("\nUpdated Alerts:")
        for alert in get_alerts():
            print(alert)

    except ValueError as error:
        print("Error:", error)
