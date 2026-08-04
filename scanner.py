import socket


class PortScanner:

    @staticmethod
    def scan(host):

        open_ports = []

        ports = [
            20,
            21,
            22,
            23,
            25,
            53,
            80,
            110,
            135,
            139,
            143,
            443,
            445,
            3306,
            3389,
            8080
        ]

        for port in ports:

            sock = socket.socket(
                socket.AF_INET,
                socket.SOCK_STREAM
            )

            sock.settimeout(0.5)

            result = sock.connect_ex(
                (host, port)
            )

            if result == 0:
                open_ports.append(port)

            sock.close()

        if open_ports:

            output = "Open Ports\n\n"

            for port in open_ports:

                output += f"Port {port} OPEN\n"

            return output

        return "No open ports found."