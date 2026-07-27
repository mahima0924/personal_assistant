import requests


user_message = "What is the current price of Bitcoin?"
request_message = {"message": user_message}

url = "http://localhost:5678/webhook-test/56591d8b-3097-410d-b819-ed3fc449623b"

response = requests.post(url, json=request_message)

print(response.status_code)


print(repr(response.text))