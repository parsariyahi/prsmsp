FarazSms
========
FarazSms is a modern sms provider with stable services. they have good documentation and nice admin panel.
Faraz SMS operates its own web service at ``https://api.iranpayamak.com``.
`Their Site <https://farazsms.com/>`_
`Web service docs <https://docs.farazsms.com>`_

Send Sms
********
sending sms with FarazSms. ``originator`` is the sender line number.
The request is sent as JSON to ``/ws/v1/sms/simple`` with an ``Api-Key`` header.

.. code-block:: python
   :caption: send sms with FarazSms
   
   from prsmsp.panels import FarazSms
   
   api_key = "your api key"
   panel = FarazSms(api_key)

   receptor = "sms reciver"
   message = "sms message"
   originator = "sender line number"
   resp = panel.send_sms(receptor, message, originator)

   print(resp.status_code)
