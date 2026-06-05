from datetime import datetime


def log_activity(message):

    with open("activity.log", "a") as file:

        timestamp = datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )

        file.write(
            f"{timestamp} - {message}\n"
        )