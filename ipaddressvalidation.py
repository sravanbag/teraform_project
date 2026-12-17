
import re

def validate_ip(ip):
    pattern = r"^(\d{1,3}\.){3}\d{1,3}$"

    if not isinstance(ip,str):
        raise TypeError("IP must be string")

    if not re.match(pattern,ip):
        raise ValueError("Invalid Ip address format")

    octets = ip.split(".")
    for octet in octets:
        if int(octet) > 255:
            raise ValueError("IP octet cannot exceed 255")

    return True