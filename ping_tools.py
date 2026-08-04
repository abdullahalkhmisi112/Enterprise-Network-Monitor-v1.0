import subprocess
import platform


class PingTool:

    @staticmethod
    def ping(host):

        if not host:
            return "No host entered."

        system = platform.system().lower()

        if system == "windows":
            command = ["ping", "-n", "4", host]
        else:
            command = ["ping", "-c", "4", host]

        try:

            result = subprocess.run(
                command,
                capture_output=True,
                text=True,
                timeout=15
            )

            return result.stdout

        except subprocess.TimeoutExpired:
            return "Ping request timed out."

        except Exception as e:
            return str(e)