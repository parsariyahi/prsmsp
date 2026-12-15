import json
import unittest
from unittest.mock import MagicMock, patch

from prsmsp.models import Response
from prsmsp.panels import FarazSms


class TestFarazSms(unittest.TestCase):
    @patch("prsmsp.panels.farazsms.requests.post")
    def test_send_sms(self, post):
        with open("./config.json") as file:
            farazsms_config = json.load(file)["farazsms"]

        mock_resp = MagicMock()
        mock_resp.status_code = 200
        mock_resp.text = json.dumps({"status": "success", "data": 1})
        post.return_value = mock_resp

        panel = FarazSms(farazsms_config["api_key"])
        panel_resp = panel.send_sms(
            "09120000000", "some", farazsms_config["originator"]
        )

        self.assertEqual(Response(200, dict()), panel_resp)
        self.assertEqual(panel_resp.get_real_resp()["status"], "success")
        post.assert_called_once_with(
            "https://api.iranpayamak.com/ws/v1/sms/simple",
            headers={
                "Accept": "application/json",
                "Content-Type": "application/json",
                "Api-Key": farazsms_config["api_key"],
            },
            json={
                "text": "some",
                "recipients": ["09120000000"],
                "line_number": farazsms_config["originator"],
                "number_format": "english",
            },
        )

    @patch("prsmsp.panels.farazsms.requests.post")
    def test_send_sms_non_json_response(self, post):
        with open("./config.json") as file:
            farazsms_config = json.load(file)["farazsms"]

        mock_resp = MagicMock()
        mock_resp.status_code = 502
        mock_resp.text = "bad gateway"
        post.return_value = mock_resp

        panel = FarazSms(farazsms_config["api_key"])
        panel_resp = panel.send_sms(
            "09120000000", "some", farazsms_config["originator"]
        )

        self.assertEqual(502, panel_resp.status_code)
        self.assertEqual("bad gateway", panel_resp.get_real_resp())


if __name__ == "__main__":
    unittest.main()
