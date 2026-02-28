import requests
import time
import json


def login():
    url="urlXXXXX0/api/v1/auth/login"
    payload={
        "tenant": "XXXX",
        "username": "XXXXXK",
        "password": "1",
    }
    response=requests.request("POST", url, json=payload)
    extracted=response.json()["data"]["token"]

    return extracted
login()

def account_creation():
    # get_time=time.localtime()
    # format_time=time.strftime("%Y-%-m-%d", get_time)
    url = "XXXXXXXXXXXXX/create-account/test"


    payload = "{\r\n  \"entityId\": \"TEST9\",\r\n  \"accountId\": \"TEST9\",\r\n  \"joinEntityId\": [],\r\n  \"accountServiceType\": \"C\",\r\n  \"receivedWbenForm\": true,\r\n  \"wbenFormExpiryDate\": \"2025-11-31\",\r\n  \"englishSurname\": \"*\",\r\n  \"englishLastname\": \"*\",\r\n  \"localName\": \"*\",\r\n  \"region\": \"HKG\",\r\n  \"idType\": \"1\",\r\n  \"idNumber\": \"A123456(7)\",\r\n  \"consentHkidr\": true,\r\n  \"professionalInvestorAccount\": true\r\n}"
    headers = {
        "Accept": "*/*",
        "Accept-Encoding": "gzip, deflate, br",
        "User-Agent": "EchoapiRuntime/1.1.0",
        "Connection": "keep-alive",
        "Content-Type": "application/json",
        "Authorization": f"Bearer {login()}"
    }

    convertdata=json.loads(payload)

    response = requests.request("POST", url, json=convertdata, headers=headers)

    print(response.json)
    print(response.text)

account_creation()

