# pytest -v -s "Test place order23X5.py"   (for run this script in terminal)
import requests
import pytest
import uuid
import time
import json



@pytest.mark.parametrize("price", ['636' ])
@pytest.mark.parametrize("qty", ['2' ])
@pytest.mark.parametrize("marketsession", ['1','2','3'])


#normal trade case
def ustrade(price, qty, marketsession):
    uid = uuid.uuid4().hex[:10]
    transactionid = f"trx-{uid}"
    tenant_reference_id = f"ref-{uid}"


    url = f"XXXXXX/int/v1/trade/submitOrder?account_id=XXXXXX&exchange_id=US&market_id=&order_side=BUY&stock_symbol=MA&order_term_id=DAY&order_type_id=LMT&order_price={price}&expiry_date=20261123&order_quantity={qty}&cash_amount=100000&all_or_none=false&currency=USD&is_odd_lot=false&locale=en_US&key=default&device_info=Android Device A&transaction_id={transactionid}&bcan_id=XXXXXX&tenant_reference_no={tenant_reference_id}&channel_id=MOBILE&order_session={marketsession}"


    payload = {}
    headers = {}

    response = requests.request("POST", url, headers=headers, data=payload)

    print(response.text)
    assert response.status_code ==200
    

@pytest.mark.parametrize("price", ['644'])
@pytest.mark.parametrize("qty", ['0.002'])
@pytest.mark.parametrize("marketsession", ['1','2','3'])
#fractional case
def _trade_fractional(price, qty, marketsession):
    uid = uuid.uuid4().hex[:10]
    transactionid = f"trx-{uid}"
    tenant_reference_id = f"ref-{uid}"

    url = f"XXXXXX/int/v1/trade/submitOrder?account_id=XXXXXX&exchange_id=US&market_id=&order_side=BUY&stock_symbol=MA&order_term_id=DAY&order_type_id=LMT&order_price={price}&expiry_date=20261123&order_quantity={qty}&cash_amount=100000&all_or_none=false&currency=USD&is_odd_lot=false&locale=en_US&key=default&device_info=Android Device A&transaction_id={transactionid}&bcan_id=XXXXXX&tenant_reference_no={tenant_reference_id}&channel_id=MOBILE&order_session={marketsession}"

    payload = {}
    headers = {}

    response = requests.request("POST", url, headers=headers, data=payload)
    print(response.text)
    assert response.status_code ==200
    assert response.json()["result"]["error_code"] == "NO_ERROR"


#sell order case
@pytest.mark.parametrize("price", ['690'])
@pytest.mark.parametrize("qty", ['5'])
@pytest.mark.parametrize("marketsession", ['1','2','3'])
def _trade_buy_order(price, qty, marketsession):
    uid = uuid.uuid4().hex[:10]
    transactionid = f"trx-{uid}"
    tenant_reference_id = f"ref-{uid}"

    url = f"XXXXXX/int/v1/trade/submitOrder?account_id=XXXXXX&exchange_id=US&market_id=&order_side=BUY&stock_symbol=MA&order_term_id=DAY&order_type_id=LMT&order_price={price}&expiry_date=20261123&order_quantity={qty}&cash_amount=100000&all_or_none=false&currency=USD&is_odd_lot=false&locale=en_US&key=default&device_info=Android Device A&transaction_id={transactionid}&bcan_id=XXXXXX&tenant_reference_no={tenant_reference_id}&channel_id=MOBILE&order_session={marketsession}"
    
    payload = {}
    headers = {}
    
    response = requests.request("POST", url, headers=headers, data=payload )
    print(response.text)
    assert response.status_code ==200


