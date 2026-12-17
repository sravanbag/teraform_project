
def firewall(port):
    if type(port) != int:
        raise TypeError("port must be integer")
    if port <1 or port> 65535:
        raise ValueError("port numbers must be between 1 and 65535")
    if port == 443 or port ==22:
        return "ALLOW"
    return "BLOCK"