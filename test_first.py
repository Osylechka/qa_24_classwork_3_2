import pytest


@pytest.mark.first
def test_first():
    value = 1+2
    print (value)
    assert value == 3

@pytest.mark.second
def test_second():
    assert len('hello') == 5

@pytest.mark.third
def test_third():
    assert 'hello' in 'hello world'