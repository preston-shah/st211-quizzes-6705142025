from unittest.mock import Mock

def test_comparison():
    mock = Mock()
    mock.fetch.return_value = "STATIC"
    assert mock.fetch() == "STATIC"
    assert mock.fetch() == "STATIC"
    assert mock.fetch() == "STATIC"


def fetch(value):
    return value.upper()

mock = Mock()
mock.fetch.side_effect = fetch
print(mock.fetch("hello"))
