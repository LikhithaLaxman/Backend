import http.client

def sim_swap_check(mobile_number):
    conn = http.client.HTTPSConnection("network-as-code.p-eu.rapidapi.com")

    payload = "{\"phoneNumber\":\""+mobile_number+"\",\"maxAge\":240}"

    headers = {
        'x-rapidapi-key': "a2aea3ab6dmsh3da63ce0400adcdp1a45cajsn4d1a823c6475",
        'x-rapidapi-host': "network-as-code.nokia.rapidapi.com",
        'Content-Type': "application/json"
    }

    conn.request("POST", "/passthrough/camara/v1/sim-swap/sim-swap/v0/check", payload, headers)

    res = conn.getresponse()
    data = res.read()

    print(data.decode("utf-8"))
    print(res.status, res.reason)
    
    if res.status != 200:
        print("Error occurred:")
        return 0
    elif  res.status == 200:
        print("Sim swappped status retrieved successfully")
        return 1



