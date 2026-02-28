from playwright.sync_api import sync_playwright
import time
import re
from playwright.sync_api import expect


with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.set_viewport_size({"width": 1920, "height": 1080})
   
    page.goto("XXXXXXXXXXXXXXXXXXX")
    page.screenshot(path="example.png")
    page.locator("#username").click()
    page.locator("#username").fill("tsnap2")    #tsnap2  mainly use   (not use tbs2)
    page.locator("#password").click()
    page.locator("#password").fill("XXXX")   # mainly use
    page.get_by_role("button", name="LOGIN").click()
    page.wait_for_timeout(5000)  #new add
    # page.get_by_role("button", name="Transaction").click()
    page.locator("xpath=/html/body/div[2]/div[3]/div/div[2]/button").click()  #new add   (quote )
    def header():   
        check1=page.get_by_role("button", name="Market Information").inner_text()
        print(check1)
        expect1="Market Information"
        assert check1 == expect1, f"Check+{expect1}"

        check2=page.get_by_role("button", name="Transaction").inner_text()   
        print(check2)
        expect2="Transaction"
        assert check2 == expect2, f"Check+{expect2}"

        check3=page.get_by_role("button", name="Research").inner_text()
        print(check3)
        expect3="Research"
        assert check3 == expect3, f"Check+{expect3}"

        check4=page.get_by_role("button", name="My Setting").inner_text()
        print(check4)
        expect4="My Setting"
        assert check4 == expect4, f"Check+{expect4}"

        check5=page.get_by_role("button", name="E-Service").inner_text()
        print(check5)
        expect5="E-Service"
        assert check5 == expect5, f"Check+{expect5}"

        # check6=page.get_by_role("button", name="SNAPSHOT").inner_text()
        # print(check6)
        # expect6="SNAPSHOT"
        # assert check6 == expect6, f"Check+{expect6}"

    header()

    def app_sidebar():
        asb1=page.get_by_text("Choose A/C").inner_text()
        print(asb1)
        expectasb1="Choose A/C"
        assert asb1 == expectasb1, f"Check+{expectasb1}"

        exlist1=["/html/body/div/nav/div[2]/div/div/div[1]/div/button[1]",   #Balances button 
              "/html/body/div/nav/div[2]/div/div/div[1]/div/button[2]",
              "/html/body/div/nav/div[2]/div/div/div[1]/div/button[3]"

        ]

        for i in exlist1:
            for i in range(0,3):
                asb2=page.locator(f"xpath={exlist1[i]}").inner_text() 
                print(asb2)
                checklist1=[]
                checklist1.append(asb2)
                print(checklist1)
                expectasb2=['Balances']
                expectasb3=['Portfolio']
                expectasb4=['Orders']
                if expectasb2==checklist1:
                    print('true')
                else:
                    print('false')
                if expectasb3==checklist1:
                    print('true')
                else:
                    print("false")
                if expectasb4==checklist1:
                    print('true')        
                else:
                    print('false')
            break

        asb3=page.get_by_text("Consolidated HKD(Exclude CNY)").first.inner_text()   #Consolidated HKD(Exclude CNY)
        print(asb3)
        expectasb5="Consolidated HKD(Exclude CNY)"
        assert asb3 == expectasb5, f"Check+{expectasb5}"

        asb4=page.get_by_text("HKD").nth(2).inner_text()
        print(asb4)
        expectasb6="HKD"
        assert asb4 == expectasb6, f"Check+{expectasb6}"

        asb5=page.get_by_text("HKD").nth(1).inner_text()
        print(asb5)
        expectasb7="HKD"
        assert asb5 == expectasb7, f"Check+{expectasb7}"

        asb6=page.get_by_text("Ledger Balance").inner_text()
        print(asb6)
        expectasb8="Ledger Balance"
        assert asb6 == expectasb8, f"Check+{expectasb8}"

        asb7=page.get_by_text("Available Cash Balance").inner_text()
        print(asb7)
        expectasb9="Available Cash Balance"
        assert asb7 == expectasb9, f"Check+{expectasb9}"

        page.locator("xpath=/html/body/div/nav/div[2]/div/div/div[2]/div/article[1]/div/div/div").click()  #change dropdown item
        page.wait_for_timeout(10000)
        # time.sleep(3)
        page.get_by_role("option", name="HKD", exact=True).click()     #    old: xpath=//*[@id=":r2n:\"]/li[2]
        ##\:r2n\: > li:nth-child(2)
        # full xpath /html/body/div[2]/div[3]/ul/li[2]

        page.wait_for_timeout(10000)
        # time.sleep(3)
        asb8=page.get_by_text("HKD").nth(1).inner_text ()
        print(asb8)
        expectasb10="HKD"
        assert asb8 == expectasb10, f"Check+{expectasb10}"

        asb9=page.get_by_text("HKD").nth(2).inner_text()
        print(asb9)
        expectasb11="HKD"
        assert asb9 == expectasb11, f"Check+{expectasb11}"

        asb10=page.get_by_text("HKD").nth(0).inner_text()
        print(asb10)
        expectasb12="HKD"
        assert asb10 == expectasb12, f"Check+{expectasb12}"

        asb11=page.get_by_text("Ledger Balance").inner_text()
        print(asb11)
        expectasb13="Ledger Balance"
        assert asb11 == expectasb13, f"Check+{expectasb13}"

        asb12=page.get_by_text("Available Cash Balance").inner_text()
        print(asb12)
        expectasb14="Available Cash Balance"
        assert asb12 == expectasb14, f"Check+{expectasb14}"

        page.locator("xpath=/html/body/div/nav/div[2]/div/div/div[2]/div/article[1]/div/div/div").click()  #USD
        page.get_by_role("option", name="USD", exact=True).click()   #old:   page.locator('xpath=//*[@id=":r2n:"]/li[3]').click()
        asb13=page.get_by_text("USD").nth(1).inner_text()
        print(asb13)
        expectasb15="USD"
        assert asb13 == expectasb15, f"Check+{expectasb15}"

        asb14=page.get_by_text("USD").nth(2).inner_text()
        print(asb14)
        expectasb16="USD"
        assert asb14 == expectasb16, f"Check+{expectasb16}"

        asb15=page.get_by_text("USD").nth(0).inner_text()
        print(asb15)
        expectasb17="USD"
        assert asb15 == expectasb17, f"Check+{expectasb17}"

        asb16=page.get_by_text("Ledger Balance").inner_text()
        print(asb16)
        expectasb18="Ledger Balance"
        assert asb16 == expectasb18, f"Check+{expectasb18}"

        asb17=page.get_by_text("Available Cash Balance").inner_text()
        print(asb17)
        expectasb19="Available Cash Balance"
        assert asb17 == expectasb19, f"Check+{expectasb19}"

        page.locator("xpath=/html/body/div/nav/div[2]/div/div/div[2]/div/article[1]/div/div/div").click()  #CNY
        page.get_by_role("option", name="CNY", exact=True).click()   #old: page.locator('xpath=//*[@id=":r2n:"]/li[4]').click()
        asb18=page.get_by_text("CNY").nth(1).inner_text()
        print(asb18)
        expectasb20="CNY"
        assert asb18 == expectasb20, f"Check+{expectasb20}"

        asb19=page.get_by_text("CNY").nth(2).inner_text() 
        print(asb19)
        expectasb21="CNY"
        assert asb19 == expectasb21, f'Check+{expectasb21}'

        asb20=page.get_by_text("CNY").nth(0).inner_text()
        print(asb20)
        expectasb22="CNY"
        assert asb20 == expectasb22, f'Check+{expectasb22}'

        asb21=page.get_by_text("Ledger Balance").inner_text()
        print(asb21)
        expectasb23="Ledger Balance"
        assert asb21 == expectasb23, f'Check+{expectasb23}'

        asb22=page.get_by_text("Available Cash Balance").inner_text()
        print(asb22)
        expectasb24="Available Cash Balance"
        assert asb22 == expectasb24, f'Check+{expectasb24}'

        asb23=page.get_by_text("Chong Hing Bank balance is NOT included.").inner_text()
        print(asb23)
        expectasb25="Chong Hing Bank balance is NOT included."
        assert asb23 == expectasb25, f'Check+{expectasb25}'

        asb24=page.get_by_text('More Details').inner_text()    
        print(asb24)
        expectasb26="More Details"
        assert asb24 == expectasb26, f'Check+{expectasb26}' 

        asb25=page.locator("xpath=/html/body/div/nav/div[2]/div/div/div[2]/div/p").inner_text()  #last update time
        print(asb25)
        checklist2=[]
        checklist2.append(asb25)
        print(checklist2)
        if checklist2 !=[]:
            print('true')
        else:
            print('false')

        asb26=page.get_by_text('Stock Trading').inner_text()
        print(asb26)
        expectasb27='Stock Trading'
        assert asb26 == expectasb27, f'Check+{expectasb27}'

        asb27=page.get_by_text('Board Lot').inner_text()
        print(asb27)
        expectasb28='Board Lot'
        assert asb27 == expectasb28, f'Check+{expectasb28}'

        asb28=page.get_by_text('Odd Lot').inner_text()
        print(asb28)
        expectasb29='Odd Lot'
        assert asb28 == expectasb29, f'Check+{expectasb29}'

        asb29=page.get_by_text('Hong Kong Stock Market').inner_text()   #Hong Kong Stock Market
        print(asb29)
        expectasb30='Hong Kong Stock Market'
        assert asb29 == expectasb30, f'Check+{expectasb30}'

        asb30=page.locator("xpath=/html/body/div/nav/div[2]/div/div/div[3]/div[2]/article/div[1]/div[1]/div").inner_text()
        print(asb30)
        expectasb31='Hong Kong'
        assert asb30 == expectasb31, f'Check+{expectasb31}'

        page.locator("xpath=/html/body/div/nav/div[2]/div/div/div[3]/div[2]/article/div[1]/div[1]/div").click()  #A share
        page.locator("#\:rk\: > li:nth-child(2)").click()
        asb31=page.get_by_text('Shanghai A-share Market').inner_text()
        print(asb31)
        expectasb32='Shanghai A-share Market'
        assert asb31==expectasb32, f'Check+{expectasb32}'

        asb32=page.locator("xpath=/html/body/div/nav/div[2]/div/div/div[3]/div[2]/article/div[1]/div[1]/div").inner_text() #A share dropdown
        print(asb32)
        expectasb33='Shanghai-A'
        assert asb32==expectasb33, f'Check+{expectasb33}'

        page.locator("xpath=/html/body/div/nav/div[2]/div/div/div[3]/div[2]/article/div[1]/div[1]/div").click()
        page.locator("#\:rk\: > li:nth-child(3)").click()
        asb33=page.get_by_text('Shenzhen A-share Market').inner_text()
        print(asb33)
        expectasb34='Shenzhen A-share Market'
        assert asb33==expectasb34, f'Check+{expectasb34}'

        asb34=page.locator("xpath=/html/body/div/nav/div[2]/div/div/div[3]/div[2]/article/div[1]/div[1]/div").inner_text()  #Shenzhen A-share Market dropdown
        print(asb34)
        expectasb35='Shenzhen-A'
        assert asb34==expectasb35, f'Check+{expectasb35}'

        asb35=page.get_by_text('Order Price').inner_text()
        print(asb35)
        expectasb36='Order Price'
        assert asb35==expectasb36, f'Check+{expectasb36}'

        asb36=page.get_by_text('Order Quantity').inner_text()
        print(asb36)
        expectasb37='Order Quantity'
        assert asb36==expectasb37, f'Check+{expectasb37}'

        # /html/body/div[2]/div[3]/ul/li[1]
        page.locator("xpath=/html/body/div/nav/div[2]/div/div/div[3]/div[2]/article/div[1]/div[1]/div").click()
        page.locator("#\:rk\: > li:nth-child(1)").click()
        page.locator("xpath=/html/body/div/nav/div[2]/div/div/div[3]/div[2]/article/div[1]/div[4]/div/div").click()

        page.locator("xpath=/html/body/div[2]/div[3]/ul/li[1]").click()
        asb37=page.locator("xpath=/html/body/div/nav/div[2]/div/div/div[3]/div[2]/article/div[1]/div[4]/div/div").inner_text()
        print(asb37)
        expectasb38="Auction Limit"
        # assert asb37==expectasb38, f'Check+{expectasb38}'

        page.locator("xpath=/html/body/div/nav/div[2]/div/div/div[3]/div[2]/article/div[1]/div[4]/div/div").click()
        page.locator("xpath=/html/body/div[2]/div[3]/ul/li[2]").click()
        asb38=page.locator("xpath=/html/body/div/nav/div[2]/div/div/div[3]/div[2]/article/div[1]/div[4]/div/div").inner_text()
        print(asb38)
        expectasb39='Enhanced Limit'
        # assert asb38==expectasb39, f'Check+{expectasb39}'

        page.locator("xpath=/html/body/div/nav/div[2]/div/div/div[3]/div[2]/article/div[1]/div[4]/div/div").click()
        page.locator("xpath=/html/body/div[2]/div[3]/ul/li[3]").click()        
        asb39=page.locator("xpath=/html/body/div/nav/div[2]/div/div/div[3]/div[2]/article/div[1]/div[4]/div/div").inner_text()
        print(asb39)
        expectasb40='Limit Order'
        # assert asb39==expectasb40, f'Check+{expectasb40}'

        page.locator("xpath=/html/body/div/nav/div[2]/div/div/div[3]/div[2]/article/div[1]/div[5]/div/div").click()
        for i in range(1,4):
            page.locator(f"#\:rp\: > li:nth-child({i})").click()
            x=page.locator("xpath=/html/body/div/nav/div[2]/div/div/div[3]/div[2]/article/div[1]/div[5]/div/div").inner_text() #get dropdown text
            print(x)

            page.locator("xpath=/html/body/div/nav/div[2]/div/div/div[3]/div[2]/article/div[1]/div[5]/div/div").click() #click dropdown again

            exlist2=[]
            exlist2.append(x)
            expectasb41=['Buy/Sell']
            expectasb42=['Buy']
            expectasb43=['Sell']
            print(exlist2)
            if expectasb41==exlist2:
                print('ture') 
            else:
                print('false')
            if expectasb42==exlist2:
                print('ture') 
            else:
                print('false')
            if expectasb43==exlist2:
                print('ture') 
            else:
                print('false')

        page.locator("xpath=/html/body/div[2]/div[3]/ul/li[3]").click()  #new add
        time.sleep(1)

        # asb40=page.locator("xpath=/html/body/div/nav/div[2]/div/div/div[3]/div[2]/article/div[1]/div[6]/div/input").inner_text()
        # print(asb40)
        # expectasb44='Settlement Currency'
        # if asb40==expectasb44:
        #     print('true')
        # else:
        #     print('false')

        # asb41=page.get_by_text('Sell').nth(1).inner_text()
        # print(asb41)

        # body > div > nav > div.MuiBox-root.css-1skjmz4 > p
        # /html/body/div/nav/div[2]/div/div/div[1]/div/button[1]
        # /html/body/div/nav/div[2]/div/div/div[1]/div/button[2]

    app_sidebar()    

    def Market_Information_Quote():
        stockcode="00001"
        x=page.locator("xpath=/html/body/div/main/section/div/div[1]/div[2]/div/input").type(str(stockcode))
        page.press("body", key="Enter")

        #    MIQ1=page.locator("xpath=/html/body/div/main/section/div/article[1]/li[1]/div/span/p").inner_text()
        #    print(MIQ1)
        MIQ1 = page.locator("xpath=/html/body/div/main/section/div/article[1]/li[1]/div/span/p") .inner_text()
        print(MIQ1)

        MIQ2 = page.locator("xpath=/html/body/div/main/section/div/article[1]/li[2]/div/span").inner_text()
        print(MIQ2)

        MIQ3 = page.locator("xpath=/html/body/div/main/section/div/article[1]/li[3]/div/span").inner_text()
        print(MIQ3)

        #    page.locator("xpath=/html/body/div/main/section/div/div[2]/div/button[2]").click()  #new add  POS/CAS button
        # MIQ3_1=page.get_by_text('Pre-Opening Session (POS)').inner_text() not check

        #    MIQ3_2=page.get_by_text('Ref. Price').inner_text()
        #    MIQ3_3=page.locator("xpath=/html/body/div/main/section/div/div[2]/article/li[2]/div/span").text_content()   #Ask Lower Price
        # #    MIQ3_4=page.get_by_text('Ask Upper Price').inner_text()
        # #    MIQ3_5=page.get_by_text('Bid Lower Price').inner_text()
        # #    MIQ3_6=page.get_by_text('Bid Upper Price').inner_text()
        # #    MIQ3_7=page.get_by_text('IEP').inner_text()
        # #    MIQ3_8=page.get_by_text('IEV').inner_text()
        # #    MIQ3_9=page.get_by_text('Imbalance Direction').inner_text()
        # #    MIQ3_10=page.get_by_text('Imbalance Quantity').inner_text()
        #    exlist3=[]
        #   # exlist3.append(MIQ3_1)  not check
        #    exlist3.append(MIQ3_2)
        #    exlist3.append(MIQ3_3)
        # #    exlist3.append(MIQ3_4)
        # #    exlist3.append(MIQ3_5)
        # #    exlist3.append(MIQ3_6)
        # #    exlist3.append(MIQ3_7)
        # #    exlist3.append(MIQ3_8)
        # #    exlist3.append(MIQ3_9)
        # #    exlist3.append(MIQ3_10)
        #    print(exlist3)    #new add

        #    page.locator("xpath=/html/body/div/main/section/div/div[2]/div/button[3]").click()   #VCM button
        #    MIQ3_11 = page.get_by_text('Previous VCM Triggered').inner_text()
        #    MIQ3_12 = page.get_by_text('Start Time').nth(0).inner_text()
        #    MIQ3_13 = page.get_by_text('End Time').nth(0).inner_text()
        #    MIQ3_14 = page.get_by_text('Ref. Upper Price').nth(0).inner_text()
        #    MIQ3_15 = page.get_by_text('Ref. Lower Price').nth(0).inner_text()
        #    MIQ3_16 = page.get_by_text('Ref. Price').nth(0).inner_text()
        #    exlist4 = []
        #    exlist4.append(MIQ3_11)
        #    exlist4.append(MIQ3_12)
        #    exlist4.append(MIQ3_13)
        #    exlist4.append(MIQ3_14)
        #    exlist4.append(MIQ3_15)
        #    exlist4.append(MIQ3_16)
        #    print(exlist4)

        #    MIQ3_17 = page.get_by_text('Volatility Control Mechanism (VCM)').inner_text()
        #    MIQ3_18 = page.get_by_text('Start Time').nth(1).inner_text()
        #    MIQ3_19 = page.get_by_text('End Time').nth(1).inner_text()
        #    MIQ3_20 = page.get_by_text('Ref. Upper Price').nth(1).inner_text()
        #    MIQ3_21 = page.get_by_text('Ref. Lower Price').nth(1).inner_text()
        #    MIQ3_22 = page.get_by_text('Ref. Price').nth(1).inner_text()
        #    exlist5 = []
        #    exlist5.append(MIQ3_17)
        #    exlist5.append(MIQ3_18)
        #    exlist5.append(MIQ3_19)
        #    exlist5.append(MIQ3_20)
        #    exlist5.append(MIQ3_21)
        #    exlist5.append(MIQ3_22)
        #    print(exlist5)

        #    page.locator("xpath=/html/body/div/main/section/div/div[2]/div/button[1]").click()  #back to Broker Queue button
        MIQ4=page.get_by_text('High').nth(0).inner_text()
        print(MIQ4)
        #    MIQ4=page.locator("xpath=/html/body/div/main/section/div/article[1]/li[4]/div/span").nth(1).inner_text()
        #    print(MIQ4)

        MIQ5=page.locator("xpath=/html/body/div/main/section/div/article[1]/li[5]/div/span").inner_text()
        print(MIQ5)

        MIQ6=page.get_by_text('Low').nth(0).inner_text()
        print(MIQ6)

        MIQ7=page.get_by_text('Open').inner_text() 
        print(MIQ7)

        MIQ8=page.get_by_text('Pv Close').inner_text()
        print(MIQ8)

        MIQ9=page.get_by_text('T/O').nth(1).inner_text()
        print(MIQ9)

        MIQ10=page.get_by_text('Volume').inner_text()      
        print(MIQ10) 

        MIQ11 = page.get_by_text('Bid').nth(0).inner_text()
        print(MIQ11)

        MIQ12 = page.get_by_text("Ask").nth(0).inner_text()
        print(MIQ12)

        MIQ13 = page.get_by_text("Change $").inner_text()
        print(MIQ13)

        MIQ14 = page.get_by_text("Change %").inner_text()
        print(MIQ14)

        MIQ15 = page.get_by_text("Fluct %").inner_text()
        print(MIQ15)

        MIQ16 = page.get_by_text("Lot Size").inner_text()
        print(MIQ16)

        MIQ7 = page.get_by_text('P/E').inner_text()
        print(MIQ7)

        MIQ8 = page.get_by_text('Yield %').inner_text()
        print(MIQ8)

        MIQ9 = page.get_by_text('52W High').inner_text()
        print(MIQ9)

        MIQ10 = page.get_by_text('52W Low').inner_text()
        print(MIQ10)

        MIQ11 = page.get_by_text('MA 10').inner_text()
        print(MIQ11)

        MIQ12 = page.get_by_text('RSI 9').inner_text()
        print(MIQ12)

        MIQ13 = page.get_by_text('Delay').inner_text()
        print(MIQ13)

        MIQ14 = page.get_by_text('Last Updated').nth(1).inner_text()
        print(MIQ14)

        MIQ15 = page.get_by_text('Bid').nth(1).inner_text()
        print(MIQ15)

        MIQ16 = page.get_by_text('Ask').nth(1).inner_text()
        print(MIQ16)

        MIQ17 = page.get_by_text('Time').inner_text()
        print(MIQ17)

        MIQ18 = page.get_by_text('Buy/Sell').inner_text()
        print(MIQ18)

        MIQ19 = page.get_by_text('Filled Qty').inner_text()
        print(MIQ19)

        MIQ20 = page.get_by_text('Price').nth(2).inner_text()
        print(MIQ20)

        MIQ21 = page.get_by_text('Broker Queue').inner_text()
        print(MIQ21)

        MIQ22 = page.get_by_text('POS/CAS').inner_text()
        print(MIQ22)

        MIQ23 = page.get_by_text('VCM').inner_text()
        print(MIQ23)

        MIQ24 = page.get_by_text('Announce').inner_text()
        print(MIQ24)

        MIQ25 = page.get_by_text('Bid').nth(2).inner_text()
        print(MIQ25)

        MIQ26 = page.get_by_text('Ask').nth(2).inner_text()
        print(MIQ26)

        MIQ27 = page.get_by_text('1 Mins').inner_text()
        print(MIQ27)

        MIQ28 = page.get_by_text('1D').nth(0).inner_text()
        print(MIQ28)

        MIQ29 = page.locator('xpath=/html/body/div/main/section/div/div[3]/div/div/button[3]').inner_text()   #1M
        print(MIQ29)

        MIQ30 = page.locator('xpath=/html/body/div/main/section/div/div[3]/div/div/button[4]').inner_text()      #6M
        print(MIQ30)

        MIQ31 = page.locator("xpath=/html/body/div/main/section/div/div[3]/div/div/button[5]").inner_text()  #1Y
        print(MIQ31)

        MIQ32 = page.locator("xpath=/html/body/div/main/section/div/div[1]/article/div[1]/div").inner_text()
        print(MIQ32)

        MIQ33 = page.get_by_text('Hong Kong Stock').nth(1).inner_text()
        print(MIQ33)

        MIQ34 = page.get_by_text('A-Share').inner_text()
        print(MIQ34)
        expectedMIQ34='A-Share'
        assert MIQ34==expectedMIQ34, f'Check+{expectedMIQ34}'

        MIQ35 = page.get_by_text('Hong Kong Stock').nth(0).inner_text()
        print(MIQ35)
        page.locator("xpath=/html/body/div/main/section/div/div[1]/div[1]/div").click()
        page.locator("xpath=/html/body/div[2]/div[3]/ul/li[2]").click()
        MIQ36=page.get_by_text('Shanghai A-Share').nth(1).inner_text() 
        print(MIQ36)
        page.locator("xpath=/html/body/div/main/section/div/div[1]/div[1]/div").click()
        page.locator("xpath=/html/body/div[2]/div[3]/ul/li[3]").click()
        MIQ37=page.get_by_text('Shenzhen A-Share').nth(1).inner_text()
        print(MIQ37)

    Market_Information_Quote()

    page.locator("xpath=/html/body/div/header[1]/div[1]/div[1]/button[1]").hover()
    page.get_by_text('Corporate Info.').click()
    time.sleep(1)
    def Corporate_Info():
        # CI1=page.locator('xpath=//*[@id="infoportal"]/div[1]/div[1]/div[1]/span[1]').inner_text()
        # print(CI1)
        # expectCI1='Stock Code'
        # assert CI1==expectCI1, f'Check+{expectCI1}'

        # CI2=page.get_by_text('Chairman').inner_text()

        CI1=page.frame_locator("iframe").get_by_text("Chairman", exact=True).inner_text()   #get_by_role("span", "Chairman").nth(1).inner_text()
        print(CI1)
        expectedCI1='Chairman'
        assert CI1==expectedCI1, f'Check+{expectedCI1}'

        CI2=page.frame_locator("iframe").get_by_text("Directors", exact=True).inner_text()          #cannot conduct assert 
        print(CI2)
        expectedCI2='Directors'
        assert CI2==expectedCI2, f'Check+{expectedCI2}'

        CI3=page.frame_locator("iframe").get_by_text("Principal Bankers", exact=True).inner_text()
        print(CI3)
        expectedCI3='Principal Bankers'
        assert CI3==expectedCI3, f'Check+{expectedCI3}'

        CI4=page.frame_locator("iframe").get_by_text("Secretary", exact=True).inner_text()
        print(CI4)
        expectedCI4='Secretary'
        assert CI4==expectedCI4, f'Check+{expectedCI4}'

        CI5=page.frame_locator("iframe").get_by_text("Address", exact=True).inner_text()
        print(CI5)
        expectedCI5='Address'
        assert CI5==expectedCI5, f'Check+{expectedCI5}'

        CI6=page.frame_locator("iframe").get_by_text("Telephone", exact=True).inner_text()
        print(CI6)
        expectedCI6='Telephone'
        assert CI6==expectedCI6, f'Check+{expectedCI6}'

        CI7=page.frame_locator("iframe").get_by_text("Fax", exact=True).inner_text()
        print(CI7)
        expectedCI7='Fax'
        assert CI7==expectedCI7, f'Check+{expectedCI7}'

        CI8=page.frame_locator("iframe").get_by_text("Homepage", exact=True).inner_text()
        print(CI8)
        expectedCI8='Homepage'
        assert CI8==expectedCI8, f'Check+{expectedCI8}'

        CI9=page.frame_locator("iframe").get_by_text("Issued Shares", exact=True).inner_text() 
        print(CI9)   
        expectedCI9='Issued Shares'
        assert CI9==expectedCI9, f'Check+{expectedCI9}'

        CI10=page.frame_locator("iframe").get_by_text("MktCap (m)", exact=True).inner_text()    
        print(CI10)
        expectedCI10='MktCap (m)'
        assert CI10==expectedCI10, f'Check+{expectedCI10}'

        CI11=page.frame_locator("iframe").get_by_text("Nature", exact=True).inner_text()    
        print(CI11)
        expectedCI11='Nature'
        assert CI11==expectedCI11, f'Check+{expectedCI11}'

        CI12=page.frame_locator("iframe").get_by_text("Prospect", exact=True).inner_text()   
        print(CI12)
        expectedCI12='Prospect'
        assert CI12==expectedCI12, f'Check+{expectedCI12}'

        CI13=page.frame_locator("iframe").get_by_text("Share Holders", exact=True).inner_text()  
        print(CI13)
        expectedCI13='Share Holders'
        assert CI13==expectedCI13, f'Check+{expectedCI13}'

        CI14=page.frame_locator("iframe").get_by_text("Li Tzar Kuoi, Victor", exact=True).inner_text()
        print(CI14)
        expectedCI14='Li Tzar Kuoi, Victor'
        assert CI14==expectedCI14, f'Check+{expectedCI14}'

        CI15=page.frame_locator("iframe").get_by_text("Li Tzar Kuoi, Victor (Chairman and Executive Director)", exact=True).inner_text()
        print(CI15)
       
        CI16=page.frame_locator("iframe").get_by_text("Fok Kin Ning, Canning (Deputy Chairman and Executive Director)", exact=True).inner_text()
        print(CI16)

        CI17=page.frame_locator("iframe").get_by_text("Frank John SIXT (Co-Managing Director and Executive Director and Finance Director)", exact=True).inner_text()
        print(CI17)

        CI18=page.frame_locator("iframe").get_by_text("LAI Kai Ming, Dominic (Co-Managing Director and Executive Director)", exact=True).inner_text()
        print(CI18)

        CI19=page.frame_locator("iframe").get_by_text("KAM Hing Lam (Deputy Managing Director and Executive Director)", exact=True).inner_text()
        print(CI19)

        CI20=page.frame_locator("iframe").get_by_text("IP Tak Chuen, Edmond (Deputy Managing Director and Executive Director)", exact=True).inner_text()
        print(CI20)

        CI21=page.frame_locator("iframe").get_by_text("Edith Shih (Executive Director)", exact=True).inner_text()
        print(CI21)

        CI22=page.frame_locator("iframe").get_by_text("Andrew John Hunter (Executive Director)", exact=True).inner_text()
        print(CI22)

        CI23=page.frame_locator("iframe").get_by_text("Chow Kun Chee, Roland (Non-Executive Director)", exact=True).inner_text()
        print(CI23)

        CI24=page.frame_locator("iframe").get_by_text("Lee Yeh Kwong, Charles (Non-Executive Director)", exact=True).inner_text()
        print(CI24)

        CI25=page.frame_locator("iframe").get_by_text("WOO Mo Fong, Susan (Non-Executive Director)", exact=True).inner_text()
        print(CI25)

        CI26=page.frame_locator("iframe").get_by_text("Wong Kwai Lam (Independent Non-Executive Director)", exact=True).inner_text()
        print(CI26)

        CI27=page.frame_locator("iframe").get_by_text("Paul Joseph Tighe (Independent Non-Executive Director)", exact=True).inner_text()
        print(CI27)

        CI28=page.frame_locator("iframe").get_by_text("Lau Yau Fun, Sophie (Independent Non-Executive Director)", exact=True).inner_text()
        print(CI28)

        CI29=page.frame_locator("iframe").get_by_text("Philip Lawrence Kadoorie (Independent Non-Executive Director)", exact=True).inner_text()
        print(CI29)

        CI30=page.frame_locator("iframe").get_by_text("Chow Ching Yee, Cynthia (Independent Non-Executive Director)", exact=True).inner_text()
        print(CI30)

        CI31=page.frame_locator("iframe").get_by_text("Tsim Sin Ling, Ruth (Independent Non-Executive Director)", exact=True).inner_text()
        print(CI31)

        CI23=page.frame_locator("iframe").get_by_text("Graeme Allan Jack (Independent Non-Executive Director)", exact=True).inner_text()
        print(CI23)

        CI24=page.frame_locator("iframe").get_by_text("The HongKong and Shanghai Banking Corporation Limited", exact=True).inner_text()
        print(CI24)

        CI25=page.frame_locator("iframe").get_by_text("Bank of China (Hong Kong) Limited", exact=True).inner_text()
        print(CI25)

        CI26=page.frame_locator("iframe").get_by_text("Edith SHIH", exact=True).inner_text()
        print(CI26)

        CI27=page.frame_locator("iframe").get_by_text("48th Floor, Cheung Kong Center, 2 Queen's Road Central, Hong Kong", exact=True).inner_text()
        print(CI27)

        CI28=page.frame_locator("iframe").get_by_text("(852) 2128-1188", exact=True).inner_text()
        print(CI28)

        CI29=page.frame_locator("iframe").get_by_text("(852) 2128-1705", exact=True).inner_text()
        print(CI29)

        CI30=page.frame_locator("iframe").get_by_text("XXXXXXXXXXXXXXXXXXXXXXXXXXXX", exact=True).inner_text()
        print(CI30)

        CI31=page.frame_locator("iframe").get_by_text("3,830,044,500", exact=True).inner_text()
        print(CI31)

        CI32=page.frame_locator("iframe").get_by_text("CK Hutchison has five core businesses - ports and related services, retail, infrastructure, energy and telecommunications.", exact=True).inner_text()
        print(CI32)

        CI33=page.frame_locator("iframe").get_by_text("The operating environment for the Group's businesses is expected to be both volatile and unpredictable. In such an environment, the Group will constrain capital spending and new investment and focus on stringent cash flow management. We will also task all our businesses to increase productivity and reduce operating spending, in particular through the rapid adoption of suitable emerging technology tools. Lastly our strong balance sheet and liquidity position ensure that the Group will be able to maintain a strong financial profile even in the severest of market conditions.I would like to thank the Board of Directors and all our dedicated employees around the world for their continued loyalty, diligence, professionalism and contributions to the Group. Source: CK Hutchison (00001) Annual Results Announcement.", exact=True).inner_text()
        print(CI33)

        CI34=page.frame_locator("iframe").get_by_text("Li Ka-Shing & Family", exact=True).inner_text()
        print(CI34)

        page.frame_locator("iframe").get_by_role("link", name="Financial Record").click()   #change financial record tab
        CI35=page.frame_locator("iframe").get_by_text("Profit & Loss Account").inner_text()
        print(CI35)

        CI36=page.frame_locator("iframe").get_by_text("Date(DD/MM/YY)").nth(1).inner_text()
        print(CI36)

        CI37=page.frame_locator("iframe").get_by_text("Turnover").inner_text()
        print(CI37)

        CI38=page.frame_locator("iframe").get_by_text("Operating Profit/(Loss)").inner_text()
        print(CI38)

        CI39=page.frame_locator("iframe").get_by_text("Exceptional Items").inner_text()
        print(CI39)

        CI40=page.frame_locator("iframe").get_by_text("Profit/(Loss) Before Tax").inner_text()
        print(CI40)

        CI41=page.frame_locator("iframe").get_by_text("Profit/(Loss) After Tax").inner_text()
        print(CI41)

        CI42=page.frame_locator("iframe").get_by_text("Balance Sheet").nth(1).inner_text()
        print(CI42)

        CI43=page.frame_locator("iframe").get_by_text("Date(DD/MM/YY)").nth(2).inner_text()
        print(CI43)

        CI44=page.frame_locator("iframe").get_by_text("Current Assets").nth(1).inner_text()
        print(CI44)

        CI45=page.frame_locator("iframe").get_by_text("Non-current Assets").inner_text()
        print(CI45)

        CI46=page.frame_locator("iframe").get_by_text("Total Assets").inner_text()
        print(CI46)

        CI47=page.frame_locator("iframe").get_by_text("Current Liabilities", exact=True).inner_text()
        print(CI47)

        CI48=page.frame_locator("iframe").get_by_text("Non-current Liabilities").inner_text()
        print(CI48)

        CI49=page.frame_locator("iframe").get_by_text("Total Liabilities").inner_text()
        print(CI49)

        CI50=page.frame_locator("iframe").get_by_text("Total Equity").inner_text()
        print(CI50)

        page.frame_locator("iframe").get_by_role("link", name="Financial Ratios").click()  #Financial ratios tab
        CI51=page.frame_locator("iframe").get_by_text("Date(DD/MM/YY)").nth(2).inner_text()
        print(CI51)

        CI52=page.frame_locator("iframe").get_by_text("Return On Asset (ROA)").inner_text()
        print(CI52)

        CI53=page.frame_locator("iframe").get_by_text("Return On Equity (ROE)").inner_text()
        print(CI53)

        CI54=page.frame_locator("iframe").get_by_text("Net Profit Margin").inner_text()
        print(CI54)

        CI55=page.frame_locator("iframe").get_by_text("Operating Margin").inner_text()
        print(CI55)

        CI56=page.frame_locator("iframe").get_by_text("Debt To Equity Ratio").inner_text()
        print(CI56)

        CI57=page.frame_locator("iframe").get_by_text("Asset To Equity Ratio").inner_text()
        print(CI57)

        CI58=page.frame_locator("iframe").get_by_text("Current Ratio(x)").inner_text()
        print(CI58)

        page.frame_locator("iframe").get_by_role("link", name="Dividend").click() #Dividend tab
        CI59=page.frame_locator("iframe").get_by_text("Announce Date").inner_text()
        print(CI59)

        CI60=page.frame_locator("iframe").locator("#containerDividend").get_by_text("Ex-Date").inner_text()
        print(CI60)

        CI61=page.frame_locator("iframe").get_by_text("Payable Date").inner_text()      
        print(CI61)

        CI62=page.frame_locator("iframe").get_by_text("Currency").inner_text()     
        print(CI62)

        CI63=page.frame_locator("iframe").get_by_text("Amount (cent)").inner_text()  
        print(CI63)

        CI64=page.frame_locator("iframe").get_by_text("Type").nth(1).inner_text()  
        print(CI64)

        page.frame_locator("iframe").get_by_role("link", name="Capital Changes").click()  #Capital Changes tab
        CI65=page.frame_locator("iframe").get_by_text("Share Placement").inner_text()
        print(CI65)

        CI66=page.frame_locator("iframe").get_by_text("Announcement Date").inner_text()
        print(CI66)

        CI67=page.frame_locator("iframe").get_by_text("No. of Placing Shares").inner_text()
        print(CI67)

        CI68=page.frame_locator("iframe").get_by_text("Price ($)", exact=True).inner_text()
        print(CI68)

        CI69=page.frame_locator("iframe").get_by_text("Issues").inner_text()
        print(CI69)

        CI70=page.frame_locator("iframe").locator("#containerCapitalChanges").get_by_text("Ex-Date").inner_text()
        print(CI70)

        CI71=page.frame_locator("iframe").get_by_text("Type").nth(1).inner_text()
        print(CI71)

        CI72=page.frame_locator("iframe").get_by_text("Description").inner_text()
        print(CI72)

        CI73=page.frame_locator("iframe").get_by_text("Share Repurchase").inner_text()
        print(CI73)

        CI74=page.frame_locator("iframe").get_by_text("Date of Repurchase").inner_text()
        print(CI74)

        CI75=page.frame_locator("iframe").get_by_text("No. of Securities").inner_text()
        print(CI75)

        CI76=page.frame_locator("iframe").get_by_text("Highest Price ($)").inner_text()
        print(CI76)

        CI77=page.frame_locator("iframe").get_by_text("Lowest Price ($)").inner_text()
        print(CI77)

        page.frame_locator("iframe").get_by_role("link", name="Expert Corner").click() 
        CI78=page.frame_locator("iframe").frame_locator("#containerExpertCornerFrame").get_by_text("Date of Report").inner_text()
        print(CI78)

        CI79=page.frame_locator("iframe").frame_locator("#containerExpertCornerFrame").get_by_text("Broker Name").inner_text()
        print(CI79)

        CI80=page.frame_locator("iframe").frame_locator("#containerExpertCornerFrame").get_by_text("Rating").inner_text()
        print(CI80)

        CI81=page.frame_locator("iframe").frame_locator("#containerExpertCornerFrame").get_by_text("Suggested Price ($)").inner_text()
        print(CI81)

        CI82=page.frame_locator("iframe").frame_locator("#containerExpertCornerFrame").get_by_text("Target Price ($)").inner_text()
        print(CI82)

        # CI52=page.frame_locator("iframe").get_by_text("")

    #         frame_locator("iframe").get_by_role("link", name="Financial Record")
    #         frame_locator("iframe").get_by_role("link", name="Financial Ratios")
    # frame_locator("iframe").get_by_text("Profit & Loss Account")
    # frame_locator("iframe").get_by_text("Profit & Loss Account")
    # frame_locator("iframe").locator("#containerDividend").get_by_text("Ex-Date")
    Corporate_Info()

    def News():
        page.locator("xpath=/html/body/div/header[1]/div[1]/div[1]/button[1]").hover()
        page.get_by_text('News').click()   
        Ne1=page.frame_locator("iframe").get_by_text("Type").nth(1).inner_text()
        print(Ne1)
        
        page.frame_locator("iframe").locator('xpath=//*[@id="SearchCol"]/div/div/div[1]/span[2]/select').click()
        page.frame_locator("iframe").get_by_role("combobox").click()  
        page.frame_locator("iframe").get_by_role("combobox").select_option("object:16")
        page.frame_locator("iframe").locator('xpath=//*[@id="SearchCol"]/div/div/div[1]/span[2]/select').click()
        page.frame_locator("iframe").get_by_role("combobox").click()  
        page.frame_locator("iframe").get_by_role("combobox").select_option("object:17")

    News()

    def Watch_List():
        page.locator("xpath=/html/body/div/header[1]/div[1]/div[1]/button[1]").hover()
        page.get_by_text('Watch List').click()  

        WL1=page.get_by_text("Stock Code").inner_text()
        print(WL1)
        expectWL1='Stock Code'
        assert WL1==expectWL1, f'Check+{expectWL1}'

        WL2=page.get_by_text("Stock Name").inner_text()
        print(WL2)
        expectWL2='Stock Name'
        assert WL2==expectWL2, f'Check+{expectWL2}'

        WL3=page.get_by_text("Bid").inner_text()
        print(WL3)
        expectWL3='Bid'
        assert WL3==expectWL3, f'Check+{expectWL3}'

        WL4=page.get_by_text("Ask").inner_text()
        print(WL4)
        expectWL4='Ask'
        assert WL4==expectWL4, f'Check+{expectWL4}'

        WL5=page.get_by_text("Last Price").inner_text()
        print(WL5)
        expectWL5='Last Price'
        assert WL5==expectWL5, f'Check+{expectWL5}'

        WL6=page.get_by_text("Price Change $").inner_text()
        print(WL6)
        expectWL6='Price Change $'
        assert WL6==expectWL6, f'Check+{expectWL6}'

        WL7=page.get_by_text("Price Change %").inner_text()
        print(WL7)
        expectWL7='Price Change %'
        assert WL7==expectWL7, f'Check+{expectWL7}'

        WL8=page.get_by_text("Volume").inner_text()
        print(WL8)
        expectWL8='Volume'
        assert WL8==expectWL8, f'Check+{expectWL8}'

        WL9=page.get_by_text("High").inner_text()
        print(WL9)
        expectWL9='High'
        assert WL9==expectWL9, f'Check+{expectWL9}'

        WL10=page.get_by_text("Low").inner_text()
        print(WL10)
        expectWL10='Low'
        assert WL10==expectWL10, f'Check+{expectWL10}'

        WL11=page.get_by_text("Currency").inner_text()
        print(WL11)
        expectWL11='Currency'
        assert WL11==expectWL11, f'Check+{expectWL11}'

        WL12=page.locator("xpath=/html/body/div/main/div/div/div/article/div[1]/div").inner_text()
        print(WL12)

        WL13=page.locator("xpath=/html/body/div/main/div/div/div/article/div[2]/div/span").inner_text()
        print(WL13)

        WL14=page.locator("xpath=/html/body/div/main/div/div/div/article/div[3]/div/span").inner_text()
        print(WL14)

        WL15=page.get_by_text("Remarks: Charges will be applied when all rebates of free real time quote have been consumed. For details, please refer to our latest “Service Charge Schedule“.").inner_text()
        print(WL15)

    Watch_List()
    # frame_locator("iframe").get_by_text("USD100 JPYEURGBPCHFCADHKD").first
   

    def Foreign_Exchange():
        page.locator("xpath=/html/body/div/header[1]/div[1]/div[1]/button[1]").hover()
        page.get_by_text('Foreign Exchange').click()  

        FE1=page.frame_locator("iframe").get_by_text("Major").inner_text()
        print(FE1)

        FE2=page.frame_locator("iframe").get_by_text("Asia").inner_text()
        print(FE2)

        FE3=page.frame_locator("iframe").get_by_text("Europe").nth(1).inner_text()
        print(FE3)

        FE4=page.frame_locator("iframe").get_by_text("America").inner_text()
        print(FE4)

        exlist3=['1','2','3','4']
        for i in exlist3:
            x=page.frame_locator("iframe").locator(f"xpath=/html/body/div[1]/div/div[{i}]/div[2]/ol/li[1]").inner_text()  #check table data
            print(x)
            checklist3=[]
            checklist3.append(x)
            print(checklist3)
            FE5=['USD\n100 JPY\nEUR\nGBP\nCHF\nCAD\nHKD']
            FE6=['USD\n100 JPY\nEUR\nGBP\nCHF\nCAD\nHKD']
            FE7=['USD\n100 JPY\nEUR\nGBP\nCHF\nCAD\nHKD']
            FE8=['USD\n100 JPY\nEUR\nGBP\nCHF\nCAD\nHKD']
            if FE5==checklist3:
                print('true')
            else:
                print('false')
            if FE6==checklist3:
                print('true')
            else:
                print('false')
            if FE7==checklist3:
                print('true')
            else:
                print('false')
            if FE8==checklist3:
                print('true')
            else:
                print('false')

        exlist4=['2','3','4','5','6','7','8','9']
        for i in exlist4:
            for i in range(2,10):
                x=page.frame_locator("iframe").locator(f"xpath= /html/body/div[1]/div/div[1]/div[2]/ol/li[{i}]/div[1]").inner_text()  #Major first column data
                print(x)
                checklist4=[]
                checklist4.append(x)
                print(checklist4) 
                FE9=['Australia']
                FE10=['Britain']
                FE11=['Canada']
                FE12=['Europe']
                FE13=['Hong Kong']
                FE14=['Japan']
                FE15=['Swiss']
                FE16=['United States']
                if FE9==checklist4:
                    print('true')
                else:
                    print('false')
                if FE10==checklist4:
                    print('true')
                else:
                    print('false')
                if FE11==checklist4:
                    print('true')
                else:
                    print('false')
                if FE12==checklist4:
                    print('true')
                else:
                    print('false')
                if FE13==checklist4:
                    print('true')
                else:
                    print('false')
                if FE14==checklist4:
                    print('true')
                else:
                    print('false')
                if FE15==checklist4:
                    print('true')
                else:
                    print('false')
                if FE16==checklist4:
                    print('true')
                else:
                    print('false')

            break

        print("pass")
        exlist5=['2','3','4','5','6','7','8','9','10','11']   
        for i in exlist5:
            for i in range(2,12):
                x=page.frame_locator("iframe").locator(f"xpath=/html/body/div[1]/div/div[2]/div[2]/ol/li[{i}]/div[1]").inner_text()   #Asia first column data
                print(x)
                checklist5=[]
                checklist5.append(x)
                print(checklist5) 
                FE17=['Australia']
                FE18=['Hong Kong']
                FE19=['India']
                FE20=['Japan']
                FE21=['Malaysia']
                FE22=['New Zealand']
                FE23=['Philippines']
                FE24=['Singapore']
                FE25=['South Korea']
                FE26=['Taiwan']
                if FE17==checklist5:
                    print('true')
                else:
                    print('false')
                if FE18==checklist5:
                    print('true')
                else:
                    print('false')
                if FE19==checklist5:
                    print('true')
                else:
                    print('false')
                if FE20==checklist5:
                    print('true')
                else:
                    print('false')
                if FE21==checklist5:
                    print('true')
                else:
                    print('false')  
                if FE22==checklist5:
                    print('true')
                else:
                    print('false')        
                if FE23==checklist5:
                    print('true')
                else:
                    print('false') 
                if FE24==checklist5:
                    print('true')
                else:
                    print('false') 
                if FE25==checklist5:
                    print('true')
                else:
                    print('false') 
                if FE26==checklist5:
                    print('true')
                else:
                    print('false') 

            break

        exlist6=[2,3,4]
        for i in exlist6:
            for i in range(2,5):
                x=page.frame_locator("iframe").locator(f"xpath=/html/body/div[1]/div/div[3]/div[2]/ol/li[{i}]/div[1]").inner_text()
                print(x)
                checklist6=[]
                checklist6.append(x)
                print(checklist6)
                FE27=['GBP']
                FE28=['EUR']
                FE29=['CHF']
                if FE27==checklist6:
                    print('true')    
                else:
                    print('false')
                if FE28==checklist6:
                    print('true')    
                else:
                    print('false')
                if FE29==checklist6:
                    print('true')    
                else:
                    print('false')

            break

        FE30=page.frame_locator("iframe").locator("xpath=/html/body/div[1]/div/div[4]/div[2]/ol/li[2]/div[1]").inner_text()
        print(FE30)
        expectFE30='CAD'
        if FE30==expectFE30:
            print('true')
        else:
            print('false')

    Foreign_Exchange()

    def Historical_Chart():
        page.locator("xpath=/html/body/div/header[1]/div[1]/div[1]/button[1]").hover()
        page.get_by_text('Historical Chart').click() 
        page.locator("xpath=/html/body/div/main/div/div[1]/header/div[2]/div/input").type("00001")
        page.press("body", key="Enter")
        HC1=page.locator("xpath=/html/body/div/main/div/div[2]/article/div[1]/div[2]/div[1]").inner_text()
        print(HC1)
        HC2=page.locator("xpath=/html/body/div/main/div/div[2]/article/div[1]/div[2]/div[2]").inner_text()
        print(HC2)
        HC3=page.locator("xpath=/html/body/div/main/div/div[2]/article/div[1]/div[1]").inner_text()
        print(HC3)

        HC4=page.locator("xpath=/html/body/div/main/div/div[1]/header/div[1]/div").inner_text()
        print(HC4)
        page.locator("xpath=/html/body/div/main/div/div[1]/header/div[1]/div").click()
        page.locator("xpath=/html/body/div[2]/div[3]/ul/li[2]").click()
        HC5=page.locator("xpath=/html/body/div[2]/div[3]/ul/li[2]").inner_text()
        print(HC5)
        page.locator("xpath=/html/body/div/main/div/div[1]/header/div[1]/div").click()
        page.locator("xpath=/html/body/div[2]/div[3]/ul/li[3]").click()
        HC6=page.locator("xpath=/html/body/div/main/div/div[1]/header/div[1]/div").inner_text()
        print(HC6)

    
    Historical_Chart() 

    def Local_Indices():
        page.locator("xpath=/html/body/div/header[1]/div[1]/div[1]/button[1]").hover()
        page.get_by_text('Local Indices').click()

        exlist7=['1','2','3','4','5']
        for i in exlist7:
            for i in range(1,6):
                x=page.locator(f"xpath=/html/body/div/main/div/div/div/div/div[1]/div/div/div[{i}]/div[1]/div/div[1]/div").inner_text()
                print(x)
                checklist7=[]
                checklist7.append(x)
                print(checklist7) 
                LI1=['Name']
                LI2=['Index']
                LI3=['Change$']
                LI4=['High']
                LI5=['Low']
                if LI1==checklist7:
                    print('true')
                else:
                    print('false')
                if LI2==checklist7:
                    print('true')
                else:
                    print('false')
                if LI3==checklist7:
                    print('true')
                else:
                    print('false')
                if LI4==checklist7:
                    print('true')
                else:
                    print('false')
                if LI5==checklist7:
                    print('true')
                else:
                    print('false')
            break

        exlist8=['1','2','3','4','5','6','7','8'] 
        for i in exlist8:
            for i in range(1,9):
                x=page.locator(f"xpath=/html/body/div/main/div/div/div/div/div[2]/div/div/div[{i}]/div[1]/div").inner_text()
                print(x)
                checklist8=[]
                checklist8.append(x)
                print(checklist8)
                LI6=['Hang Seng Index']
                LI7=['HS China-Affiliated Corp Index']
                LI8=['HS China Enterprise Index']
                LI9=['HSI - Finance Index']
                LI10=['HSI - Utilities']
                LI11=['HSI - Property Index']
                LI12=['HSI - Com & Ind Index']
                # LI13=['HSCI - LargeCap']
                # LI14=['HSCI - MidCap']
                # LI15=['HSCI - SmallCap']
                LI16=['S&P/HKEx GEM Index']
                # LI17=['HS TECH Index']
                if LI6==checklist8:
                    print('true')
                else:
                    print('false')
                if LI7==checklist8:
                    print('true')
                else:
                    print('false')
                if LI8==checklist8:
                    print('true')
                else:
                    print('false')
                if LI9==checklist8:
                    print('true')
                else:
                    print('false')
                if LI10==checklist8:
                    print('true')
                else:
                    print('false')
                if LI11==checklist8:
                    print('true')
                else:
                    print('false')
                if LI12==checklist8:
                    print('true')
                else:
                    print('false')
                # if LI13==checklist8:
                #     print('true')
                # else:
                #     print('false')
                # if LI14==checklist8:
                #     print('true')
                # else:
                #     print('false')
                # if LI15==checklist8:
                #     print('true')
                # else:
                #     print('false')
                if LI16==checklist8:
                    print('true')
                else:
                    print('false')
                # if LI17==checklist8:
                #     print('true')
                # else:
                #     print('false')

            break              

    Local_Indices()

    def Order_Status():
        page.locator("xpath=/html/body/div/header[1]/div[1]/div[1]/button[2]").hover()                    
        page.get_by_text('Order Status').click()
       
        # OS1=page.locator("xpath=/html/body/div/main/div/div/article[1]/section/div[2]/div").inner_text()
        # print(OS1)
       
        # page.locator("xpath=/html/body/div/main/div/div/article[1]/section/div[2]/div").click()
        # page.locator("xpath=/html/body/div[2]/div[3]/ul/li[2]").click()
        
        # OS2=page.locator("xpath=/html/body/div/main/div/div/article[1]/section/div[2]/div").inner_text()#check buy field
        # print(OS2)
        
        # page.locator("xpath=/html/body/div/main/div/div/article[1]/section/div[2]/div").click()  #check dropdown
        # page.locator("xpath=/html/body/div[2]/div[3]/ul/li[3]").click()
        # OS3=page.locator("xpath=/html/body/div/main/div/div/article[1]/section/div[2]/div").inner_text()
        # print(OS3)

        #revised as below
        x1=page.locator("xpath=/html/body/div[1]/main/div/div/article[1]/section/div[2]/div").inner_text()
        print(x1)
        page.locator("xpath=/html/body/div[1]/main/div/div/article[1]/section/div[2]/div").click()
        page.locator("xpath=/html/body/div[3]/div[3]/ul/li[2]").click()
        x2=page.locator("xpath=/html/body/div[1]/main/div/div/article[1]/section/div[2]/div").inner_text()
        print(x2)
        page.locator("xpath=/html/body/div[1]/main/div/div/article[1]/section/div[2]/div").click()
        page.locator("xpath=/html/body/div[3]/div[3]/ul/li[3]").click()
        x3=page.locator("xpath=/html/body/div[1]/main/div/div/article[1]/section/div[2]/div").inner_text()
        print(x3)



    Order_Status()

    def Transaction_History():
        page.locator("xpath=/html/body/div/header[1]/div[1]/div[1]/button[2]").hover()
        page.get_by_text('Transaction History').click()  

        TH1=page.locator("xpath=/html/body/div/main/div/article[1]/div/div[2]").inner_text()
        print(TH1)
        # page.locator("xpath=/html/body/div/main/div/article[1]/div/div[2]").click()  #change dropdown
        # page.locator("xpath=/html/body/div[2]/div[3]/ul/li[2]").click()
        # page.locator("xpath=/html/body/div/main/div/article[1]/div/div[2]").click()
        # page.locator("xpath=/html/body/div[2]/div[3]/ul/li[3]").click()    it works

        for i in range(2,4):
            page.locator("xpath=/html/body/div/main/div/article[1]/div/div[2]").click()   
            page.locator(f"xpath=/html/body/div[2]/div[3]/ul/li[{i}]").click()
            x=page.locator("xpath=/html/body/div/main/div/article[1]/div/div[2]").inner_text() 
            print(x)
            page.locator("xpath=/html/body/div/main/div/article[1]/div/div[2]").click()
            page.locator(f"xpath=/html/body/div[2]/div[3]/ul/li[{i}]").click()
            x1=page.locator("xpath=/html/body/div/main/div/article[1]/div/div[2]").inner_text() 
            print(x1)  
            exlist9=[]
            exlist9.append(x)
            print(exlist9) 
            exlist10=[]
            exlist10.append(x1)
            print(exlist10)             
            expectedTH1=['Client Direct Buy\n\u200b']
            if expectedTH1==exlist9:
                print('true')
            else:   
                print('false')
            expectedTH2=['Client Cash Deposit\n\u200b']
            if expectedTH2==exlist10:
                print('true')
            else:
                print('false')

        print('pass')
        page.locator("xpath=/html/body/div/main/div/article[1]/div/div[1]/div").click()
        page.locator("xpath=/html/body/div[2]/div[3]/ul/li[2]").click()  #select dropdown (1Month)
        TH2=page.locator("xpath=/html/body/div/main/div/article[1]/div/div[1]/div").inner_text()
        print(TH2)
        expectedTH3='1 Month'
        assert TH2==expectedTH3, f'Check+{expectedTH3}'

        for i in range(1,5):
            page.locator("xpath=/html/body/div/main/div/article[1]/div/div[2]").click()
            page.locator(f"xpath=/html/body/div[2]/div[3]/ul/li[{i}]").click()
            x2=page.locator("xpath=/html/body/div/main/div/article[1]/div/div[2]").inner_text()
            print(x2)
            exlist11=[]
            exlist11.append(x2)
            print(exlist11)

            expectedTH4=['Action\n\u200b']
            if expectedTH4==exlist11:
                print('true')
            else:
                print('false') 

            expectedTH5=['Client Direct Buy\n\u200b']   
            if expectedTH5==exlist11:
                print('true')
            else:
                print('false') 

            expectTH6=['Client Cash Deposit\n\u200b']
            if expectTH6==exlist11:
                print('true')
            else:
                print('false') 

            expectedTH7=['Client Direct Sell\n\u200b']
            if expectedTH7==exlist11:
                print('true')
            else:
                print('false') 

        print('pass')
        page.locator("xpath=/html/body/div/main/div/article[1]/div/div[1]/div").click()
        page.locator("xpath=/html/body/div[2]/div[3]/ul/li[3]").click()   #6 Month
        TH3=page.locator("xpath=/html/body/div/main/div/article[1]/div/div[1]/div").inner_text()
        print(TH3)
        expectedTH8='6 Month'
        assert TH3==expectedTH8, f'Check+{expectedTH8}'

        for i in range(1,14):
            page.locator("xpath=/html/body/div/main/div/article[1]/div/div[2]").click()
            page.locator(f"xpath=/html/body/div[2]/div[3]/ul/li[{i}]").click()
            x3=page.locator("xpath=/html/body/div/main/div/article[1]/div/div[2]").inner_text()
            print(x3)
            exlist12=[]
            exlist12.append(x3)
            print(exlist12)

            expectedTH9=['Action\n\u200b']
            if expectedTH9==exlist12:
                print('true')
            else:
                print('false')

            expectedTH10=['Client Direct Buy\n\u200b']
            if expectedTH10==exlist12:
                print('true')
            else:
                print('false')

            expectedTH11=['Client Cash Deposit\n\u200b']
            if expectedTH11==exlist12:
                print('true')
            else:
                print('false')

            expectedTH12=['Client Direct Sell\n\u200b']
            if expectedTH12==exlist12:
                print('true')
            else:
                print('false')

            expectedTH13=['Client Cash Withdrawal\n\u200b']
            if expectedTH13==exlist12:
                print('true')
            else:
                print('false')

            expectTH14=['Client Credit Debit Note\n\u200b']
            if expectTH14==exlist12:
                print('true')
            else:
                print('false')

            expectedTH15=['Client Settlement Different SI\n\u200b']
            if expectedTH15==exlist12:
                print('true')
            else:
                print('false')

            expectedTH16=['Client Indirect Buy\n\u200b']
            if expectedTH16==exlist12:
                print('true')
            else:
                print('false')

            expectedTH17=['Client Corporate Action\n\u200b']
            if expectedTH17==exlist12:
                print('true')
            else:
                print('false')

            expectedTH18=['Client Indirect Crossing Buy\n\u200b']
            if expectedTH18==exlist12:
                print('true')
            else:
                print('false')

            expectedTH19=['Client Instrument Deposit\n\u200b']  
            if expectedTH19==exlist12:
                print('true')
            else:
                print('false')

            expectedTH20=['Client Indirect Sell\n\u200b'] 
            if expectedTH20==exlist12:
                print('true')
            else:
                print('false')

            expectedTH21=['Client Instrument Withdrawal\n\u200b'] 
            if expectedTH21==exlist12:
                print('true')
            else:
                print('false')

        print('pass')
        # page.locator("xpath=/html/body/div/main/div/article[1]/div/div[1]/div")
        page.get_by_text("Month").click()
        page.get_by_role("option", name="Year").click()  #1 Year
        TH4=page.locator("xpath=/html/body/div/main/div/article[1]/div/div[1]/div").inner_text()
        print(TH4)
        expectedTH22='1 Year'
        assert TH4==expectedTH22, f'Check+{expectedTH22}'

        for i in range(1,14):
            page.locator("xpath=/html/body/div/main/div/article[1]/div/div[2]").click()
            page.locator(f"xpath=/html/body/div[2]/div[3]/ul/li[{i}]").click()
            x4=page.locator("xpath=/html/body/div/main/div/article[1]/div/div[2]").inner_text()
            print(x4)
            exlist13=[]
            exlist13.append(x4)
            print(exlist13)

            expectedTH23=['Action\n\u200b']
            if expectedTH23==exlist13:
                print('true')
            else:
                print('false')

            expectedTh24=['Client Direct Buy\n\u200b']
            if expectedTh24==exlist13:
                print('true')
            else:
                print('false')

            expectedTH25=['Client Cash Deposit\n\u200b']
            if expectedTH25==exlist13:
                print('true')
            else:
                print('false')

            expectedTH26=['Client Direct Sell\n\u200b']
            if expectedTH26==exlist13:
                print('true')
            else:
                print('false')

            expectedTH27=['Client Cash Withdrawal\n\u200b']
            if expectedTH27==exlist13:
                print('true')
            else:
                print('false')

            expectedTH28=['Client Credit Debit Note\n\u200b']
            if expectedTH28==exlist13:
                print('true')
            else:
                print('false')

            expectedTH29=['Client Settlement Different SI\n\u200b']
            if expectedTH29==exlist13:
                print('true')
            else:
                print('false')

            expectedTH30=['Client Indirect Buy\n\u200b']
            if expectedTH30==exlist13:
                print('true')
            else:
                print('false')

            expectedTH31=['Client Corporate Action\n\u200b']
            if expectedTH31==exlist13:
                print('true')
            else:
                print('false')

            expectedTH32=['Client Indirect Crossing Buy\n\u200b']
            if expectedTH32==exlist13:
                print('true')
            else:
                print('false')

            expectedTH33=['Client Instrument Deposit\n\u200b']
            if expectedTH33==exlist13:
                print('true')
            else:
                print('false')

            expectedTH34=['Client Indirect Sell\n\u200b']
            if expectedTH34==exlist13:
                print('true')
            else:
                print('false')

            expectedTH35=['Client Instrument Withdrawal\n\u200b']
            if expectedTH35==exlist13:
                print('true')
            else:
                print('false')

        for i in range(1,11):   #(1,11)
            x5=page.locator(f"xpath=/html/body/div/main/div/article[2]/div[2]/div[1]/div[1]/div/div/div[{i}]/div[1]/div/div[1]/div").inner_text()  #Transaction History table column name
            print(x5)
            exlist14=[]
            exlist14.append(x5)
            print(exlist14)
            expectedTH36=['Trade Date']
            if expectedTH36==exlist14:
                print('true')
            else:
                print('false')
            expectedTH37=['Settlement Date']
            if expectedTH37==exlist14:
                print('true')
            else:
                print('false')
            expectedTH38=['Ref #']
            if expectedTH38==exlist14:
                print('true')
            else:
                print('false')
            expectedTH39=['Action']
            if expectedTH39==exlist14:
                print('true')
            else:
                print('false')
            expectedTH40=['Xchg ID']
            if expectedTH40==exlist14:
                print('true')
            else:
                print('false')
            expectedTH41=['Currency']
            if expectedTH41==exlist14:
                print('true')
            else:
                print('false')
            expectedTH42=['Stock Code']
            if expectedTH42==exlist14:
                print('true')
            else:
                print('false')
            expectedTH43=['Stock Name']
            if expectedTH43==exlist14:
                print('true')
            else:
                print('false')
            expectedTH44=['Avg. Exec. Price']
            if expectedTH44==exlist14:
                print('true')
            else:
                print('false')
            expectedTH45=['Quantity']
            if expectedTH45==exlist14:
                print('true')
            else:
                print('false')    
 
        TH6=page.get_by_text("Price", exact=True).inner_text()
        print(TH6)
        expectedTH46='Price'
        if TH6==expectedTH46:
            print('true')
        else:
            print('false')
        TH7=page.get_by_text("Net Amount").inner_text()
        print(TH7)
        expectedTH47='Net Amount'
        if TH7==expectedTH47:
            print('true')
        else:
            print('false')
        TH8=page.get_by_text("Description").inner_text()
        print(TH8)
        expectedTH48='Description'
        if TH8==expectedTH48:
            print('true')
        else:
            print('false')

    Transaction_History()      

    def A_C_Holdings():
        page.locator("xpath=/html/body/div/header[1]/div[1]/div[1]/button[2]").hover()
        page.get_by_text('A/C Holdings').click() 
        ACH1=page.locator("xpath=/html/body/div[1]/main/div/div/div/ul/li[1]/div[1]/div/span").inner_text()   #field
        print(ACH1)
        ACH2=page.locator("xpath=/html/body/div[1]/main/div/div/div/ul/li[2]/div[1]/div/span").inner_text()
        print(ACH2)
        ACH3=page.locator("xpath=/html/body/div[1]/main/div/div/div/ul/li[3]/div[1]/div/span").inner_text() 
        print(ACH3)
        ACH4=page.locator("xpath=/html/body/div[1]/main/div/div/div/ul/li[4]/div[1]/div/span").inner_text()
        print(ACH4)
        ACH5=page.locator("xpath=/html/body/div[1]/main/div/div/div/ul/li[5]/div/span").inner_text()
        print(ACH5)
        ACH6=page.locator("xpath=/html/body/div[1]/main/div/div/div/ul/li[6]/div/span").inner_text()
        print(ACH6)

        page.locator("xpath=/html/body/div[1]/main/div/article[1]/div/div[1]/div/div").click()   #drop down field  

        exlist15=['/html/body/div[3]/div/ul/li[1]', #drop down field
                  '/html/body/div[3]/div/ul/li[2]',
                  '/html/body/div[3]/div/ul/li[2]',
                  ]

        for i in exlist15:  #drop down field
            page.locator(f"xpath={i}").click()
            page.locator("xpath=/html/body/div[1]/main/div/article[1]/div/div[1]/div/div").click()
            page.locator("xpath=/html/body/div[1]/main/div/article[1]/div/div[1]/div/div/div/button[1]").click()

        for i in range(2,13):
            x6=page.locator(f"xpath=/html/body/div[1]/main/div/article[2]/div[2]/div[1]/div[1]/div/div/div[{i}]/div[1]/div/div[1]/div").inner_text()   #table column name     
            print(x6)
            exlist16=[]
            exlist16.append(x6)
            print(exlist16)
            ACH7=['Xchg ID']
            if ACH7==exlist16:
                print('true')
            else:
                print('false')
            ACH8=['Stock Code']
            if ACH8==exlist16:
                print('true')
            else:
                print('false')
            ACH9=['Currency']
            if ACH9==exlist16:
                print('true')
            else:
                print('false')
            ACH10=['Stock Name']
            if ACH10==exlist16:
                print('true')
            else:
                print('false')
            ACH11=['Avg. Pur. Price']
            if ACH11==exlist16:
                print('true')
            else:
                print('false')
            ACH12=['Gain/Loss']
            if ACH12==exlist16:
                print('true')
            else:
                print('false')
            ACH13=['Market Value']
            if  ACH13==exlist16:
                print('true')
            else:
                print('false')
            ACH14=['Net Holding']
            if ACH14==exlist16:
                print('true')
            else:
                print('false')
            ACH15=['Avail. for Sale']
            if ACH15==exlist16:
                print('true')
            else:
                print('false')
            ACH16=['STMC']
            if ACH16==exlist16:
                print('true')
            else:
                print('false')
            ACH17=['STMC Other CCY']
            if ACH17==exlist16:
                print('true')
            else:
                print('false')

        print('pass')
        page.locator("xpath=/html/body/div[1]/main/div/article[1]/div/div[3]/div/button[2]").click()
        for i in range(2,13):
            x7=page.locator(f"xpath=/html/body/div[1]/main/div/div[2]/div/ul/li[{i}]/div[1]/div/span").inner_text()
            print(x7)
            exlist17=[]
            exlist17.append(x7)
            print(exlist17)
            ACH18=['Xchg ID']    
            if ACH18==exlist17:
                print('true')
            else:
                print('false')
            ACH19=['Currency']
            if ACH19==exlist17:
                print('true')
            else:
                print('false')
            ACH20=['Price']
            if ACH20==exlist17:
                print('true')
            else:
                print('false')
            ACH21=['Avg. Pur. Price']
            if ACH21==exlist17:
                print('true')
            else:
                print('false')
            ACH22=['Gain/Loss']
            if ACH22==exlist17:
                print('true')
            else:
                print('false')
            ACH23=['Previous Closing Price']
            if ACH23==exlist17:
                print('true')
            else:
                print('false')
            ACH24=['Net Holding']
            if ACH24==exlist17:
                print('true')
            else:
                print('false')
            ACH25=['Avail. for Sale']
            if ACH25==exlist17:
                print('true')
            else:
                print('false')
            ACH26=['Market Value']
            if ACH26==exlist17:
                print('true')
            else:
                print('false')
            ACH27=['T0 DTDC Qty']
            if ACH27==exlist17:
                print('true')
            else:
                print('false')
            ACH28=['T+ DTDC Qty']
            if ACH28==exlist17:
                print('true')
            else:
                print('false')

    
    A_C_Holdings()      
    print('pass')    
    def User_Portfolio():
        page.locator("xpath=/html/body/div/header[1]/div[1]/div[1]/button[2]").hover()
        page.get_by_text("User Portfolio").click()

        for i in range(2, 6):
            x8 = page.locator(
                f"xpath=/html/body/div/main/div/div/article[2]/div/table/thead/tr/th[{i}]"
            ).inner_text()
            print(x8)
            exlist18 = []
            exlist18.append(x8)
            print(exlist18)
            Up1 = ["Consolidated HKD(Exclude CNY)"]
            if Up1 == exlist18:
                print("true")
            else:
                print("false")
            Up2 = ["HKD"]
            if Up2 == exlist18:
                print("true")
            else:
                print("false")
            Up3 = ["USD"]
            if Up3 == exlist18:
                print("true")
            else:
                print("false")
            Up4 = ["CNY"]
            if Up4 == exlist18:
                print("true")
            else:
                print("false")

        for i in range(1,8):
            x9=page.locator(f"xpath=/html/body/div/main/div/div/article[2]/div/table/tbody/tr[{i}]/td[1]").inner_text()
            print(x9)
            exlist19=[]
            exlist19.append(x9)
            print(exlist19)
            Up5=['Ledger Balance']
            if Up5 == exlist19:
                print("true")
            else:
                print("false")
            Up6=['Unsettled Cash']
            if Up6 == exlist19:
                print("true")
            else:
                print("false")
            Up7=['Unclear Fund']
            if Up7 == exlist19:
                print("true")
            else:
                print("false")
            Up8=['Cash on Hold of Unfilled Buy Order (Service Charge not included)']
            if Up8 == exlist19:
                print("true")
            else:
                print("false")
            Up9=['Interest']
            if Up9 == exlist19:
                print("true")
            else:
                print("false")
            Up10=['Today Buy & Sell']
            if Up10 == exlist19:
                print("true")
            else:
                print("false")
            Up11=['Available Cash Balance']
            if Up11 == exlist19:
                print("true")
            else:
                print("false")

        page.locator("xpath=/html/body/div/main/div/div/article[1]/div/div[2]/button[2]").click()  #button change to list view
        class user_p:
            def __init__(self, dollar, name):
                self.dollar = dollar
                self.name = name

        class user_p1:
            def __init__(self, dollar1, name1):
                self.dollar1 = dollar1
                self.name1 = name1

        class user_p2:
            def __init__(self, dollar2, name2):
                self.dollar2 = dollar2
                self.name2 = name2

        class user_p3:
            def __init__(self, dollar3, name3):
                self.dollar3 = dollar3
                self.name3 = name3

        class user_p4:
            def __init__(self, dollar4, name4):
                self.dollar4 = dollar4
                self.name4 = name4


        class user_p5:
            def __init__(self, dollar5, name5):
                self.dollar5 = dollar5
                self.name5 = name5

        class user_p6:
            def __init__(self, dollar6, name6):
                self.dollar6 = dollar6
                self.name6 = name6


        user_instance=user_p((page.locator("xpath=/html/body/div/main/div/div/article[2]/ul/li[1]/div[1]")).inner_text(), page.locator("xpath=/html/body/div/main/div/div/article[2]/ul/li[1]/div[2]/p").inner_text())
        user_instance1=user_p1((page.locator("xpath=/html/body/div/main/div/div/article[2]/ul/li[2]/div[1]")).inner_text(), page.locator("xpath=/html/body/div/main/div/div/article[2]/ul/li[2]/div[2]/p").inner_text())
        user_instance2=user_p2((page.locator("xpath=/html/body/div/main/div/div/article[2]/ul/li[3]/div[1]")).inner_text(), page.locator("xpath=/html/body/div/main/div/div/article[2]/ul/li[3]/div[2]/p").inner_text())
        user_instance3=user_p3((page.locator("xpath=/html/body/div/main/div/div/article[2]/ul/li[4]/div[1]")).inner_text(), page.locator("xpath=/html/body/div/main/div/div/article[2]/ul/li[4]/div[2]/p").inner_text())
        user_instance4=user_p4((page.locator("xpath=/html/body/div/main/div/div/article[2]/ul/li[5]/div[1]")).inner_text(), page.locator("xpath=/html/body/div/main/div/div/article[2]/ul/li[5]/div[2]/p").inner_text())
        user_instance5=user_p5((page.locator("xpath=/html/body/div/main/div/div/article[2]/ul/li[6]/div[1]")).inner_text(), page.locator("xpath=/html/body/div/main/div/div/article[2]/ul/li[6]/div[2]/p").inner_text())
        user_instance6=user_p6((page.locator("xpath=/html/body/div/main/div/div/article[2]/ul/li[7]/div[1]")).inner_text(), page.locator("xpath=/html/body/div/main/div/div/article[2]/ul/li[7]/div[2]/p").inner_text())

        # user_instance = user_p(100, "John Doe")
        print(user_instance.dollar, user_instance.name)
        exlist20=[]
        exlist20.append(user_instance.dollar)
        exlist20.append(user_instance.name)
        print(exlist20)
        expectedUp1=['HKD', 'Ledger Balance']
        if expectedUp1==exlist20:
            print('true')
        else:
            print('false')

        print(user_instance1.dollar1, user_instance1.name1)
        exlist21=[]
        exlist21.append(user_instance1.dollar1)
        exlist21.append(user_instance1.name1)
        print(exlist21)
        expectedUp2=['HKD', 'Unsettled Cash']
        if expectedUp2==exlist21:
            print('true')
        else:
            print('false')

        print(user_instance2.dollar2, user_instance2.name2)
        exlist22=[]
        exlist22.append(user_instance2.dollar2)
        exlist22.append(user_instance2.name2)
        print(exlist22)
        expectedUp3=['HKD', 'Unclear Fund']
        if expectedUp3==exlist22:
            print('true')
        else:
            print('false')

        print(user_instance3.dollar3, user_instance3.name3)
        exlist23=[]
        exlist23.append(user_instance3.dollar3)
        exlist23.append(user_instance3.name3)
        print(exlist23)
        expectedUp4=['HKD', 'Cash on Hold of Unfilled Buy Order (Service Charge not included)']
        if expectedUp4==exlist23:
            print('true')
        else:
            print('false')

        print(user_instance4.dollar4, user_instance4.name4)
        exlist24=[]
        exlist24.append(user_instance4.dollar4)
        exlist24.append(user_instance4.name4)
        print(exlist24)
        expectedUp5=['HKD', 'Interest']
        if expectedUp5==exlist24:
            print('true')
        else:
            print('false')
        
        print(user_instance5.dollar5, user_instance5.name5)
        exlist25=[]
        exlist25.append(user_instance5.dollar5)
        exlist25.append(user_instance5.name5)
        print(exlist25)
        expectedUp6=['HKD', 'Today Buy & Sell']
        if expectedUp6==exlist25:
            print('true')
        else:
            print('false')
        
        print(user_instance6.dollar6, user_instance6.name6)
        exlist26=[]
        exlist26.append(user_instance6.dollar6)
        exlist26.append(user_instance6.name6)
        print(exlist26)
        expectedUp7=['HKD', 'Available Cash Balance']
        if expectedUp7==exlist26:
            print('true')
        else:
            print('false')
        print('pass User_Portfolio')

    User_Portfolio()  

    def Stock_Screener():
        page.locator("xpath=/html/body/div/header[1]/div[1]/div[1]/button[3]").hover()
        page.get_by_text("Stock Screener").click()

        class stock_screen_details1:        #Market Cap
            def __init__(self, name1, ratio1):
                self.name1=name1
                self.ratio1=ratio1
            
        class stock_screen_details2:
            def __init__(self, name2, ratio2):
                self.name2=name2
                self.ratio2=ratio2
        
        class stock_screen_details3:
            def __init__(self, name3, ratio3):
                self.name3=name3
                self.ratio3=ratio3

        class stock_screen_details4:
            def __init__(self, name4, ratio4):
                self.name4=name4
                self.ratio4=ratio4

        class stock_screen_details5:   
            def __init__(self, name5, ratio5):
                self.name5=name5
                self.ratio5=ratio5

        class stock_screen_details6:        #P/E Ratio
            def __init__(self, name6, ratio6):
                self.name6=name6
                self.ratio6=ratio6

        class stock_screen_details7:
            def __init__(self, name7, ratio7):
                self.name7=name7
                self.ratio7=ratio7

        class stock_screen_details8:
            def __init__(self, name8, ratio8):
                self.name8=name8
                self.ratio8=ratio8
                
        class stock_screen_details9:
            def __init__(self, name9, ratio9):
                self.name9=name9
                self.ratio9=ratio9
                
        class stock_screen_details10:
            def __init__(self, name10, ratio10):
                self.name10=name10
                self.ratio10=ratio10

        class stock_screen_details11:           #Div Yield	
            def __init__(self, name11, ratio11):
                self.name11=name11
                self.ratio11=ratio11

        class stock_screen_details12:
            def __init__(self, name12, ratio12):
                self.name12=name12
                self.ratio12=ratio12

        class stock_screen_details13:
            def __init__(self, name13, ratio13):
                self.name13=name13
                self.ratio13=ratio13
                
        class stock_screen_details14:
            def __init__(self, name14, ratio14):
                self.name14=name14
                self.ratio14=ratio14
                
        class stock_screen_details15:
            def __init__(self, name15, ratio15):
                self.name15=name15
                self.ratio15=ratio15
                
        class stock_screen_details16:       #MA 10
            def __init__(self, name16, ratio16):
                self.name16=name16
                self.ratio16=ratio16

        class stock_screen_details17:
            def __init__(self, name17, ratio17):
                self.name17=name17
                self.ratio17=ratio17
                
        class stock_screen_details18:
            def __init__(self, name18, ratio18):
                self.name18=name18
                self.ratio18=ratio18

        class stock_screen_details19:
            def __init__(self, name19, ratio19):
                self.name19=name19
                self.ratio19=ratio19

        class stock_screen_details20:
            def __init__(self, name20, ratio20):
                self.name20=name20
                self.ratio20=ratio20

        class stock_screen_details21:       #RS19
            def __init__(self, name21, ratio21):
                self.name21=name21
                self.ratio21=ratio21
                
        class stock_screen_details22:
            def __init__(self, name22, ratio22):
                self.name22=name22
                self.ratio22=ratio22
                
        class stock_screen_details23:
            def __init__(self, name23, ratio23):
                self.name23=name23
                self.ratio23=ratio23

        class stock_screen_details24:
            def __init__(self, name24, ratio24):
                self.name24=name24
                self.ratio24=ratio24

        class stock_screen_details25:
            def __init__(self, name25, ratio25):
                self.name25=name25
                self.ratio25=ratio25
                
        class stock_screen_details26:   #7D Price Range
            def __init__(self, name26, ratio26):
                self.name26=name26
                self.ratio26=ratio26
                
        class stock_screen_details27:
            def __init__(self, name27, ratio27):
                self.name27=name27
                self.ratio27=ratio27
                   
        class stock_screen_details28:
            def __init__(self, name28, ratio28):
                self.name28=name28
                self.ratio28=ratio28
                
        class stock_screen_details29:
            def __init__(self, name29, ratio29):
                self.name29=name29
                self.ratio29=ratio29
                
        class stock_screen_details30:
            def __init__(self, name30, ratio30):
                self.name30=name30
                self.ratio30=ratio30
                
        class stock_screen_details31:       #52W Price Range
            def __init__(self, name31, ratio31):  
                self.name31=name31
                self.ratio31=ratio31

        class stock_screen_details32:
            def __init__(self, name32, ratio32):
                self.name32=name32
                self.ratio32=ratio32

        class stock_screen_details33:
            def __init__(self, name33, ratio33):
                self.name33=name33
                self.ratio33=ratio33
                
        class stock_screen_details34:
            def __init__(self, name34, ratio34):
                self.name34=name34
                self.ratio34=ratio34

        class stock_screen_details35:
            def __init__(self, name35, ratio35):
                self.name35=name35
                self.ratio35=ratio35

        stock_sreen_instance1=stock_screen_details1((page.frame_locator("iframe").locator("xpath=/html/body/div[1]/span[2]/table/tbody/tr[1]/td[1]")).inner_text(), page.frame_locator("iframe").locator("xpath=/html/body/div[1]/span[2]/table/tbody/tr[1]/td[2]/span").inner_text())
        stock_sreen_instance2=stock_screen_details2((page.frame_locator("iframe").locator("xpath=/html/body/div[1]/span[2]/table/tbody/tr[1]/td[1]")).inner_text(), page.frame_locator("iframe").locator("xpath=/html/body/div[1]/span[2]/table/tbody/tr[1]/td[3]/span").inner_text())
        stock_screen_instance3=stock_screen_details3((page.frame_locator("iframe").locator("xpath=/html/body/div[1]/span[2]/table/tbody/tr[1]/td[1]")).inner_text(), page.frame_locator("iframe").locator("xpath=/html/body/div[1]/span[2]/table/tbody/tr[1]/td[4]/span").inner_text())
        stock_screen_instance4=stock_screen_details4((page.frame_locator("iframe").locator("xpath=/html/body/div[1]/span[2]/table/tbody/tr[1]/td[1]")).inner_text(), page.frame_locator("iframe").locator("xpath=/html/body/div[1]/span[2]/table/tbody/tr[1]/td[5]/span").inner_text())
        stock_screen_instance5=stock_screen_details5((page.frame_locator("iframe")).locator("xpath=/html/body/div[1]/span[2]/table/tbody/tr[1]/td[1]").inner_text(), page.frame_locator("iframe").locator("xpath=/html/body/div[1]/span[2]/table/tbody/tr[1]/td[6]/span").inner_text())
        stock_screen_instance6=stock_screen_details6((page.frame_locator("iframe")).locator("xpath=/html/body/div[1]/span[2]/table/tbody/tr[2]/td[1]").inner_text(), page.frame_locator("iframe").locator("xpath=/html/body/div[1]/span[2]/table/tbody/tr[2]/td[2]/span").inner_text())
        stock_screen_instance7=stock_screen_details7((page.frame_locator("iframe")).locator("xpath=/html/body/div[1]/span[2]/table/tbody/tr[2]/td[1]").inner_text(), page.frame_locator("iframe").locator("xpath=/html/body/div[1]/span[2]/table/tbody/tr[2]/td[3]/span").inner_text())
        stock_screen_instance8=stock_screen_details8((page.frame_locator("iframe")).locator("xpath=/html/body/div[1]/span[2]/table/tbody/tr[2]/td[1]").inner_text(), page.frame_locator("iframe").locator("xpath=/html/body/div[1]/span[2]/table/tbody/tr[2]/td[4]/span").inner_text())
        stock_screen_instance9=stock_screen_details9((page.frame_locator("iframe")).locator("xpath=/html/body/div[1]/span[2]/table/tbody/tr[2]/td[1]").inner_text(), page.frame_locator("iframe").locator("xpath=/html/body/div[1]/span[2]/table/tbody/tr[2]/td[5]/span").inner_text())
        stock_screen_instance10=stock_screen_details10((page.frame_locator("iframe")).locator("xpath=/html/body/div[1]/span[2]/table/tbody/tr[2]/td[1]").inner_text(), page.frame_locator("iframe").locator("xpath=/html/body/div[1]/span[2]/table/tbody/tr[2]/td[6]/span").inner_text())
        stock_screen_instance11=stock_screen_details11((page.frame_locator("iframe")).locator("xpath=/html/body/div[1]/span[2]/table/tbody/tr[3]/td[1]").inner_text(), page.frame_locator("iframe").locator("xpath=/html/body/div[1]/span[2]/table/tbody/tr[3]/td[2]/span").inner_text())
        stock_screen_instance12=stock_screen_details12((page.frame_locator("iframe")).locator("xpath=/html/body/div[1]/span[2]/table/tbody/tr[3]/td[1]").inner_text(), page.frame_locator("iframe").locator("xpath=/html/body/div[1]/span[2]/table/tbody/tr[3]/td[3]/span").inner_text())
        stock_screen_instance13=stock_screen_details13((page.frame_locator("iframe")).locator("xpath=/html/body/div[1]/span[2]/table/tbody/tr[3]/td[1]").inner_text(), page.frame_locator("iframe").locator("xpath=/html/body/div[1]/span[2]/table/tbody/tr[3]/td[4]/span").inner_text())
        stock_screen_instance14=stock_screen_details14((page.frame_locator("iframe")).locator("xpath=/html/body/div[1]/span[2]/table/tbody/tr[3]/td[1]").inner_text(), page.frame_locator("iframe").locator("xpath=/html/body/div[1]/span[2]/table/tbody/tr[3]/td[5]/span").inner_text())
        stock_screen_instance15=stock_screen_details15((page.frame_locator("iframe")).locator("xpath=/html/body/div[1]/span[2]/table/tbody/tr[3]/td[1]").inner_text(), page.frame_locator("iframe").locator("xpath=/html/body/div[1]/span[2]/table/tbody/tr[3]/td[6]/span").inner_text())
        stock_screen_instance16=stock_screen_details16((page.frame_locator("iframe")).locator("xpath=/html/body/div[1]/span[2]/table/tbody/tr[4]/td[1]").inner_text(), page.frame_locator("iframe").locator("xpath=/html/body/div[1]/span[2]/table/tbody/tr[4]/td[2]/span").inner_text())
        stock_screen_instance17=stock_screen_details17((page.frame_locator("iframe")).locator("xpath=/html/body/div[1]/span[2]/table/tbody/tr[4]/td[1]").inner_text(), page.frame_locator("iframe").locator("xpath=/html/body/div[1]/span[2]/table/tbody/tr[4]/td[3]/span").inner_text())
        stock_screen_instance18=stock_screen_details18((page.frame_locator("iframe")).locator("xpath=/html/body/div[1]/span[2]/table/tbody/tr[4]/td[1]").inner_text(), page.frame_locator("iframe").locator("xpath=/html/body/div[1]/span[2]/table/tbody/tr[4]/td[4]/span").inner_text())
        stock_screen_instance19=stock_screen_details19((page.frame_locator("iframe")).locator("xpath=/html/body/div[1]/span[2]/table/tbody/tr[4]/td[1]").inner_text(), page.frame_locator("iframe").locator("xpath=/html/body/div[1]/span[2]/table/tbody/tr[4]/td[5]/span").inner_text())
        stock_screen_instance20=stock_screen_details20((page.frame_locator("iframe")).locator("xpath=/html/body/div[1]/span[2]/table/tbody/tr[4]/td[1]").inner_text(), page.frame_locator("iframe").locator("xpath=/html/body/div[1]/span[2]/table/tbody/tr[4]/td[6]/span").inner_text())
        stock_screen_instance21=stock_screen_details21((page.frame_locator("iframe")).locator("xpath=/html/body/div[1]/span[2]/table/tbody/tr[5]/td[1]").inner_text(), page.frame_locator("iframe").locator("xpath=/html/body/div[1]/span[2]/table/tbody/tr[5]/td[2]/span").inner_text())
        stock_screen_instance22=stock_screen_details22((page.frame_locator("iframe")).locator("xpath=/html/body/div[1]/span[2]/table/tbody/tr[5]/td[1]").inner_text(), page.frame_locator("iframe").locator("xpath=/html/body/div[1]/span[2]/table/tbody/tr[5]/td[3]/span").inner_text())
        stock_screen_instance23=stock_screen_details23((page.frame_locator("iframe")).locator("xpath=/html/body/div[1]/span[2]/table/tbody/tr[5]/td[1]").inner_text(), page.frame_locator("iframe").locator("xpath=/html/body/div[1]/span[2]/table/tbody/tr[5]/td[4]/span").inner_text())
        stock_screen_instance24=stock_screen_details24((page.frame_locator("iframe")).locator("xpath=/html/body/div[1]/span[2]/table/tbody/tr[5]/td[1]").inner_text(), page.frame_locator("iframe").locator("xpath=/html/body/div[1]/span[2]/table/tbody/tr[5]/td[5]/span").inner_text())
        stock_screen_instance25=stock_screen_details25((page.frame_locator("iframe")).locator("xpath=/html/body/div[1]/span[2]/table/tbody/tr[5]/td[1]").inner_text(), page.frame_locator("iframe").locator("xpath=/html/body/div[1]/span[2]/table/tbody/tr[5]/td[6]/span").inner_text())
        stock_screen_instance26=stock_screen_details26((page.frame_locator("iframe")).locator("xpath=/html/body/div[1]/span[2]/table/tbody/tr[6]/td[1]").inner_text(), page.frame_locator("iframe").locator("xpath=/html/body/div[1]/span[2]/table/tbody/tr[6]/td[2]/span").inner_text())
        stock_screen_instance27=stock_screen_details27((page.frame_locator("iframe")).locator("xpath=/html/body/div[1]/span[2]/table/tbody/tr[6]/td[1]").inner_text(), page.frame_locator("iframe").locator("xpath=/html/body/div[1]/span[2]/table/tbody/tr[6]/td[3]/span").inner_text())
        stock_screen_instance28=stock_screen_details28((page.frame_locator("iframe")).locator("xpath=/html/body/div[1]/span[2]/table/tbody/tr[6]/td[1]").inner_text(), page.frame_locator("iframe").locator("xpath=/html/body/div[1]/span[2]/table/tbody/tr[6]/td[4]/span").inner_text())
        stock_screen_instance29=stock_screen_details29((page.frame_locator("iframe")).locator("xpath=/html/body/div[1]/span[2]/table/tbody/tr[6]/td[1]").inner_text(), page.frame_locator("iframe").locator("xpath=/html/body/div[1]/span[2]/table/tbody/tr[6]/td[5]/span").inner_text())
        stock_screen_instance30=stock_screen_details30((page.frame_locator("iframe")).locator("xpath=/html/body/div[1]/span[2]/table/tbody/tr[6]/td[1]").inner_text(), page.frame_locator("iframe").locator("xpath=/html/body/div[1]/span[2]/table/tbody/tr[6]/td[6]/span").inner_text())
        stock_screen_instance31=stock_screen_details31((page.frame_locator("iframe")).locator("xpath=/html/body/div[1]/span[2]/table/tbody/tr[7]/td[1]").inner_text(), page.frame_locator("iframe").locator("xpath=/html/body/div[1]/span[2]/table/tbody/tr[7]/td[2]/span").inner_text())
        stock_screen_instance32=stock_screen_details32((page.frame_locator("iframe")).locator("xpath=/html/body/div[1]/span[2]/table/tbody/tr[7]/td[1]").inner_text(), page.frame_locator("iframe").locator("xpath=/html/body/div[1]/span[2]/table/tbody/tr[7]/td[3]/span").inner_text())
        stock_screen_instance33=stock_screen_details33((page.frame_locator("iframe")).locator("xpath=/html/body/div[1]/span[2]/table/tbody/tr[7]/td[1]").inner_text(), page.frame_locator("iframe").locator("xpath=/html/body/div[1]/span[2]/table/tbody/tr[7]/td[4]/span").inner_text())
        stock_screen_instance34=stock_screen_details34((page.frame_locator("iframe")).locator("xpath=/html/body/div[1]/span[2]/table/tbody/tr[7]/td[1]").inner_text(), page.frame_locator("iframe").locator("xpath=/html/body/div[1]/span[2]/table/tbody/tr[7]/td[5]/span").inner_text())
        stock_screen_instance35=stock_screen_details35((page.frame_locator("iframe")).locator("xpath=/html/body/div[1]/span[2]/table/tbody/tr[7]/td[1]").inner_text(), page.frame_locator("iframe").locator("xpath=/html/body/div[1]/span[2]/table/tbody/tr[7]/td[6]/span").inner_text())


        print(stock_sreen_instance1.name1, stock_sreen_instance1.ratio1)
        exlist27=[]
        exlist27.append(stock_sreen_instance1.name1)
        exlist27.append(stock_sreen_instance1.ratio1)
        print(exlist27)
        expectedSS1=['Market Cap', 'Micro']
        if expectedSS1==exlist27:
            print('true')
        else:
            print('false')

        print(stock_sreen_instance2.name2, stock_sreen_instance2.ratio2)
        exlist28=[]
        exlist28.append(stock_sreen_instance2.name2)
        exlist28.append(stock_sreen_instance2.ratio2)
        print(exlist28)
        expectedSS2=['Market Cap', 'Small']
        if expectedSS2==exlist28:
            print('true')
        else:
            print('false')

        print(stock_screen_instance3.name3, stock_screen_instance3.ratio3)
        exlist29=[]
        exlist29.append(stock_screen_instance3.name3)
        exlist29.append(stock_screen_instance3.ratio3)
        print(exlist29)
        expectedSS3=['Market Cap', 'Mid']
        if expectedSS3==exlist29:
            print('true')
        else:
            print('false')

        print(stock_screen_instance4.name4, stock_screen_instance4.ratio4)
        exlist30=[]
        exlist30.append(stock_screen_instance4.name4)
        exlist30.append(stock_screen_instance4.ratio4)
        print(exlist30)
        expectedSS4=['Market Cap', 'Large']
        if expectedSS4==exlist30:
            print('true')
        else:
            print('false')
    
        print(stock_screen_instance5.name5, stock_screen_instance5.ratio5)
        exlist31=[]
        exlist31.append(stock_screen_instance5.name5)
        exlist31.append(stock_screen_instance5.ratio5)
        print(exlist31)
        expectedSS5=['Market Cap', 'Mega']
        if expectedSS5==exlist31:
            print('true')
        else:
            print('false')

        print(stock_screen_instance6.name6, stock_screen_instance6.ratio6)
        exlist32=[]
        exlist32.append(stock_screen_instance6.name6)
        exlist32.append(stock_screen_instance6.ratio6)
        print(exlist32)
        expectedSS6=['P/E Ratio', '<5']
        if expectedSS6==exlist32:
            print('true')
        else:
            print('false')

        print(stock_screen_instance7.name7, stock_screen_instance7.ratio7)
        exlist33=[]
        exlist33.append(stock_screen_instance7.name7)
        exlist33.append(stock_screen_instance7.ratio7)
        print(exlist33)
        expectedSS7=['P/E Ratio', '5 to 10']
        if expectedSS7==exlist33:
            print('true')
        else:
            print('false')

        print(stock_screen_instance8.name8, stock_screen_instance8.ratio8)
        exlist34=[]
        exlist34.append(stock_screen_instance8.name8)
        exlist34.append(stock_screen_instance8.ratio8)
        print(exlist34)
        expectedSS8=['P/E Ratio', '10 to 20']
        if expectedSS8==exlist34:
            print('true')
        else:
            print('false')

        print(stock_screen_instance9.name9, stock_screen_instance9.ratio9)
        exlist35=[]
        exlist35.append(stock_screen_instance9.name9)
        exlist35.append(stock_screen_instance9.ratio9)
        print(exlist35)
        expectedSS9=['P/E Ratio', '20 to 30']
        if expectedSS9==exlist35:
            print('true')
        else:
            print('false')

        print(stock_screen_instance10.name10, stock_screen_instance10.ratio10)
        exlist36=[]
        exlist36.append(stock_screen_instance10.name10)
        exlist36.append(stock_screen_instance10.ratio10)
        print(exlist36)
        expectedSS10=['P/E Ratio', '>30']
        if expectedSS10==exlist36:
            print('true')
        else:
            print('false')

        print(stock_screen_instance11.name11, stock_screen_instance11.ratio11)
        exlist37=[]
        exlist37.append(stock_screen_instance11.name11)
        exlist37.append(stock_screen_instance11.ratio11)
        print(exlist37)
        expectedSS11=['Div Yield', '<1%']
        if expectedSS11==exlist37:
            print('true')
        else:
            print('false')

        print(stock_screen_instance12.name12, stock_screen_instance12.ratio12)
        exlist38=[]
        exlist38.append(stock_screen_instance12.name12)
        exlist38.append(stock_screen_instance12.ratio12)
        print(exlist38)
        expectedSS12=['Div Yield', '1% to 3%']
        if expectedSS12==exlist38:
            print('true')
        else:
            print('false')

        print(stock_screen_instance13.name13, stock_screen_instance13.ratio13)
        exlist39=[]
        exlist39.append(stock_screen_instance13.name13)
        exlist39.append(stock_screen_instance13.ratio13)
        print(exlist39)
        expectedSS13=['Div Yield', '3% to 5%']
        if expectedSS13==exlist39:
            print('true')
        else:
            print('false')

        print(stock_screen_instance14.name14, stock_screen_instance14.ratio14)
        exlist40=[]
        exlist40.append(stock_screen_instance14.name14)
        exlist40.append(stock_screen_instance14.ratio14)
        print(exlist40)
        expectedSS14=['Div Yield', '5% to 10%']
        if expectedSS14==exlist40:
            print('true')
        else:
            print('false')

        print(stock_screen_instance15.name15, stock_screen_instance15.ratio15)
        exlist41=[]
        exlist41.append(stock_screen_instance15.name15)
        exlist41.append(stock_screen_instance15.ratio15)
        print(exlist41)
        expectedSS15=['Div Yield', '>10%']
        if expectedSS15==exlist41:
            print('true')
        else:
            print('false')

        print(stock_screen_instance16.name16, stock_screen_instance16.ratio16)
        exlist42=[]
        exlist42.append(stock_screen_instance16.name16)
        exlist42.append(stock_screen_instance16.ratio16)
        print(exlist42)
        expectedSS16=['MA 10', '<-20%']
        if expectedSS16==exlist42:
            print('true')
        else:
            print('false')

        print(stock_screen_instance17.name17, stock_screen_instance17.ratio17)
        exlist43=[]
        exlist43.append(stock_screen_instance17.name17)
        exlist43.append(stock_screen_instance17.ratio17)
        print(exlist43)
        expectedSS17=['MA 10', '-20% to -5%']
        if expectedSS17==exlist43:
            print('true')
        else:
            print('false')

        print(stock_screen_instance18.name18, stock_screen_instance18.ratio18)
        exlist44=[]
        exlist44.append(stock_screen_instance18.name18)
        exlist44.append(stock_screen_instance18.ratio18)
        print(exlist44)
        expectedSS18=['MA 10', '+/-5%']
        if expectedSS18==exlist44:
            print('true')
        else:
            print('false')

        print(stock_screen_instance19.name19, stock_screen_instance19.ratio19)     
        exlist45=[]
        exlist45.append(stock_screen_instance19.name19)
        exlist45.append(stock_screen_instance19.ratio19)
        print(exlist45)
        expectedSS19=['MA 10', '5% to 20%']
        if expectedSS19==exlist45:
            print('true')
        else:
            print('false')

        print(stock_screen_instance20.name20, stock_screen_instance20.ratio20)
        exlist46=[]
        exlist46.append(stock_screen_instance20.name20)
        exlist46.append(stock_screen_instance20.ratio20)
        print(exlist46)
        expectedSS20=['MA 10', '>20%']
        if expectedSS20==exlist46:
            print('true')
        else:
            print('false')

        print(stock_screen_instance21.name21, stock_screen_instance21.ratio21)   
        exlist47=[]
        exlist47.append(stock_screen_instance21.name21)
        exlist47.append(stock_screen_instance21.ratio21)
        print(exlist47)
        expectedSS21=['RSI9', '<5']
        if expectedSS21==exlist47:
            print('true')
        else:
            print('false')

        print(stock_screen_instance22.name22, stock_screen_instance22.ratio22)
        exlist48=[]
        exlist48.append(stock_screen_instance22.name22)
        exlist48.append(stock_screen_instance22.ratio22)
        print(exlist48)
        expectedSS22=['RSI9', '5 to 10']
        if expectedSS22==exlist48:
            print('true')
        else:
            print('false')

        print(stock_screen_instance23.name23, stock_screen_instance23.ratio23)
        exlist49=[]
        exlist49.append(stock_screen_instance23.name23)
        exlist49.append(stock_screen_instance23.ratio23)
        print(exlist49)
        expectedSS23=['RSI9', '10 to 30']
        if expectedSS23==exlist49:
            print('true')
        else:
            print('false')

        print(stock_screen_instance24.name24, stock_screen_instance24.ratio24)
        exlist50=[]
        exlist50.append(stock_screen_instance24.name24)
        exlist50.append(stock_screen_instance24.ratio24)
        print(exlist50)
        expectedSS24=['RSI9', '30 to 70']
        if expectedSS24==exlist50:
            print('true')
        else:
            print('false')

        print(stock_screen_instance25.name25, stock_screen_instance25.ratio25)
        exlist51=[]
        exlist51.append(stock_screen_instance25.name25)
        exlist51.append(stock_screen_instance25.ratio25)
        print(exlist51)
        expectedSS25=['RSI9', '>70%']
        if expectedSS25==exlist51:
            print('true')
        else:
            print('false')

        print(stock_screen_instance26.name26, stock_screen_instance26.ratio26)
        exlist52=[]
        exlist52.append(stock_screen_instance26.name26)
        exlist52.append(stock_screen_instance26.ratio26)
        print(exlist52)
        expectedSS26=['7D Price Range', '<-50%']
        if expectedSS26==exlist52:
            print('true')
        else:
            print('false')

        print(stock_screen_instance27.name27, stock_screen_instance27.ratio27)
        exlist53=[]
        exlist53.append(stock_screen_instance27.name27)
        exlist53.append(stock_screen_instance27.ratio27)
        print(exlist53)
        expectedSS27=['7D Price Range', '-50% to -10%']
        if expectedSS27==exlist53:
            print('true')
        else:
            print('false')

        print(stock_screen_instance28.name28, stock_screen_instance28.ratio28)
        exlist54=[]
        exlist54.append(stock_screen_instance28.name28)
        exlist54.append(stock_screen_instance28.ratio28)
        print(exlist54)
        expectedSS28=['7D Price Range', '+/-10%']
        if expectedSS28==exlist54:
            print('true')
        else:
            print('false')

        print(stock_screen_instance29.name29, stock_screen_instance29.ratio29)
        exlist55=[]
        exlist55.append(stock_screen_instance29.name29)
        exlist55.append(stock_screen_instance29.ratio29)
        print(exlist55)
        expectedSS29=['7D Price Range', '10% to 50%']
        if expectedSS29==exlist55:
            print('true')
        else:
            print('false')

        print(stock_screen_instance30.name30, stock_screen_instance30.ratio30)
        exlist56=[]
        exlist56.append(stock_screen_instance30.name30)
        exlist56.append(stock_screen_instance30.ratio30)
        print(exlist56)
        expectedSS30=['7D Price Range', '>50%']
        if expectedSS30==exlist56:
            print('true')
        else:
            print('false')

        print(stock_screen_instance31.name31, stock_screen_instance31.ratio31)    
        exlist57=[]
        exlist57.append(stock_screen_instance31.name31)
        exlist57.append(stock_screen_instance31.ratio31)
        print(exlist57)
        expectedSS31=['52W Price Range', '<-50%']
        if expectedSS31==exlist57:
            print('true')
        else:
            print('false')

        print(stock_screen_instance32.name32, stock_screen_instance32.ratio32)
        exlist58=[]
        exlist58.append(stock_screen_instance32.name32)
        exlist58.append(stock_screen_instance32.ratio32)
        print(exlist58)
        expectedSS32=['52W Price Range', '-50% to -10%']
        if expectedSS32==exlist58:
            print('true')
        else:
            print('false')

        print(stock_screen_instance33.name33, stock_screen_instance33.ratio33)
        exlist59=[]
        exlist59.append(stock_screen_instance33.name33)
        exlist59.append(stock_screen_instance33.ratio33)
        print(exlist59)
        expectedSS33=['52W Price Range', '+/-10%']
        if expectedSS33==exlist59:
            print('true')
        else:
            print('false')

        print(stock_screen_instance34.name34, stock_screen_instance34.ratio34)
        exlist60=[]
        exlist60.append(stock_screen_instance34.name34)
        exlist60.append(stock_screen_instance34.ratio34)
        print(exlist60)
        expectedSS34=['52W Price Range', '10% to 50%']
        if expectedSS34==exlist60:
            print('true')
        else:
            print('false')

        print(stock_screen_instance35.name35, stock_screen_instance35.ratio35)
        exlist61=[]
        exlist61.append(stock_screen_instance35.name35)
        exlist61.append(stock_screen_instance35.ratio35)
        print(exlist61)
        expectedSS35=['52W Price Range', '>50%']
        if expectedSS35==exlist61:
            print('true')
        else:
            print('false')

        print('pass Stock_Screener')

    Stock_Screener()

    def Stock_Screener_main():
        
        for i in range(1,42):
            page.frame_locator("iframe").locator(f"xpath=/html/body/div[1]/table/tbody/tr/td[1]/div/select/option[{i}]").click()
            x=page.frame_locator("iframe").locator(f"xpath=/html/body/div[1]/table/tbody/tr/td[1]/div/select/option[{i}]").inner_text()
            print(x)
            exlist62=[]
            exlist62.append(x)
            print(exlist62)
            expectedSSM1=['Conglomerates']
            if exlist62==expectedSSM1:
                print('true')
            else:
                print('false')
            expectedSSM2=['Automobiles']
            if exlist62==expectedSSM2:
                print('true')
            else:
                print('false')
            expectedSSM3=['Food & Beverages']
            if exlist62==expectedSSM3:
                print('true')
            else:
                print('false')
            expectedSSM4=['Household & Personal Products']
            if exlist62==expectedSSM4:
                print('true')
            else:
                print('false')
            expectedSSM5=['Household Durables']
            if exlist62==expectedSSM5:
                print('true')
            else:
                print('false')
            expectedSSM6=['Leisure Equipment & Products']
            if exlist62==expectedSSM6:
                print('true')
            else:
                print('false')
            expectedSSM7=['Textiles, Apparel & Luxury Goods']
            if exlist62==expectedSSM7:
                print('true')
            else:
                print('false')
            expectedSSM8=['Agricultural Products']
            if exlist62==expectedSSM8:
                print('true')
            else:
                print('false')
            expectedSSM9=['Coal']
            if exlist62==expectedSSM9:
                print('true')
            else:
                print('false')
            expectedSSM10=['Oil & Gas']
            if exlist62==expectedSSM10:
                print('true')
            else:
                print('false')
            expectedSSM11=['Banks']
            if exlist62==expectedSSM11:
                print('true')
            else:
                print('false')
            expectedSSM12=['Diversified Financial Services']
            if exlist62==expectedSSM12:
                print('true')
            else:
                print('false')
            expectedSSM13=['Insurance']
            if exlist62==expectedSSM13:
                print('true')
            else:
                print('false')
            expectedSSM14=['Health Care Equipment & Services']
            if exlist62==expectedSSM14:
                print('true')
            else:
                print('false')
            expectedSSM15=['Pharmaceuticals & Biotechnology']
            if exlist62==expectedSSM15:
                print('true')
            else:
                print('false')
            expectedSSM16=['Industrial Goods']
            if exlist62==expectedSSM16:
                print('true')
            else:
                print('false')
            expectedSSM17=['Industrial Machinery & Equipment']
            if exlist62==expectedSSM17:
                print('true')
            else:
                print('false')
            expectedSSM18=['Semiconductors']
            if exlist62==expectedSSM18:
                print('true')
            else:
                print('false')
            expectedSSM19=['Software & Services']
            if exlist62==expectedSSM19:
                print('true')
            else:
                print('false')
            expectedSSM20=['IT Hardware & Equipment']
            if exlist62==expectedSSM20:
                print('true')
            else:
                print('false')
            expectedSSM21=['Chemicals']
            if exlist62==expectedSSM21:
                print('true')
            else:
                print('false')
            expectedSSM22=['Construction Materials']
            if exlist62==expectedSSM22:
                print('true')
            else:
                print('false')
            expectedSSM23=['Containers & Packaging']
            if exlist62==expectedSSM23:
                print('true')
            else:
                print('false')
            expectedSSM24=['Metals & Mining']
            if exlist62==expectedSSM24:
                print('true')
            else:
                print('false')
            expectedSSM25=['Paper & Forest Products']
            if exlist62==expectedSSM25:
                print('true')
            else:
                print('false')
            expectedSSM26=['Gold & Precious Metals']
            if exlist62==expectedSSM26:
                print('true')
            else:
                print('false')
            expectedSSM27=['Construction']
            if exlist62==expectedSSM27:
                print('true')
            else:
                print('false')
            expectedSSM28=['Properties']
            if exlist62==expectedSSM28:
                print('true')
            else:
                print('false')
            expectedSSM29=['Support Services']
            if exlist62==expectedSSM29:
                print('true')
            else:
                print('false')
            expectedSSM30=['Media & Entertainment']
            if exlist62==expectedSSM30:
                print('true')
            else:
                print('false')
            expectedSSM31=['Retailing']
            if exlist62==expectedSSM31:
                print('true')
            else:
                print('false')
            expectedSSM32=['Hotels, Restaurants & Leisure']
            if exlist62==expectedSSM32:
                print('true')
            else:
                print('false')
            expectedSSM33=['Transportation']
            if exlist62==expectedSSM33:
                print('true')
            else:
                print('false')
            expectedSSM34=['Telecommunications']
            if exlist62==expectedSSM34:
                print('true')
            else:
                print('false')
            expectedSSM35=['Utilities']
            if exlist62==expectedSSM35:
                print('true')
            else:
                print('false')
            expectedSSM36=['Exchange Traded Funds']
            if exlist62==expectedSSM36:
                print('true')
            else:
                print('false')
            expectedSSM37=['Real Estate Investment Trusts']
            if exlist62==expectedSSM37:
                print('true')
            else:
                print('false')
            expectedSSM38=['Other Unit Trusts/Mutual Funds']
            if exlist62==expectedSSM38:
                print('true')
            else:
                print('false')
            expectedSSM39=['Leveraged and Inverse Products']
            if exlist62==expectedSSM39:
                print('true')
            else:
                print('false')
            expectedSSM40=['Special Purpose Acquisition Company']
            if exlist62==expectedSSM40:
                print('true')
            else:
                print('false')
            expectedSSM41=['Specialist Technology'] 
            if exlist62==expectedSSM41:
                print('true')   
            else:
                print('false')
            

            y=page.frame_locator("iframe").locator("xpath=/html/body/div[1]/table/tbody/tr/td[2]/div").inner_text()  #left column
            print(y)
            exlist63=[]
            exlist63.append(y)
            print(exlist63)
            expectedSSMM1=[' Conglomerates']
            if exlist63==expectedSSMM1:
                print('true')
            else:
                print('false')
            expectedSSMM2=[' Automobile Manufacturers\n Auto Parts & Equipment\n Tires & Rubber']
            if exlist63==expectedSSMM2:
                print('true')
            else:
                print('false')
            expectedSSMM3=[' Packaged Foods\n Beverages (Alcoholic)\n Beverages (Non-alcoholic)\n Dairy Products\n Food Additives']
            if exlist63==expectedSSMM3:
                print('true')
            else:
                print('false')
            expectedSSMM4=[" Household Products\n Personal Products\n Optical Products\n Children's and Infant Products\n Beauty & Toiletries Products and Services"]
            if exlist63==expectedSSMM4:
                print('true')
            else:
                print('false')
            expectedSSMM5=[' Consumer Electronics\n Household Appliances\n Housewares & Specialties\n Home Furnishings\n Lighting Products']
            if exlist63==expectedSSMM5:
                print('true')
            else:
                print('false')
            expectedSSMM6=[' Leisure Products\n Toys']
            if exlist63==expectedSSMM6:
                print('true')
            else:
                print('false')
            expectedSSMM7=[' Apparels & Accessories\n Footwear\n Textiles\n Watch & Jewellery\n Sportswear\n Leather Products']
            if exlist63==expectedSSMM7:
                print('true')
            else:
                print('false')
            expectedSSMM8=[' Poultry, Meat and Seafood\n Agricultural Products\n Animal Feeds']
            if exlist63==expectedSSMM8:
                print('true')
            else:
                print('false')
            expectedSSMM9=[' Coal Mining\n Coal Trading\n Coking Coal Mining']
            if exlist63==expectedSSMM9:
                print('true')
            else:
                print('false')
            expectedSSMM10=[' Integrated Oil & Gas\n Oil & Gas Equipment & Services\n Oil & Gas Exploration & Production\n Oil & Gas Refining and Marketing\n Oil & Gas Storage & Transportation']    
            if exlist63==expectedSSMM10:
                print('true')
            else:
                print('false')
            expectedSSMM11=[' Diversified Banks']
            if exlist63==expectedSSMM11:
                print('true')
            else:
                print('false')
            expectedSSMM12=[' Consumer Finance & Money Lending\n Investment Banking & Brokerage\n Investment Holdings & Assets Management\n Investment Companies\n Other Diversified Financial Services']
            if exlist63==expectedSSMM12:
                print('true')
            else:
                print('false')
            expectedSSMM13=[' Life & Health Insurance\n Multi-line Insurance\n Property & Casualty Insurance']
            if exlist63==expectedSSMM13:
                print('true')
            else:
                print('false')
            expectedSSMM14=[' Health Care Equipment\n Health Care Services\n Health Care Supplies']
            if exlist63==expectedSSMM14:
                print('true')
            else:
                print('false')
            expectedSSMM15=[' Biotechnology - Pharmaceuticals\n Pharmaceuticals\n Biotechnology - Medical Devices\n Biotechnology - Supplies & Services']
            if exlist63==expectedSSMM15:
                print('true')
            else:
                print('false')
            expectedSSMM16=[' Electrical Components & Equipment\n Printed Circuit Boards\n Battery Products\n Glass Products\n Liquid Crystal Displays\n Environmental Goods\n Solar Products\n Cigarette Products']
            if exlist63==expectedSSMM16:
                print('true')
            else:
                print('false')
            expectedSSMM17=[' Heavy Electrical Equipment\n Construction & Farm Machinery & Heavy Trucks\n Industrial Machinery\n Shipbuilding\n Industrial Conglomerates']
            if exlist63==expectedSSMM17:
                print('true')
            else:
                print('false')
            expectedSSMM18=[' Semiconductors & Semiconductor Equipment']
            if exlist63==expectedSSMM18:
                print('true')
            else:
                print('false')
            expectedSSMM19=[' e-Commerce & Internet Services\n IT Consulting & Other Services\n Application Software\n Gaming Software\n Systems Software']
            if exlist63==expectedSSMM19:
                print('true')
            else:
                print('false')
            expectedSSMM20=[' Telecommunications & Networking Equipment\n Computer Hardware\n Computer Storage & Peripherals\n Electronic Equipment & Instruments\n Electronic Components\n Smartphone\n IT Products Distributors']    
            if exlist63==expectedSSMM20:
                print('true')
            else:
                print('false')
            expectedSSMM21=[' Diversified Chemicals\n Fertilizers & Agricultural Chemicals']
            if exlist63==expectedSSMM21:
                print('true')
            else:
                print('false')
            expectedSSMM22=[' Construction Materials']
            if exlist62==expectedSSMM22:
                print('true')
            else:
                print('false')
            expectedSSMM23=[' Metal & Glass & Plastic Packaging\n Paper Packaging']
            if exlist63==expectedSSMM23:
                print('true')
            else:
                print('false')
            expectedSSMM24=[' Aluminum\n Diversified Metals & Minerals\n Iron & Steel']
            if exlist63==expectedSSMM24:
                print('true')
            else:
                print('false')
            expectedSSMM25=[' Forest Product\n Paper Products']
            if exlist63==expectedSSMM25:
                print('true')
            else:
                print('false')
            expectedSSMM26=[' Gold & Precious Metals']
            if exlist63==expectedSSMM26:
                print('true')
            else:
                print('false')
            expectedSSMM27=[' Construction & Engineering\n Building Construction']
            if exlist63==expectedSSMM27:
                print('true')
            else:
                print('false')
            expectedSSMM28=[' Property Conglomerate\n Property Investments\n Property Service and Management\n Property Development']
            if exlist63==expectedSSMM28:
                print('true')
            else:
                print('false')
            expectedSSMM29=[' Funeral Services\n Commercial Printing\n Environmental & Facilities Services\n Education Services\n Commercial & Professional Services\n Security & Alarm Services']    
            if exlist63==expectedSSMM29:
                print('true')
            else:
                print('false')
            expectedSSMM30=[' Advertising\n Movies & Entertainment\n Publishing\n TV & Broadcasting']
            if exlist63==expectedSSMM30:
                print('true')
            else:
                print('false')
            expectedSSMM31=[' Apparel, Accessories & Luxury Goods Retail\n Automotive Retail\n Department Stores\n Hypermarkets, Supermarkets & Convenience Stores\n Household Appliances Retail\n Watch & Jewellery Retail\n Beauty & Toiletries Products Retail']
            if exlist63==expectedSSMM31:
                print('true')
            else:
                print('false')
            expectedSSMM32=[' Hotels, Resorts & Cruise Lines\n Restaurants\n Tourism\n Diversified Tourism, Hotels & Restaurants\n Casinos & Gaming']
            if exlist63==expectedSSMM32:
                print('true')
            else:
                print('false')
            expectedSSMM33=[' Airlines\n Airport Services\n Highway Infrastructure\n Railway Infrastructure\n Infrastructure Conglomerates\n Marine\n Marine Ports & Services\n Air Freight & Logistics\n Trucking']
            if exlist63==expectedSSMM33:
                print('true')
            else:
                print('false')
            expectedSSMM34=[' Telecommunication Services\n Satellite Telecommunications']
            if exlist63==expectedSSMM34:
                print('true')
            else:
                print('false')
            expectedSSMM35=[' Electric Utilities\n Gas Utilities\n Water Utilities\n Multi-Utilities\n Environmental Utilities']
            if exlist63==expectedSSMM35:
                print('true')
            else:
                print('false')
            expectedSSMM36=[' Equity\n Fixed Income\n Commodity\n Money Market\n Multi-asset\n Virtual Asset']
            if exlist63==expectedSSMM36:
                print('true')
            else:
                print('false')
            expectedSSMM37=[" Diversified REIT's\n Office and Commercial REIT's"]
            if exlist63==expectedSSMM37:
                print('true')
            else:
                print('false')
            expectedSSMM38=[' Other Unit Trusts/Mutual Funds']
            if exlist63==expectedSSMM38:
                print('true')
            else:
                print('false')
            expectedSSMM39=[' Equity Leveraged\n Equity Inverse\n Fixed Income Leveraged\n Fixed Income Inverse\n Commodity Leveraged\n Commodity Inverse\n Money Market Leveraged\n Money Market Inverse\n Virtual Asset Leveraged\n Virtual Asset Inverse']
            if exlist63==expectedSSMM39:
                print('true')
            else:
                print('false')
            expectedSSMM40=[' Special Purpose Acquisition Company']
            if exlist63==expectedSSMM40:
                print('true')
            else:
                print('false')
            expectedSSMM41=[' 1Next-generation information technology\n Advanced hardware and software\n Advanced materials\n New energy and environmental protection\n New food and agriculture technologies']
            if exlist63==expectedSSMM41:
                print('true')
            else:
                print('false')
            
        print('pass')
        SSM1=page.frame_locator("iframe").locator("xpath=/html/body/div[1]/div[2]/div").inner_text()
        print(SSM1)
        expectedSSM1='Sector'
        assert SSM1==expectedSSM1, f'Check+{expectedSSM1}'
        SSM2=page.frame_locator("iframe").locator("xpath=/html/body/div[1]/table/thead/tr/th[1]").inner_text()
        print(SSM2)
        expectedSSM2='Main Sectors'
        assert SSM2==expectedSSM2, f'Check+{expectedSSM2}'
        SSM3=page.frame_locator("iframe").locator("xpath=/html/body/div[1]/table/thead/tr/th[2]").inner_text()
        print(SSM3)    
        expectedSSM3='Sub Sector(s)'
        assert SSM3==expectedSSM3, f'Check+{expectedSSM3}'
      
    Stock_Screener_main()

    def Sector_Performance():
        page.locator("xpath=/html/body/div/header[1]/div[1]/div[1]/button[3]").hover()   
        page.get_by_text("Sector Performance").click()
        
        SP3=page.frame_locator("iframe").locator("xpath=/html/body/div[1]/div/div/div/div/div/div[1]").inner_text()   #Fall >4%
        print(SP3)
        expectedSP3='Fall >4%'
        assert SP3==expectedSP3, f'Check+{expectedSP3}'

        SP4=page.frame_locator("iframe").locator("xpath=/html/body/div[1]/div/div/div/div/div/div[2]").inner_text()
        print(SP4)
        expectedSP4='Fall 2-4%'
        assert SP4==expectedSP4, f'Check+{expectedSP4}'

        SP5=page.frame_locator("iframe").locator("xpath=/html/body/div[1]/div/div/div/div/div/div[3]").inner_text()
        print(SP5)
        expectedSP5='Fall 0-2%'
        assert SP5==expectedSP5, f'Check+{expectedSP5}'

        SP6=page.frame_locator("iframe").locator("xpath=/html/body/div[1]/div/div/div/div/div/div[4]").inner_text()
        print(SP6)
        expectedSP6='Rise 0-2%'
        assert SP6==expectedSP6, f'Check+{expectedSP6}'

        SP7=page.frame_locator("iframe").locator("xpath=/html/body/div[1]/div/div/div/div/div/div[5]").inner_text()
        print(SP7)
        expectedSP7='Rise 2-4%'
        assert SP7==expectedSP7, f'Check+{expectedSP7}'

        SP8=page.frame_locator("iframe").locator("xpath=/html/body/div[1]/div/div/div/div/div/div[6]").inner_text()
        print(SP8)
        expectedSP8='Rise >4%'
        assert SP8==expectedSP8, f'Check+{expectedSP8}'

        SP9=page.frame_locator("iframe").get_by_text("Insurance").inner_html()   #must use .inner_html()
        print(SP9)
        expectedSP9='Insurance'
        assert SP9==expectedSP9, f'Check+{expectedSP9}'

        SP10=page.frame_locator("iframe").get_by_text("Exchange Traded Funds").inner_html()
        print(SP10)
        expectedSP10='Exchange Traded Funds'
        assert SP10==expectedSP10, f'Check+{expectedSP10}'

        SP11=page.frame_locator("iframe").get_by_text("IT Hardware & Equipment").inner_html()
        print(SP11)
        expectedSP11='IT Hardware &amp; Equipment'
        assert SP11==expectedSP11, f'Check+{expectedSP11}'

        SP12=page.frame_locator("iframe").get_by_text("Real Estate Investment Trusts").inner_html()
        print(SP12)
        expectedSP12='Real Estate Investment Trusts'
        assert SP12==expectedSP12, f'Check+{expectedSP12}'

        SP13=page.frame_locator("iframe").get_by_text("Semiconductors").inner_html()
        print(SP13)
        expectedSP13='Semiconductors'
        assert SP13==expectedSP13, f'Check+{expectedSP13}'

        SP14=page.frame_locator("iframe").get_by_text("Household & Personal Products").inner_html()
        print(SP14)
        expectedSP14='Household &amp; Personal Products'
        assert SP14==expectedSP14, f'Check+{expectedSP14}'

        SP15=page.frame_locator("iframe").get_by_text("Household Durables").inner_html()
        print(SP15)
        expectedSP15='Household Durables'
        assert SP15==expectedSP15, f'Check+{expectedSP15}'

        SP16=page.frame_locator("iframe").get_by_text("Automobiles").inner_html()
        print(SP16)
        expectedSP16='Automobiles'
        assert SP16==expectedSP16, f'Check+{expectedSP16}'

        SP17=page.frame_locator("iframe").get_by_text("Diversified Financial Services").inner_html()
        print(SP17)
        expectedSP17='Diversified Financial Services'
        assert SP17==expectedSP17, f'Check+{expectedSP17}'

        SP18=page.frame_locator("iframe").get_by_text("Industrial Machinery & Equipment").inner_html()
        print(SP18)
        expectedSP18='Industrial Machinery &amp; Equipment'
        assert SP18==expectedSP18, f'Check+{expectedSP18}'

        SP19=page.frame_locator("iframe").get_by_text("Support Services").inner_html()
        print(SP19)
        expectedSP19='Support Services'
        assert SP19==expectedSP19, f'Check+{expectedSP19}'

        SP20=page.frame_locator("iframe").get_by_text("Software & Services").inner_html()
        print(SP20)
        expectedSP20='Software &amp; Services'
        assert SP20==expectedSP20, f'Check+{expectedSP20}'

        SP21=page.frame_locator("iframe").get_by_text("Hotels, Restaurants & Leisure").inner_html()
        print(SP21)
        expectedSP21='Hotels, Restaurants &amp; Leisure'
        assert SP21==expectedSP21, f'Check+{expectedSP21}'

        SP22=page.frame_locator("iframe").get_by_text("Containers & Packaging").inner_html()
        print(SP22)
        expectedSP22='Containers &amp; Packaging'
        assert SP22==expectedSP22, f'Check+{expectedSP22}'

        SP23=page.frame_locator("iframe").get_by_text("Textiles, Apparel & Luxury Goods").inner_html()
        print(SP23)
        expectedSP23='Textiles, Apparel &amp; Luxury Goods'
        assert SP23==expectedSP23, f'Check+{expectedSP23}'

        SP24=page.frame_locator("iframe").get_by_text("Construction Materials").inner_html()
        print(SP24)
        expectedSP24='Construction Materials'
        assert SP24==expectedSP24, f'Check+{expectedSP24}'

        SP25=page.frame_locator("iframe").get_by_text("Conglomerates").inner_html()
        print(SP25)
        expectedSP25='Conglomerates'
        assert SP25==expectedSP25, f'Check+{expectedSP25}'

        SP26=page.frame_locator("iframe").get_by_text("Paper & Forest Products").inner_html()
        print(SP26)
        expectedSP26='Paper &amp; Forest Products'
        assert SP26==expectedSP26, f'Check+{expectedSP26}'

        SP27=page.frame_locator("iframe").get_by_text("Agricultural Products").inner_html()
        print(SP27)
        expectedSP27='Agricultural Products'
        assert SP27==expectedSP27, f'Check+{expectedSP27}'

        SP28=page.frame_locator("iframe").get_by_text("Telecommunications").inner_html()
        print(SP28)
        expectedSP28='Telecommunications'
        assert SP28==expectedSP28, f'Check+{expectedSP28}'

        SP29=page.frame_locator("iframe").get_by_text("Properties").inner_html()
        print(SP29)
        expectedSP29='Properties'
        assert SP29==expectedSP29, f'Check+{expectedSP29}'

        SP30=page.frame_locator("iframe").get_by_text("Transportation").inner_html()
        print(SP30)
        expectedSP30='Transportation'
        assert SP30==expectedSP30, f'Check+{expectedSP30}'
    
        SP31=page.frame_locator("iframe").get_by_text("Pharmaceuticals & Biotechnology").inner_html()
        print(SP31)
        expectedSP31='Pharmaceuticals &amp; Biotechnology'
        assert SP31==expectedSP31, f'Check+{expectedSP31}'

        SP32=page.frame_locator("iframe").get_by_text("Chemicals").inner_html()
        print(SP32)
        expectedSP32='Chemicals'
        assert SP32==expectedSP32, f'Check+{expectedSP32}'

        SP33=page.frame_locator("iframe").get_by_text("Health Care Equipment & Services").inner_html()
        print(SP33)
        expectedSP33='Health Care Equipment &amp; Services'
        assert SP33==expectedSP33, f'Check+{expectedSP33}'

        SP34=page.frame_locator("iframe").get_by_text("Coal").inner_html()
        print(SP34)
        expectedSP34='Coal'
        assert SP34==expectedSP34, f'Check+{expectedSP34}'

        SP35=page.frame_locator("iframe").get_by_text("Retailing").inner_html()
        print(SP35)
        expectedSP35='Retailing'
        assert SP35==expectedSP35, f'Check+{expectedSP35}'

        SP36=page.frame_locator("iframe").get_by_text("Industrial Goods").inner_html()
        print(SP36)
        expectedSP36='Industrial Goods'
        assert SP36==expectedSP36, f'Check+{expectedSP36}'

        SP37=page.frame_locator("iframe").get_by_text("Food & Beverages").inner_html()
        print(SP37)
        expectedSP37='Food &amp; Beverages'
        assert SP37==expectedSP37, f'Check+{expectedSP37}'

        SP38=page.frame_locator("iframe").get_by_text("Construction", exact=True).inner_html()
        print(SP38)
        expectedSP38='Construction'
        assert SP38==expectedSP38, f'Check+{expectedSP38}'

        SP39=page.frame_locator("iframe").get_by_text("Utilities").inner_html()
        print(SP39)
        expectedSP39='Utilities'
        assert SP39==expectedSP39, f'Check+{expectedSP39}'

        SP40=page.frame_locator("iframe").get_by_text("Metals & Mining").inner_html()
        print(SP40)
        expectedSP40='Metals &amp; Mining'
        assert SP40==expectedSP40, f'Check+{expectedSP40}'

        SP41=page.frame_locator("iframe").get_by_text("Leveraged and Inverse Products").inner_html()
        print(SP41)
        expectedSP41='Leveraged and Inverse Products'
        assert SP41==expectedSP41, f'Check+{expectedSP41}'

        SP42=page.frame_locator("iframe").get_by_text("Leisure Equipment & Products").inner_html()
        print(SP42)
        expectedSP42='Leisure Equipment &amp; Products'
        assert SP42==expectedSP42, f'Check+{expectedSP42}'

        SP43=page.frame_locator("iframe").get_by_text("Media & Entertainment").inner_html()
        print(SP43)
        expectedSP43='Media &amp; Entertainment'
        assert SP43==expectedSP43, f'Check+{expectedSP43}'

        SP44=page.frame_locator("iframe").get_by_text("Banks").inner_html()
        print(SP44)
        expectedSP44='Banks'
        assert SP44==expectedSP44, f'Check+{expectedSP44}'

        SP45=page.frame_locator("iframe").get_by_text("Oil & Gas").inner_html()
        print(SP45)
        expectedSP45='Oil &amp; Gas'
        assert SP45==expectedSP45, f'Check+{expectedSP45}'

        SP46=page.frame_locator("iframe").get_by_text("Gold & Precious Metals").inner_html()
        print(SP46)
        expectedSP46='Gold &amp; Precious Metals'
        assert SP46==expectedSP46, f'Check+{expectedSP46}'

        print('pass')




        # SP10=page.frame_locator("iframe").locator("xpath=/html/body/div[1]/div/div/svg/g[5]").inner_html()
        # print(SP10)


        #/html/body/div[1]/div/div/svg/g[5]

        #/html/body/div[1]/div/div/div/div/div/div[3]
        #/html/body/div[1]/div/div/div/div/div/div[4]
        #/html/body/div[1]/div/div/div/div/div/div[5]
        #/html/body/div[1]/div/div/div/div/div/div[6]


        # SP1=page.frame_locator("iframe").get_by_text("Fail >4%").inner_text()
        # print(SP1)

        # time.sleep(3)
        # for i in range(1,42):
        #     SP1=page.frame_locator("iframe").locator(f'path=/html/body/div[1]/div/div/svg/g[5]/text[{i}]/tspan').inner_text()
        #     print(SP1)

        #frame_locator("iframe").get_by_text("Gold & Precious Metals")
        # /html/body/div[1]/div/div/svg/g[5]/text[1]/tspan
        # /html/body/div[1]/div/div/svg/g[5]/text[2]/tspan
         # /html/body/div[1]/div/div/svg/g[5]/text[15]/tspan  

    Sector_Performance()

    def Sector_Comparison():
        page.locator("xpath=/html/body/div/header[1]/div[1]/div[1]/button[3]").hover()
        page.get_by_text("Sector Comparison").click()
    
        for i in range(1,42):
            x=page.frame_locator("iframe").locator(f"xpath=/html/body/div[1]/div[1]/table/tbody/tr/td[1]/div/select/option[{i}]").inner_text()
            print(x)
            page.frame_locator("iframe").locator(f"xpath=/html/body/div[1]/div[1]/table/tbody/tr/td[1]/div/select/option[{i}]").click()
            y=page.frame_locator("iframe").locator("xpath=/html/body/div[1]/div[1]/table/tbody/tr/td[2]/div/select").inner_text()
            print(y)

        SC2=page.frame_locator("iframe").locator("xpath=/html/body/div[1]/div[1]/div/div[1]/div[1]/span[1]").inner_text()
        print(SC2)
        expectedSC2='Select below stock(s) to compare'
        assert SC2==expectedSC2, f'Check+{expectedSC2}'
         
        SC3=page.frame_locator("iframe").locator("xpath=/html/body/div[1]/div[1]/div/div[1]/div[1]/span[2]/select").inner_text()
        print(SC3)
        expectedSC3=[]
        expectedSC3.append(SC3)
        print(expectedSC3)
        checkSC3=['Price & Valuation\nGrowth Trends\nFinancial Strength\nManagement Effectiveness\nDividend History']
        assert expectedSC3==checkSC3, f'Check+{checkSC3}'

        SC4=page.frame_locator("iframe").get_by_text("Stock Code").inner_text()
        print(SC4)
        expectedSC4='Stock Code'
        assert SC4==expectedSC4, f'Check+{expectedSC4}'

        SC5=page.frame_locator("iframe").get_by_text("Company Name").inner_text()
        print(SC5)
        expectedSC5='Company Name'
        assert SC5==expectedSC5, f'Check+{expectedSC5}'

        SC6=page.frame_locator("iframe").get_by_text("Nominal ($)").inner_text()
        print(SC6)
        expectedSC6='Nominal ($)'
        assert SC6==expectedSC6, f'Check+{expectedSC6}'

        SC7=page.frame_locator("iframe").get_by_text("Change ($)").inner_text()
        print(SC7)
        expectedSC7='Change ($)'
        assert SC7==expectedSC7, f'Check+{expectedSC7}'
    
        SC8=page.frame_locator("iframe").get_by_text("Day H/L ($)").inner_text()
        print(SC8)
        expectedSC8='Day H/L ($)'
        assert SC8==expectedSC8, f'Check+{expectedSC8}'

        SC9=page.frame_locator("iframe").get_by_text("52-wk H/L ($)").inner_text()
        print(SC9)
        expectedSC9='52-wk H/L ($)'
        assert SC9==expectedSC9, f'Check+{expectedSC9}'

        SC10=page.frame_locator("iframe").get_by_text("MktCap ($M)").inner_text()
        print(SC10)
        expectedSC10='MktCap ($M)'
        assert SC10==expectedSC10, f'Check+{expectedSC10}'

        SC11=page.frame_locator("iframe").get_by_text("Main Sectors").inner_text()
        print(SC11)
        expectedSC11='Main Sectors'
        assert SC11==expectedSC11, f'Check+{expectedSC11}'

        SC12=page.frame_locator("iframe").get_by_text("Sub Sector(s)").inner_text()
        print(SC12)
        expectedSC12='Sub Sector(s)'
        assert SC12==expectedSC12, f'Check+{expectedSC12}'

        page.frame_locator("iframe").locator("xpath=/html/body/div[1]/table/tbody/tr/td[2]/div").click()  #Sector Comparision, sector performance tab
        SC13=page.frame_locator("iframe").locator("xpath=/html/body/div[1]/div[2]/div/div/div/div/div/div[1]").inner_text()
        print(SC13)
        expectedSC13='Fall >4%'
        assert SC13==expectedSC13, f'Check+{expectedSC13}'
        SC14=page.frame_locator("iframe").locator("xpath=/html/body/div[1]/div[2]/div/div/div/div/div/div[2]").inner_text()
        print(SC14)
        expectedSC14='Fall 2-4%'
        assert SC14==expectedSC14, f'Check+{expectedSC14}'
        SC15=page.frame_locator("iframe").locator("xpath=/html/body/div[1]/div[2]/div/div/div/div/div/div[3]").inner_text()
        print(SC15)
        expectedSC15='Fall 0-2%'
        assert SC15==expectedSC15, f'Check+{expectedSC15}'
        SC16=page.frame_locator("iframe").locator("xpath=/html/body/div[1]/div[2]/div/div/div/div/div/div[4]").inner_text()
        print(SC16)
        expectedSC16='Rise 0-2%'
        assert SC16==expectedSC16, f'Check+{expectedSC16}'
        SC17=page.frame_locator("iframe").locator("xpath=/html/body/div[1]/div[2]/div/div/div/div/div/div[5]").inner_text()
        print(SC17)
        expectedSC17='Rise 2-4%'
        assert SC17==expectedSC17, f'Check+{expectedSC17}'
        SC18=page.frame_locator("iframe").locator("xpath=/html/body/div[1]/div[2]/div/div/div/div/div/div[6]").inner_text()
        print(SC18)
        expectedSC18='Rise >4%'
        assert SC18==expectedSC18, f'Check+{expectedSC18}'
        SC19=page.frame_locator("iframe").get_by_text("Insurance").nth(1).inner_html()   #Sector Comparision, sector performance tab
        print(SC19)
        expectedSC19='Insurance'
        assert SC19==expectedSC19, f'Check+{expectedSC19}'
        SC20=page.frame_locator("iframe").get_by_text("Exchange Traded Funds").nth(1).inner_html()
        print(SC20)
        expectedSC20='Exchange Traded Funds'
        assert SC20==expectedSC20, f'Check+{expectedSC20}'
        SC21=page.frame_locator("iframe").get_by_text("Agricultural Products").nth(1).inner_html()
        print(SC21)
        expectedSC21='Agricultural Products'
        assert SC21==expectedSC21, f'Check+{expectedSC21}'
        SC22=page.frame_locator("iframe").get_by_text("IT Hardware & Equipment").nth(1).inner_html()
        print(SC22)
        expectedSC22='IT Hardware &amp; Equipment'
        assert SC22==expectedSC22, f'Check+{expectedSC22}'
        SC23=page.frame_locator("iframe").get_by_text("Real Estate Investment Trusts").nth(1).inner_html()
        print(SC23)
        expectedSC23='Real Estate Investment Trusts'
        assert SC23==expectedSC23, f'Check+{expectedSC23}'
        SC24=page.frame_locator("iframe").get_by_text("Health Care Equipment & Services").nth(1).inner_html()
        print(SC24)
        expectedSC24='Health Care Equipment &amp; Services'
        assert SC24==expectedSC24, f'Check+{expectedSC24}'
        SC25=page.frame_locator("iframe").get_by_text("Pharmaceuticals & Biotechnology").nth(1).inner_html()
        print(SC25)
        expectedSC25='Pharmaceuticals &amp; Biotechnology'
        assert SC25==expectedSC25, f'Check+{expectedSC25}'
        SC26=page.frame_locator("iframe").get_by_text("Household Durables").nth(1).inner_html()
        print(SC26)
        expectedSC26='Household Durables'
        assert SC26==expectedSC26, f'Check+{expectedSC26}'
        SC27=page.frame_locator("iframe").get_by_text("Construction Materials").nth(1).inner_html()
        print(SC27)
        expectedSC27='Construction Materials'
        assert SC27==expectedSC27, f'Check+{expectedSC27}'
        SC28=page.frame_locator("iframe").get_by_text("Semiconductors").nth(1).inner_html()
        print(SC28)
        expectedSC28='Semiconductors'
        assert SC28==expectedSC28, f'Check+{expectedSC28}'
        SC29=page.frame_locator("iframe").get_by_text("Household & Personal Products").nth(1).inner_html()
        print(SC29)
        expectedSC29='Household &amp; Personal Products'
        assert SC29==expectedSC29, f'Check+{expectedSC29}'
        SC30=page.frame_locator("iframe").get_by_text("Software & Services").nth(1).inner_html()
        print(SC30)
        expectedSC30='Software &amp; Services'
        assert SC30==expectedSC30, f'Check+{expectedSC30}'
        SC31=page.frame_locator("iframe").get_by_text("Chemicals").nth(1).inner_html()
        print(SC31)
        expectedSC31='Chemicals'
        assert SC31==expectedSC31, f'Check+{expectedSC31}'
        SC32=page.frame_locator("iframe").get_by_text("Automobiles").nth(1).inner_html()
        print(SC32)
        expectedSC32='Automobiles'
        assert SC32==expectedSC32, f'Check+{expectedSC32}'
        SC33=page.frame_locator("iframe").get_by_text("Diversified Financial Services").nth(1).inner_html()
        print(SC33)
        expectedSC33='Diversified Financial Services'
        assert SC33==expectedSC33, f'Check+{expectedSC33}'
        SC34=page.frame_locator("iframe").get_by_text("Industrial Goods").nth(1).inner_html()
        print(SC34)
        expectedSC34='Industrial Goods'
        assert SC34==expectedSC34, f'Check+{expectedSC34}'
        SC35=page.frame_locator("iframe").get_by_text("Paper & Forest Products").nth(1).inner_html()
        print(SC35)
        expectedSC35='Paper &amp; Forest Products'
        assert SC35==expectedSC35, f'Check+{expectedSC35}'
        SC36=page.frame_locator("iframe").get_by_text("Containers & Packaging").nth(1).inner_html()
        print(SC36)
        expectedSC36='Containers &amp; Packaging'
        assert SC36==expectedSC36, f'Check+{expectedSC36}'
        SC37=page.frame_locator("iframe").get_by_text("Conglomerates").nth(1).inner_html()
        print(SC37)
        expectedSC37='Conglomerates'
        assert SC37==expectedSC37, f'Check+{expectedSC37}'
        SC38=page.frame_locator("iframe").get_by_text("Hotels, Restaurants & Leisure").nth(1).inner_html()
        print(SC38)
        expectedSC38='Hotels, Restaurants &amp; Leisure'
        assert SC38==expectedSC38, f'Check+{expectedSC38}'
        SC39=page.frame_locator("iframe").get_by_text("Industrial Machinery & Equipment").nth(1).inner_html()
        print(SC39)
        expectedSC39='Industrial Machinery &amp; Equipment'
        assert SC39==expectedSC39, f'Check+{expectedSC39}'
        SC40=page.frame_locator("iframe").get_by_text("Properties").nth(1).inner_html()
        print(SC40)
        expectedSC40='Properties'
        assert SC40==expectedSC40, f'Check+{expectedSC40}'
        SC41=page.frame_locator("iframe").get_by_text("Support Services").nth(1).inner_html()
        print(SC41)
        expectedSC41='Support Services'
        assert SC41==expectedSC41, f'Check+{expectedSC41}'
        SC42=page.frame_locator("iframe").get_by_text("Coal").nth(1).inner_html()
        print(SC42)
        expectedSC42='Coal'
        assert SC42==expectedSC42, f'Check+{expectedSC42}'
        SC43=page.frame_locator("iframe").get_by_text("Food & Beverages").nth(1).inner_html()
        print(SC43)
        expectedSC43='Food &amp; Beverages'
        assert SC43==expectedSC43, f'Check+{expectedSC43}'
        SC44=page.frame_locator("iframe").get_by_text("Construction").nth(1).inner_html()
        print(SC44)
        expectedSC44='Construction'
        assert SC44==expectedSC44, f'Check+{expectedSC44}'
        SC45=page.frame_locator("iframe").get_by_text("Textiles, Apparel & Luxury Goods").nth(1).inner_html()
        print(SC45)
        expectedSC45='Textiles, Apparel &amp; Luxury Goods'
        assert SC45==expectedSC45, f'Check+{expectedSC45}'
        SC46=page.frame_locator("iframe").get_by_text("Metals & Mining").nth(1).inner_html()
        print(SC46)
        expectedSC46='Metals &amp; Mining'
        assert SC46==expectedSC46, f'Check+{expectedSC46}'
        SC47=page.frame_locator("iframe").get_by_text("Retailing").nth(1).inner_html()
        print(SC47)
        expectedSC47='Retailing'
        assert SC47==expectedSC47, f'Check+{expectedSC47}'
        SC48=page.frame_locator("iframe").get_by_text("Media & Entertainment").nth(1).inner_html()
        print(SC48)
        expectedSC48='Media &amp; Entertainment'
        assert SC48==expectedSC48, f'Check+{expectedSC48}'
        SC49=page.frame_locator("iframe").get_by_text("Utilities").nth(1).inner_html()
        print(SC49)
        expectedSC49='Utilities'
        assert SC49==expectedSC49, f'Check+{expectedSC49}'
        SC50=page.frame_locator("iframe").get_by_text("Transportation").nth(1).inner_html()
        print(SC50)
        expectedSC50='Transportation'
        assert SC50==expectedSC50, f'Check+{expectedSC50}'
        SC51=page.frame_locator("iframe").get_by_text("Leveraged and Inverse Products").nth(1).inner_html()
        print(SC51)
        expectedSC51='Leveraged and Inverse Products'
        assert SC51==expectedSC51, f'Check+{expectedSC51}'
        SC52=page.frame_locator("iframe").get_by_text("Leisure Equipment & Products").nth(1).inner_html()
        print(SC52)
        expectedSC52='Leisure Equipment &amp; Products'
        assert SC52==expectedSC52, f'Check+{expectedSC52}'
        SC53=page.frame_locator("iframe").get_by_text("Telecommunications").nth(1).inner_html()
        print(SC53)
        expectedSC53='Telecommunications'
        assert SC53==expectedSC53, f'Check+{expectedSC53}'
        SC54=page.frame_locator("iframe").get_by_text("Oil & Gas").nth(1).inner_html()
        print(SC54)
        expectedSC54='Oil &amp; Gas'
        assert SC54==expectedSC54, f'Check+{expectedSC54}'
        SC55=page.frame_locator("iframe").get_by_text("Banks").nth(1).inner_html()
        print(SC55)
        expectedSC55='Banks'
        assert SC55==expectedSC55, f'Check+{expectedSC55}'
        SC56=page.frame_locator("iframe").get_by_text("Gold & Precious Metals").nth(1).inner_html()
        print(SC56)
        expectedSC56='Gold &amp; Precious Metals'
        assert SC56==expectedSC56, f'Check+{expectedSC56}'
        SC57=page.frame_locator("iframe").get_by_text("Other Unit Trusts/Mutual Funds").nth(1).inner_html()
        print(SC57)
        expectedSC57='Other Unit Trusts/Mutual Funds'
        assert SC57==expectedSC57, f'Check+{expectedSC57}'
        SC58=page.frame_locator("iframe").get_by_text("Special Purpose Acquisition Company").nth(1).inner_html()
        print(SC58)
        expectedSC58='Special Purpose Acquisition Company'
        assert SC58==expectedSC58, f'Check+{expectedSC58}'
        SC59=page.frame_locator("iframe").get_by_text("Specialist Technology").nth(1).inner_html()
        print(SC59)
        expectedSC59='Specialist Technology'
        assert SC59==expectedSC59, f'Check+{expectedSC59}'

        #finish

        # /html/body/div[1]/div[2]/div/div/div/div/div/div[4]
        # /html/body/div[1]/div[2]/div/div/div/div/div/div[5]
        # /html/body/div[1]/div[2]/div/div/div/div/div/div[6]

        # /html/body/div[1]/div[1]/div/div[1]/div[1]/span[2]/select  (click)  textbox
        # /html/body/div[1]/div[1]/div/div[1]/div[1]/span[2]/select/option[1]
        # /html/body/div[1]/div[1]/div/div[1]/div[1]/span[2]/select/option[2]
        # /html/body/div[1]/div[1]/div/div[1]/div[1]/span[2]/select/option[3]
        # /html/body/div[1]/div[1]/div/div[1]/div[1]/span[2]/select/option[5]
        # Price & Valuation
        # Growth Trends
        # Financial Strength
        # Management Effectiveness
        # Dividend History



    Sector_Comparison()

    def Client_Information():
        print('pass')
        page.locator("xpath=/html/body/div/header[1]/div[1]/div[1]/button[4]").hover()
        page.get_by_text("Client Information").click()

        CIN1=page.get_by_text("Customer Account Details").inner_text()
        print(CIN1)
        expectedCIN1='Customer Account Details'
        assert CIN1==expectedCIN1, f'Check+{expectedCIN1}'

        CIN2=page.get_by_text("Client Name (Eng)").inner_text()
        print(CIN2)
        expectedCIN2='Client Name (Eng)'
        assert CIN2==expectedCIN2, f'Check+{expectedCIN2}'

        CIN3=page.get_by_text("Account Type").inner_text()
        print(CIN3)
        expectedCIN3='Account Type'
        assert CIN3==expectedCIN3, f'Check+{expectedCIN3}'

        CIN4=page.get_by_text("Address").inner_text()
        print(CIN4)
        expectedCIN4='Address'
        assert CIN4==expectedCIN4, f'Check+{expectedCIN4}'

        CIN5=page.get_by_text("City").inner_text()
        print(CIN5)
        expectedCIN5='City'
        assert CIN5==expectedCIN5, f'Check+{expectedCIN5}'

        CIN6=page.get_by_text("Email").inner_text()
        print(CIN6)
        expectedCIN6='Email'
        assert CIN6==expectedCIN6, f'Check+{expectedCIN6}'

        CIN7=page.get_by_text("Home Tel").inner_text()
        print(CIN7)
        expectedCIN7='Home Tel'
        assert CIN7==expectedCIN7, f'Check+{expectedCIN7}'

        CIN8=page.get_by_text("Mobile Tel").inner_text()
        print(CIN8)
        expectedCIN8='Mobile Tel'
        assert CIN8==expectedCIN8, f'Check+{expectedCIN8}'

        CIN9=page.get_by_text("Office Tel").inner_text()
        print(CIN9)
        expectedCIN9='Office Tel'
        assert CIN9==expectedCIN9, f'Check+{expectedCIN9}'

        CIN10=page.get_by_text("Fax").inner_text()
        print(CIN10)
        expectedCIN10='Fax'
        assert CIN10==expectedCIN10, f'Check+{expectedCIN10}'

        print('pass')
    Client_Information()

    def Change_Password():
        page.locator("xpath=/html/body/div/header[1]/div[1]/div[1]/button[4]").hover()
        page.get_by_text("Change Password").click()

        CP1=page.get_by_text("New password and confirm new password are match").inner_text()    #submit password requirement    
        print(CP1)
        expectedCP1='New password and confirm new password are match'
        assert CP1==expectedCP1, f'Check+{expectedCP1}'

        CP2=page.get_by_text("Password length within 8-24", exact=True).inner_text()
        print(CP2)
        expectedCP2='Password length within 8-24'
        assert CP2==expectedCP2, f'Check+{expectedCP2}'

        CP3=page.get_by_text("Included 1 alphabet", exact=True).inner_text()
        print(CP3)
        expectedCP3='Included 1 alphabet'
        assert CP3==expectedCP3, f'Check+{expectedCP3}'

        CP4=page.get_by_text("Included 1 lowercase letter", exact=True).inner_text()
        print(CP4)
        expectedCP4='Included 1 lowercase letter'
        assert CP4==expectedCP4, f'Check+{expectedCP4}'

        CP5=page.get_by_text("Included 1 uppercase letter", exact=True).inner_text()
        print(CP5)
        expectedCP5='Included 1 uppercase letter'
        assert CP5==expectedCP5, f'Check+{expectedCP5}'

        CP6=page.get_by_text("Included 1 number or symbol", exact=True).inner_text()        #submit password requirement 
        print(CP6)
        expectedCP6='Included 1 number or symbol'
        assert CP6==expectedCP6, f'Check+{expectedCP6}'

        CP7=page.get_by_text("Change Password").nth(1).inner_text()
        print(CP7)
        expectedCP7='Change Password'
        assert CP7==expectedCP7, f'Check+{expectedCP7}'

        CP8=page.locator("xpath=/html/body/div/main/form/article/div[3]/ul[1]").inner_text()
        print(CP8)
        expectedCP8=[]
        expectedCP8.append(CP8)
        print(expectedCP8)
        checkCP8='Password\nPassword length within 8-24, Included 1 alphabet, Included 1 lowercase letter, Included 1 uppercase letter, Included 1 number or symbol\nPassword is case-sensitive.\nRepetitive characters or any single character used 5 times or more is not suggested. e.g. 12121212 or abababab or 00abc000\nFive sequential characters not suggested. e.g. Numeric: 1234567890, 0987654321 Alphabetical: qwertyuiop, poiuytrew, asdfghjkl, lkjhgfdsa, zxcvbnm, mnbvcxz'
        if CP8==checkCP8:
            print('true')
        else:
            print('false')

        CP9=page.locator("xpath=/html/body/div/main/form/article/div[3]/ul[2]").inner_text()
        print(CP9)
        expectedCP9=[]
        expectedCP9.append(CP9)
        print(expectedCP9)
        checkCP9='Important Note\nStaff of Chong Hing Securities will never ask for your password in any situations.\nPlease change your password periodically for greater security.\nIf 4 consecutive incorrect login attempts were detected, you iWeb Services would be suspended immediately.'
        if CP9==checkCP9:
            print('true')        
        else:
            print('false')

        print('pass')
    Change_Password()

    def Create_My_Logon_Name():
        page.locator("xpath=/html/body/div/header[1]/div[1]/div[1]/button[4]").hover()
        page.get_by_text("Create My Logon Name").click()            

        CMLN1=page.get_by_text("Create My Logon Name").nth(1).inner_text()
        print(CMLN1)
        expectedCMLN1='Create My Logon Name'
        assert CMLN1==expectedCMLN1, f'Check+{expectedCMLN1}'

        CMLN2=page.get_by_text("To create logon name, please enter the information below").inner_text()
        print(CMLN2)
        expectedCMLN2='To create logon name, please enter the information below'
        assert CMLN2==expectedCMLN2, f'Check+{expectedCMLN2}'

        CMLN3=page.locator("xpath=/html/body/div/main/form/article/ul").inner_text()
        print(CMLN3)
        expectedCMLN3=[]
        expectedCMLN3.append(CMLN3)
        print(expectedCMLN3)
        checkCMLN3=['Important Note\nLogon Name must be within 8-15 alphanumeric characters, include at least 1 alphabetic character.\nLogon Name cannot be changed once created and confirmed.\nYou can choose to logon to iWeb either with your User ID or logon Name.']
        assert expectedCMLN3==checkCMLN3, f'Check+{checkCMLN3}'

    Create_My_Logon_Name()

    def E_Service():
        page.locator("xpath=/html/body/div/header[1]/div[1]/div[1]/button[5]").click()
        ES1=page.locator("xpath=/html/body/div/main/article[1]/a").inner_text()
        print(ES1)
        expectedES1='Add / Change E-Mail Address, e-Alert Service'
        assert ES1==expectedES1, f'Check+{expectedES1}'

        ES2=page.locator("xpath=/html/body/div/main/article[2]/a").inner_text()
        print(ES2)
        expectedES2='Web IPO'
        assert ES2==expectedES2, f'Check+{expectedES2}'

        ES3=page.locator("xpath=/html/body/div/main/article[3]/a").inner_text()
        print(ES3)
        expectedES3='Corporate Action'
        assert ES3==expectedES3, f'Check+{expectedES3}'

        ES4=page.locator("xpath=/html/body/div/main/article[4]/a").inner_text()
        print(ES4)
        expectedES4='e-Statement'
        assert ES4==expectedES4, f'Check+{expectedES4}'

        ES5=page.locator("xpath=/html/body/div/main/article[5]/a").inner_text()
        print(ES5)
        expectedES5='Wealth Accumulation Plan (Monthly Stock Savings)'
        assert ES5==expectedES5, f'Check+{expectedES5}'
        print('pass finish testing check content element')

    E_Service()

    # check7=page.locator("xpath=/html/body/div/header[2]/ol/li[1]/a/p").inner_text()   it works
    # print(check7)

    # x=page.locator("xpath=/html/body/div/header[1]/div[1]/div[2]")
    # print(x)
    # xx=(page.get_by_text("Transaction"))
    # print(xx.text_content)
    # exlist=[xx.text_content]
    # print(exlist)

    # print('pass')
    # y=page.get_by_text("Transaction")
    # print(y.text_content)
    # z=page.locator("button").text_content()
    # print(z)

    # '''
    # check2=page.get_by_role("button", name="Transaction").inner_text()   refer to this example
    # #print(check2)
    # expect2="Transaction1"
    # assert check2 == expect2, f"Check+{expect2}"
    # '''

    # check1=page.get_by_text("Transaction").inner_text()   need adjust
    # print(check1)

    # assert "Transaction" in page.text_content("body")
    # page.wait_for_timeout(5000)
 
    # #page.get_by_role("link", name="交易記錄").click()
    # page.get_by_role("button", name="股票研究").click()
    # page.get_by_role("link", name="同業比較").click()

    # Remark: dropdown use xpath to extract the word
    page.pause()

    browser.close()
