import csv
import os
from datetime import datetime

FILE_PATH = "reports/test_results.csv"

def log_result(test_name, status, duration):

    file_exists = os.path.isfile(FILE_PATH)

    with open(FILE_PATH, mode='a', newline='') as file:
        writer = csv.writer(file)

        if not file_exists:
            writer.writerow(["Test Name", "Status", "Time", "Duration"])

        writer.writerow([
            test_name,
            status,
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            f"{duration:.2f}s"
        ])