import json

import requests

from prsmsp.abstracts.abcpanel import ABCSmsPanel
from prsmsp.factories import AuthFactory
from prsmsp.models import Response


class FarazSms(ABCSmsPanel):
    def __init__(self, api_key: str) -> None:
        """Take the auth info

        :param api_key: your farazsms api key auth
        :type api_key: str

        :rtype None
        :return: None
        """
        self.auth = AuthFactory.get("api_key")(api_key)

    def _response_parser(self, resp: requests.Response) -> Response:
        status_code = int(resp.status_code)
        try:
            real_response = json.loads(resp.text)
        except Exception:
            real_response = resp.text

        return Response(status_code, real_response)

    def send_sms(self, receptor: str, message: str, originator: str) -> Response:
        """send sms with farazsms sms panel

        :param receptor: reciver of your message
        :type receptor: str

        :param message: the message you want to send
        :type message: str

        :param originator: the sender line number
        :type originator: str

        :rtype Response
        :return: The requests response
        """

        url = "https://api.iranpayamak.com/ws/v1/sms/simple"

        data = {
            "text": message,
            "recipients": [receptor],
            "line_number": originator,
            "number_format": "english",
        }

        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
            "Api-Key": self.auth.api_key,
        }

        resp = requests.post(url, headers=headers, json=data)

        return self._response_parser(resp)
