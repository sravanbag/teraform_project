
from firewall import firewall
import logging
import pytest

log = logging.getLogger(__name__)

def test_firewall_allowed():
    result1 = firewall(443)
    assert result1 == "ALLOW"

def test_firewall_blocked():
    result2 = firewall(222)
    assert result2 == "BLOCK"

def test_telnet_blocked():
    result3 = firewall(23)
    assert result3 == "BLOCK"

def test_invalid_port_number():
    with pytest.raises(ValueError) as error:
        firewall(70000)
    print(error.value)
    






    


    