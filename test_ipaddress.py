import pytest
import logging

log = logging.getLogger(__name__)

from ipaddressvalidation import validate_ip

def test_valid_ip():
    ip = "192.168.1.1"
    log.info("Testing valid ip: %s", ip)
    result = validate_ip(ip)
    assert result == True

def test_invalid_ip():
    ip = "256.345.345.254"
    log.info("Testing invalid ip %s",ip)
    with pytest.raises(ValueError) as error:
        validate_ip(ip) 
    log.info("Got expected error %s", error.value)

def test_incomplete_ip():
    with pytest.raises(ValueError) as error:
        validate_ip("192.168.1")
    print(error.value)

def test_above_boundary_ip():
    with pytest.raises(ValueError) as error:
        validate_ip("256.255.255.255")
    print(error.value)

def test_boundary_ip():
    result = validate_ip("255.255.255.255")
    assert result == True

def test_invalid_datatype_ip():
    with pytest.raises(TypeError) as error:
        validate_ip(12345)
    print(error.value)

def test_empty_string_ip():
    with pytest.raises(ValueError) as error:
        validate_ip("")
    print(error.value)

