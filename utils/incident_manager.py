import csv

def log_incident(test_name, severity):

    with open("incidents/incidents.csv","a",newline="") as file:

        writer = csv.writer(file)

        writer.writerow([test_name, severity, "Open"])