import requests
import json 

varacid="0188843-0001"

def acStatusCheck(acid):

    url = f"XXXXXXXXXXX/trade/accountStatusCheck?account_id={acid}&remarks=Test%20account%20check&key=default&locale=en_US"

    payload={}
    headers = {
    'accept': 'application/json'
    }

    response = requests.request("POST", url, headers=headers, data=payload)

    print(response.text)

    extractt=response.json()['result']['error_code']
    if extractt == 'NO_ERROR':
        print('pass')
        print(extractt)
    else: 
        print('fail')
        

acStatusCheck(varacid)




    