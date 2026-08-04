from datetime import datetime


class Logger:

    file = "security_log.txt"

    @staticmethod
    def write(message):

        time = datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )

        log = f"[{time}] {message}\n"

        with open(
            Logger.file,
            "a",
            encoding="utf-8"
        ) as f:

            f.write(log)