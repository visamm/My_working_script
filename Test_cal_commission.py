import pytest
import requests


@pytest.fixture
def fixedurl():
    return 'XXXXXXXX/api/v1/crs/commission-plan-condition'  

@pytest.fixture(scope="session")
def get_login():
    session=requests.Session()
    response = session.post("XXXXXXXX/api/v1/auth/login", json={"tenant":"XXXX","username":"XXXXX","password":"XXXX"})
    token = response.json()["data"]["token"]
    session.headers.update(
            {"Authorization": f"Bearer {token}",
            "content-type": "application/json"
    
    
            }
        )
    return session

                         
def test_BF(fixedurl, get_login):

    data={"nameEnUs":"TESTJIING","nameZhTw":"TESTJIING","nameZhCn":"TESTJIING","commissionPlanPK":{"tenant":"XXXX","commissionPlanId":"TESTJIING"},"images":[],"commissionPlan":{"commissionPlanNameEnUs":"TESTJIING","commissionPlanNameZhTw":"TESTJIING","commissionPlanNameZhCn":"TESTJIING"},"tenant":"XXXX","commissionPlanId":"TESTJIING","commissionRuleBasedOn":"BF","commissionPlanConditionRuleSet":[{"fromValue":0,"commissionRate":None,"commissionFixAmount":None,"minCommissionAmount":None,"maxCommissionAmount":None,"commissionBaseOn":"BF"}],"exchangeId":"HKEX","productCode":"00037","productType":None,"productSubType":None,"ccy":None,"orderSide":"B","orderType":"3","channel":"5","isOddLot":False,"gcMaxPercentage":None,"commissionConditionId":None}


    response = get_login.post(url=fixedurl, json=data)

    #response = requests.request("POST", url=fixedurl, json=data)
    print(response.text)
    print(response.status_code)
    assert response.status_code == 200


@pytest.mark.parametrize(["baseon", "expected"],
                         [
                            ("BGC", "00013"), 
                            ("BFIGC", "00014"),
                            ("BSSGC", "00016")
                         ]
                         )


def test_baseon_BCG(baseon, expected, fixedurl, get_login):
    
    data={"nameEnUs":"TESTJIING","nameZhTw":"TESTJIING","nameZhCn":"TESTJIING","commissionPlanPK":{"tenant":"XXXX","commissionPlanId":"TESTJIING"},"images":[],"commissionPlan":{"commissionPlanNameEnUs":"TESTJIING","commissionPlanNameZhTw":"TESTJIING","commissionPlanNameZhCn":"TESTJIING"},"tenant":"XXXX","commissionPlanId":"TESTJIING","commissionRuleBasedOn":baseon,"commissionPlanConditionRuleSet":[{"fromValue":0,"commissionRate":None,"commissionFixAmount":"2","minCommissionAmount":"1","maxCommissionAmount":"300","commissionBaseOn":baseon}],"exchangeId":"HKEX","productCode": expected,"productType":None,"productSubType":None,"ccy":None,"orderSide":"B","orderType":"3","channel":"5","isOddLot":False,"commissionConditionId":None}

    response = get_login.post(url=fixedurl, json=data)
    print(response.text)
    print(response.status_code)
    

#commissionRate 0.5
    


@pytest.mark.parametrize(["baseonuse_amount", "expected"],
                         [("BQ", "00022"),
                         ("BFIQ", "00023"),
                         ("BSSQ", "00025")

                         ]
                         )
def test_baseonBQ(baseonuse_amount, expected, fixedurl, get_login):

    data={"nameEnUs":"TESTJIING","nameZhTw":"TESTJIING","nameZhCn":"TESTJIING","commissionPlanPK":{"tenant":"XXXX","commissionPlanId":"TESTJIING"},"images":[],"commissionPlan":{"commissionPlanNameEnUs":"TESTJIING","commissionPlanNameZhTw":"TESTJIING","commissionPlanNameZhCn":"TESTJIING"},"tenant":"XXXX","commissionPlanId":"TESTJIING","commissionRuleBasedOn":baseonuse_amount,"commissionPlanConditionRuleSet":[{"fromValue":0,"commissionRate":None,"commissionFixAmount":"2","minCommissionAmount":"10","maxCommissionAmount":"3000","commissionBaseOn":baseonuse_amount}],"exchangeId":"HKEX","productCode":expected,"productType":None,"productSubType":None,"ccy":None,"orderSide":"B","orderType":"3","channel":"5","isOddLot":False,"gcMaxPercentage":None,"commissionConditionId":None}

    response = get_login.post(url=fixedurl, json=data)
    print(response.text)
    print(response.status_code)

#"commissionRate":"100"