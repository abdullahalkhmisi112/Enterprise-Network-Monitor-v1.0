import socket


class NetworkTools:

    @staticmethod
    def dns_lookup(host):

        try:

            ip = socket.gethostbyname(host)

            return f"""
Hostname : {host}

IP Address : {ip}
"""

        except Exception as e:

            return str(e)


    @staticmethod
    def reverse_lookup(ip):

        try:

            hostname = socket.gethostbyaddr(ip)

            return f"""
IP Address : {ip}

Hostname : {hostname[0]}
"""

        except Exception as e:

            return str(e)