from unittest.mock import patch
from data_utils_ps import report_name

@patch("data_utils_ps.get_year")
def test_report_name(mock_get_year):
    mock_get_year.return_value = 2030

    assert report_name() == "Report-2030"