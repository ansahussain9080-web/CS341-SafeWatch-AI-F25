
import csv
from pathlib import Path
from datetime import datetime

from database import get_all_incidents


# Generate incident report
def generate_report():

    # Get all incidents from database
    incidents = get_all_incidents()

    if not incidents:
        print("No incidents found!")
        return None

    # Create reports folder
    BASE_DIR = Path(__file__).resolve().parent
    REPORT_DIR = BASE_DIR / "reports"
    REPORT_DIR.mkdir(exist_ok=True)

    # Create report filename
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    report_path = REPORT_DIR / f"incident_report_{timestamp}.csv"

    # CSV column names
    headers = [
        "Incident ID",
        "Video Name",
        "Activity",
        "Timestamp",
        "Alert Status",
        "Review Status"
    ]

    # Write data into CSV file
    with open(report_path, "w", newline="", encoding="utf-8") as file:

        writer = csv.writer(file)

        writer.writerow(headers)
        writer.writerows(incidents)

    print("Report generated successfully!")
    print("Report location:", report_path)

    return report_path


# Run file directly for testing
if __name__ == "__main__":

    generate_report()
