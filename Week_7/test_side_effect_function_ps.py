from unittest.mock import Mock
def triple(x):     
    return x * 3

def test_side_effect_function():     
    mock = Mock()
    mock.calculate.side_effect = triple
    assert mock.calculate(5) == 15
