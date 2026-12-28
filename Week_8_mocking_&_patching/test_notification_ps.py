from unittest.mock import patch
from notification_ps import notify_user

def test_notify_user_without_sending_email():
    with patch('notification_ps.send_email') as mock_send:
        mock_send.return_value = True

        result = notify_user("student@siam.ac.th")
    assert result == "Notified student@siam.ac.th"