### testing jira temporary
@pytest.mark.parametrize("price", ['350'])
@pytest.mark.parametrize("qty", ['5'])
@pytest.mark.parametrize("marketsession", ['0','1','2','3'])
def test_trade_buy_order(price, qty, marketsession):
    uid = uuid.uuid4().hex[:10]
    transactionid = f"trx-{uid}"
    tenant_reference_id = f"ref-{uid}"

    url = f"XXXXXX/int/v1/trade/submitOrder?account_id=XXXXXX&exchange_id=US&market_id=&order_side=BUY&stock_symbol=AAPL&order_term_id=DAY&order_type_id=LMT&order_price={price}&expiry_date=20261123&order_quantity={qty}&cash_amount=100000&all_or_none=false&currency=USD&is_odd_lot=false&locale=en_US&key=default&device_info=Android Device A&transaction_id={transactionid}&bcan_id=XXXXXX&tenant_reference_no={tenant_reference_id}&channel_id=MOBILE&order_session={marketsession}"
    
    payload = {}
    headers = {}
    
    response = requests.request("POST", url, headers=headers, data=payload )
    print(response.text)
    assert response.status_code ==200



#test webhook
def _instrument_deposit_webhook():
    session=requests.Session()
    response = session.post("XXXXXX/api/v1/auth/login", json={"tenant":"tenant","username":"maker","password":"xx"})
    token = response.json()["data"]["token"]
    session.headers.update(
        {"Authorization": f"Bearer {token}",
        "content-type": "application/json"


        }
    )

    data={"isDeposit":True,"chargeDetailDtoList":[],"accountId":"XXXXXX","exchangeId":"HKEX","productCode":"00005","custodianId":"XXXXX","custodianAccountId":"XXXXXX","valueDate":"2026-10-07","internalReferenceId":None,"availableQtyStreet":"400","averagePrice":"1","isPhysicalScrip":False,"requireSi":False,"genSiBeforeAuthorize":False,"depositoryId":None,"siAccountNo":None,"siSettlementDate":None,"remarkEnUs":"1","remarkZhTw":"1","remarkZhCn":"1","narrativeEnUs":None,"narrativeZhTw":None,"narrativeZhCn":None,"isVoid":False,"waiveCharge":False,"pushNotification":True,"numberOfReuse":0}
    new_instrument_deposit=session.post('XXXXXX/api/v1/crs/account-stock-deposit', json=data)
    print(new_instrument_deposit.status_code)
    extract_task_id=new_instrument_deposit.json()['data']['taskId']
    print(extract_task_id)


    # checker approve
    session2=requests.Session()  ##new session for checker
    checkerlogin_response = session2.post("XXXXXX/api/v1/auth/login", json={"tenant":"tenant","username":"checker","password":"xx"})  ##this is checker
    token2 = checkerlogin_response.json()["data"]["token"]
    session2.headers.update(
        {"Authorization": f"Bearer {token2}",
        "content-type": "application/json"


        }
    )


    data_approve={"taskId":f'{extract_task_id}',"isConfirm":False}
    checker_response=session2.post('XXXXXX/api/v1/crs/account-stock-deposit/check', json=data_approve)
    print(checker_response.status_code)
    print(checker_response.text)


    #Loki log checking
    LOKI_URL="XXXXXX/api/datasources/proxy/uid/XXXXXXXX/loki/api/v1/query_range"
    AUTH=("admin", "xx")

    param={
        "query": '{app="bomp-bos-tenant"} |= `XXXXXX`',
        "limit": 1
    }

    time.sleep(30)  #8 cannot
    response = requests.get(LOKI_URL, params=param, auth=AUTH)
    print(response.status_code)
    print(response.json())
    log_line = response.json()["data"]["result"][0]["values"][0][1]  ## 2. Extract the log line string (e.g., "... Send {...}")
    json_str = log_line.split("Send", 1)[1]
    load_payload = json.loads(json_str)
    extractchangeInQuantity=load_payload["body"]["changeInQuantity"]
    print(extractchangeInQuantity)
    assert extractchangeInQuantity == 400
    if extractchangeInQuantity != 400:
        print("Please check: extractchangeInQuantity is not 400")