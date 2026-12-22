
import pytest

from converter import (
    convert_length,
    convert_weight,
    convert_temperature
)


# Length tests
def test_km_to_m():
    assert convert_length(2, "km", "m") == 2000


def test_m_to_cm():
    assert convert_length(5, "m", "cm") == 500


# Weight tests
def test_kg_to_g():
    assert convert_weight(2, "kg", "g") == 2000


def test_kg_to_lb():
    assert convert_weight(1, "kg", "lb") == pytest.approx(2.20462, rel=1e-5)


# Temperature tests
def test_celsius_to_fahrenheit():
    assert convert_temperature(100, "C", "F") == pytest.approx(212)


def test_celsius_to_kelvin():
    assert convert_temperature(0, "C", "K") == pytest.approx(273.15)


# Error handling tests
def test_invalid_length_unit():
    with pytest.raises(ValueError):
        convert_length(10, "mile", "km")


def test_below_absolute_zero():
    with pytest.raises(ValueError):
        convert_temperature(-1, "K", "C")


def test_invalid_temperature_unit():
    with pytest.raises(ValueError):
        convert_temperature(100, "C", "X")
