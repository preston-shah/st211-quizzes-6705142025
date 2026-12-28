import pytest

@pytest.mark.xfail(reason="Know bug #123, fix pending")
def test_known_broken_feature():
    assert 1 == 2

@pytest.mark.xfail(reason="Might pass sometime")
def test_actually_works_now():
    assert 1 == 1
    