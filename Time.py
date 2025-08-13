from datetime import datetime, timedelta

time_string = "2025-08-13T10:16:11.462Z"

try:
    dt_object = datetime.fromisoformat(time_string.replace('Z', '+00:00'))
except ValueError:
    dt_object = datetime.strptime(time_string, "%Y-%m-%dT%H:%M:%S.%fZ")

new_time = dt_object + timedelta(minutes=3)

output_time_string = new_time.isoformat(timespec='milliseconds') + 'Z'

print(output_time_string)
