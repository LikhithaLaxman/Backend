import http.client


#+36719991000
def get_device_status(mobile_number):
    conn = http.client.HTTPSConnection("network-as-code.p-eu.rapidapi.com")

    payload = f'{{"subscriptionDetail":{{"device":{{"phoneNumber":"{mobile_number}"}},"type":"org.camaraproject.device-status.v0.roaming-status"}},"subscriptionExpireTime":"2026-01-17T13:18:23.682Z","webhook":{{"notificationUrl":"https://application-server.com","notificationAuthToken":"c8974e592c2fa383d4a3960714"}}}}'

    headers = {
        'x-rapidapi-key': "a2aea3ab6dmsh3da63ce0400adcdp1a45cajsn4d1a823c6475",
        'x-rapidapi-host': "network-as-code.nokia.rapidapi.com",
        'Content-Type': "application/json"
    }

    conn.request("POST", "/device-status/v0/subscriptions", payload, headers)

    res = conn.getresponse()
    if res.status != 201:
        print("Error occurred:")
        return 0
    elif  res.status == 201:
        print("Subscription created successfully")
        return 1



# print(res.status, res.reason)
# data = res.read()
# print(data.decode("utf-8"))