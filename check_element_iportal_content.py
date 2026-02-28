from selenium import webdriver
import time
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys


PATH =(r'C:\Users\samuel.lee\Desktop\chromedriver.exe')
driver = webdriver.Chrome(PATH)

driver.get('XXXXXXXXXXXXXXXXXportal/index#!/home/en_US')
driver.maximize_window()

time.sleep(2)

#check footer
def footer(): 
    extractvalue = driver.find_element(By.XPATH, '//*[@id="app"]/div[3]/div/div/div[1]/div[1]/span/div/a[1]')
    extractvalue1 = extractvalue.text
    print (extractvalue1)
    checkword = "Viewing Note"
    #assert checkword in extractvalue1
    assert checkword==extractvalue1, "fail"
    print('pass')

    f2=driver.find_element(By.CSS_SELECTOR, '#app > div.Portalweb-footer > div > div > div.logobox > div.logoWithCustomFooter > span > div > a:nth-child(2)')
    extractf2=f2.text
    checkwordf2="Security Information"
    assert checkwordf2==extractf2, "fail"

    f3=driver.find_element(By.CSS_SELECTOR, '#app > div.Portalweb-footer > div > div > div.logobox > div.logoWithCustomFooter > span > div > a:nth-child(3)')
    extractf3=f3.text
    checkwordf3="Personal Information Collection Statement"
    assert checkwordf3==extractf3,"fail"
    
    f4=driver.find_element(By.CSS_SELECTOR, '#app > div.Portalweb-footer > div > div > div.logobox > div.logoWithCustomFooter > span > div > a:nth-child(4)')
    extractf4=f4.text
    checkwordf4="Privacy Policy Statement"
    assert checkwordf4==extractf4,"fail"

    f5=driver.find_element(By.CSS_SELECTOR, '#app > div.Portalweb-footer > div > div > div.logobox > div.logoWithCustomFooter > span > div > a:nth-child(5)')
    extractf5=f5.text
    checkwordf5="Disclaimer"
    assert checkwordf5==extractf5,"fail"

    f6=driver.find_element(By.CSS_SELECTOR, "#app > div.Portalweb-footer > div > div > div.logobox > div.logoWithCustomFooter > span > div > a:nth-child(6)")
    extractf6=f6.text
    checkwordf6="Hyperlink Policy"
    assert checkwordf6==extractf6,"fail"

    f7=driver.find_element(By.CSS_SELECTOR, "#app > div.Portalweb-footer > div > div > div.logobox > div.logoWithCustomFooter > span > div > a:nth-child(7)")
    extractf7=f7.text
    checkwordf7="System Maintenance Schedule"
    assert checkwordf7==extractf7,"fail"

    tradeapp1=driver.find_element(By.CSS_SELECTOR, '#app > div.Portalweb-footer > div > div > div.appdownload > div > span > div:nth-child(2) > div:nth-child(1) > a')   #ios
    extracttradeapp1=tradeapp1.get_attribute("href")
    checklink1="XXXXXXXXXXXXXXXXXXXXXXXXX"
    assert checklink1==extracttradeapp1,"fail"
    
    tradeapp2=driver.find_element(By.CSS_SELECTOR, '#app > div.Portalweb-footer > div > div > div.appdownload > div > span > div:nth-child(2) > div:nth-child(2) > a')  #android 
    extracttradeapp2=tradeapp2.get_attribute("href")
    checklink2="XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX"  
    assert checklink2==extracttradeapp2,"fail"

    tradeapp3=driver.find_element(By.CSS_SELECTOR, '#app > div.Portalweb-footer > div > div > div.appdownload > div > span > div:nth-child(2) > div:nth-child(3) > div > a:nth-child(2)')
    extracttradeapp3=tradeapp3.get_attribute("href")
    checklink3="XXXXXXXXXXXXXXXXXXXXXXXXXXXX"
    assert checklink3==extracttradeapp3,"fail"

    tradeappword=driver.find_element(By.CSS_SELECTOR, '#app > div.Portalweb-footer > div > div > div.appdownload > div > span > div.downloadname.ng-binding')
    extracttradeappword=tradeappword.text
    checkwordtradeappword="Trading Apps Download"
    assert checkwordtradeappword==extracttradeappword,"fail"

    flogo=driver.find_element(By.CSS_SELECTOR, '#app > div.Portalweb-footer > div > div > div.logobox > div.disclaimer.ng-binding > img')
    extractflogo=flogo.get_attribute("src")
    checkwordlogo="XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX"
    assert checkwordlogo==extractflogo,"fail"

    fprovidedby=driver.find_element(By.XPATH, '//*[@id="app"]/div[3]/div/div/div[1]/div[2]')
    extractfprovidedby=fprovidedby.text
    checkwordfprovidedby="Stock Information Provided by  " \
    " [ Disclaimer]"
    assert checkwordfprovidedby==extractfprovidedby,"fail"

    mainbody=driver.find_element(By.TAG_NAME, 'body')
    mainbody.send_keys(Keys.PAGE_DOWN)
    fdisclaimer=driver.find_element(By.CSS_SELECTOR, '#app > div.Portalweb-footer > div > div > div.logobox > div.disclaimer.ng-binding > span')
    fdisclaimer.click()
    fdisclaimerr=driver.find_element(By.CSS_SELECTOR, '#infoportal > div.blockUI.blockMsg.blockPage > div > div:nth-child(3)')
    extractfdisclaimerr=fdisclaimerr.text
    checkwordextractfdisclaimerr=" Limited and its information provider endeavour to ensure the accuracy and reliability of the information provided, but do not guarantee its accuracy and reliability and accept no liability (whether in tort or contract or otherwise) for any loss or damage arising from any inaccuracies or omissions."
    assert checkwordextractfdisclaimerr==extractfdisclaimerr,"fail"
    closefdisclaimer=driver.find_element(By.CSS_SELECTOR, '#infoportal > div.blockUI.blockMsg.blockPage > div > div:nth-child(1)')
    closefdisclaimer.click()

 
    
footer()

def homePage():
    x={"HKIDR Login": "#portalWrapper > div > div > section.single_service.marginT.ng-scope > div > ol:nth-child(1) > li:nth-child(1) > a",
       "Change PIN Login": "#portalWrapper > div > div > section.single_service.marginT.ng-scope > div > ol:nth-child(1) > li:nth-child(2) > a",
       "PICS System Login\n(For customer open account before 2016": "#portalWrapper > div > div > section.single_service.marginT.ng-scope > div > ol:nth-child(1) > li:nth-child(3) > a",
       "e-Booking A/C Open": "#portalWrapper > div > div > section.single_service.marginT.ng-scope > div > ol:nth-child(2) > li:nth-child(1) > a",
       "Download Area": "#portalWrapper > div > div > section.single_service.marginT.ng-scope > div > ol:nth-child(2) > li:nth-child(2) > a",
       "Customer Service": "#portalWrapper > div > div > section.single_service.marginT.ng-scope > div > ol:nth-child(2) > li:nth-child(3) > a",
       "CHS APP": "#portalWrapper > div > div > section.banner_custom.marginT.ng-scope > div > ol > li:nth-child(1) > a",
       "Monthly Stock Savings Plan": "#portalWrapper > div > div > section.banner_custom.marginT.ng-scope > div > ol > li:nth-child(2) > a",
       "SWT Arrangement": "#portalWrapper > div > div > section.banner_custom.marginT.ng-scope > div > ol > li:nth-child(3) > a",  
       "Two-factor Authentication": "#portalWrapper > div > div > section.banner_custom.marginT.ng-scope > div > ol > li:nth-child(4) > a",
       "IPO Infomation": "/html/body/div/div[2]/main/div[2]/div/div/section[2]/div/div/ol/li[1]/a",
       "Financial News": "#portalWrapper > div > div > section.banner_subhighlight.marginT.ng-scope > div > div > ol > li:nth-child(2) > a", 
       "Index Performance": "#portalWrapper > div > div > section.banner_subhighlight.marginT.ng-scope > div > div > ol > li:nth-child(3) > a",
       "Securities Trading Login": "#portalWrapper > div > div > section.banner_subhighlight.marginT.ng-scope > div > div > ol > li:nth-child(4) > a"



       }
    
    hp1=driver.find_element(By.CSS_SELECTOR, x.get("HKIDR Login"))   #hp represents homepage
    print(hp1.text)
    extracthp1=hp1.text
    checkhp1="HKIDR Login"
    assert checkhp1==extracthp1,"fail"

    hp2=driver.find_element(By.CSS_SELECTOR, x.get("Change PIN Login"))
    extracthp2=hp2.text
    checkhp2="Change PIN Login"
    assert checkhp2==extracthp2,"fail"

    hp3=driver.find_element(By.CSS_SELECTOR, x.get("PICS System Login\n(For customer open account before 2016"))
    print(hp3.text)
    extracthp3=hp3.text
    checkhp3="PICS System Login\n(For customer open account before 2016)"
    assert checkhp3==extracthp3,"fail"
    
    hp4=driver.find_element(By.CSS_SELECTOR, x.get("e-Booking A/C Open"))
    extracthp4=hp4.text
    checkhp4="e-Booking A/C Open"
    assert checkhp4==extracthp4,"fail"

    hp5=driver.find_element(By.CSS_SELECTOR, x.get("Download Area"))
    extracthp5=hp5.text
    checkhp5="Download Area"
    assert checkhp5==extracthp5,"fail"

    hp6=driver.find_element(By.CSS_SELECTOR, x.get("Customer Service"))
    extracthp6=hp6.text
    checkhp6="Customer Service"
    assert checkhp6==extracthp6,"fail"
    
    hp7=driver.find_element(By.CSS_SELECTOR, x.get("CHS APP"))
    extracthp7=hp7.text
    checkhp7="CHS APP"
    assert checkhp7==extracthp7,"fail"

    hp8=driver.find_element(By.CSS_SELECTOR, x.get("Monthly Stock Savings Plan"))
    extracthp8=hp8.text
    checkhp8="Monthly Stock Savings Plan"
    assert checkhp8==extracthp8, "fail"

    hp9=driver.find_element(By.CSS_SELECTOR, x.get("SWT Arrangement"))
    extracthp9=hp9.text
    checkhp9="SWT Arrangement"
    assert checkhp9==extracthp9,"fail"

    hp10=driver.find_element(By.CSS_SELECTOR, x.get("Two-factor Authentication"))
    extracthp10=hp10.text
    checkhp10="Two-factor Authentication"
    assert checkhp10==extracthp10,"fail"

    mainbody=driver.find_element(By.TAG_NAME, 'body')
    mainbody.send_keys(Keys.PAGE_UP)
    convertvalue1= str(x["IPO Infomation"])
    hp11=driver.find_element(By.XPATH, convertvalue1)
    extracthp11=hp11.text
    checkhp11="IPO Information"
    assert checkhp11==extracthp11,"fail"
    
    hp12=driver.find_element(By.CSS_SELECTOR, x.get("Financial News"))
    extracthp12=hp12.text
    checkhp12="Financial News"
    assert checkhp12==extracthp12, "fail"

    hp13=driver.find_element(By.CSS_SELECTOR, x.get("Index Performance"))
    extracthp13=hp13.text
    checkhp13="Index Performance"
    assert checkhp13==extracthp13,"fail"

    hp14=driver.find_element(By.CSS_SELECTOR, x.get("Securities Trading Login"))
    extracthp14=hp14.text
    checkhp14="Securities Trading Login"
    assert checkhp14==extracthp14,"fail"


homePage()

def header():
    x1={"Notice of Arrangement on Severe Weather Trading": "#app > div.Portalweb-mainNav > div > header > section.reminder_header > div > div > p > div:nth-child(1) > div > a > span",
        "Security Information": "#app > div.Portalweb-mainNav > div > header > section.reminder_header > div > div > p > div:nth-child(2) > div > a > span",
        "Beware of scams": "#app > div.Portalweb-mainNav > div > header > section.reminder_header > div > div > p > div:nth-child(3) > div > a > span",
        "Latest Customer Notices": "#app > div.Portalweb-mainNav > div > header > section.reminder_header > div > div > p > div:nth-child(4) > div > a > span",
        "System Maintenance Schedule": "#app > div.Portalweb-mainNav > div > header > section.reminder_header > div > div > p > div:nth-child(5) > div > a > span",
        "CHSlogo": "#app > div.Portalweb-mainNav > div > header > section.global_header > div > div > div > div.logo > a > img",
        "Chong Hing Commodities & Futures": "#app > div.Portalweb-mainNav > div > header > section.global_header > div > div > div > div.header_fn_Col > a:nth-child(1) > button",
        "Chong Hing Bank": "#app > div.Portalweb-mainNav > div > header > section.global_header > div > div > div > div.header_fn_Col > a:nth-child(2) > button",
        "Online Trading Login": "#app > div.Portalweb-mainNav > div > header > section.global_header > div > div > div > div.header_fn_Col > button > span",
        "Home": "#app > div.Portalweb-mainNav > div > header > section.global_nav > div > div > ul > li:nth-child(2) > a",
        "News": "#app > div.Portalweb-mainNav > div > header > section.global_nav > div > div > ul > li:nth-child(3) > a.close-nav.ng-binding",
        "Financial News": "#app > div.Portalweb-mainNav > div > header > section.global_nav > div > div > ul > li:nth-child(3) > ul > li:nth-child(1) > a",
        "Exchange News": "#app > div.Portalweb-mainNav > div > header > section.global_nav > div > div > ul > li:nth-child(3) > ul > li:nth-child(2) > a",
        "Stock Quote": "#app > div.Portalweb-mainNav > div > header > section.global_nav > div > div > ul > li:nth-child(4) > a.close-nav.ng-binding",
        "Historical Chart": "#app > div.Portalweb-mainNav > div > header > section.global_nav > div > div > ul > li:nth-child(4) > ul > li:nth-child(1) > a",
        "Short Sell": "#app > div.Portalweb-mainNav > div > header > section.global_nav > div > div > ul > li:nth-child(4) > ul > li:nth-child(2) > a",
        "Comp. Info": "#app > div.Portalweb-mainNav > div > header > section.global_nav > div > div > ul > li:nth-child(5) > a.close-nav.ng-binding"


       }
    
    x2={
        "Company Profile": "#app > div.Portalweb-mainNav > div > header > section.global_nav > div > div > ul > li:nth-child(5) > ul > li:nth-child(1) > a",
        "Sector Comparison": "#app > div.Portalweb-mainNav > div > header > section.global_nav > div > div > ul > li:nth-child(5) > ul > li:nth-child(2) > a",
        "Sector Performance": "#app > div.Portalweb-mainNav > div > header > section.global_nav > div > div > ul > li:nth-child(5) > ul > li:nth-child(3) > a",
        "Stock Screener": "#app > div.Portalweb-mainNav > div > header > section.global_nav > div > div > ul > li:nth-child(5) > ul > li:nth-child(4) > a",
        
    }


    x3={
       "HK Market": "#app > div.Portalweb-mainNav > div > header > section.global_nav > div > div > ul > li:nth-child(6) > a.close-nav.ng-binding",
       "HK Indices": "#app > div.Portalweb-mainNav > div > header > section.global_nav > div > div > ul > li:nth-child(6) > ul > li:nth-child(1) > a",
       "Most Active Stocks": "#app > div.Portalweb-mainNav > div > header > section.global_nav > div > div > ul > li:nth-child(6) > ul > li:nth-child(2) > a",
       "CBBC Analyzer": "#app > div.Portalweb-mainNav > div > header > section.global_nav > div > div > ul > li:nth-child(6) > ul > li:nth-child(3) > a",
       "Warrants Analyzer": "#app > div.Portalweb-mainNav > div > header > section.global_nav > div > div > ul > li:nth-child(6) > ul > li:nth-child(4) > a",
       "Financial Calendar": "#app > div.Portalweb-mainNav > div > header > section.global_nav > div > div > ul > li:nth-child(6) > ul > li:nth-child(5) > a"
    }

    x4={
       "About Us": "#app > div.Portalweb-mainNav > div > header > section.global_nav > div > div > ul > li:nth-child(9) > a.close-nav.ng-binding",
       "About Us": "#app > div.Portalweb-mainNav > div > header > section.global_nav > div > div > ul > li:nth-child(9) > ul > li:nth-child(1) > a",
       "Contact Us": "#app > div.Portalweb-mainNav > div > header > section.global_nav > div > div > ul > li:nth-child(9) > ul > li:nth-child(2) > a",
       "Download Area": "#app > div.Portalweb-mainNav > div > header > section.global_nav > div > div > ul > li:nth-child(9) > ul > li:nth-child(3) > a",
       "Software": "#app > div.Portalweb-mainNav > div > header > section.global_nav > div > div > ul > li:nth-child(9) > ul > li:nth-child(4) > a",
       "FAQ": "#app > div.Portalweb-mainNav > div > header > section.global_nav > div > div > ul > li:nth-child(9) > ul > li:nth-child(5) > a"
    }


    h1=driver.find_element(By.CSS_SELECTOR, x1.get("Notice of Arrangement on Severe Weather Trading"))
    extracth1=h1.text
    checkh1="Notice of Arrangement on Severe Weather Trading"
    assert checkh1==extracth1,"fail"

    h2=driver.find_element(By.CSS_SELECTOR, x1.get("Security Information"))
    extracth2=h2.text
    checkh2="Security Information"
    assert checkh2==extracth2,"fail"

    h3=driver.find_element(By.CSS_SELECTOR, x1.get("Beware of scams"))
    extracth3=h3.text
    checkh3="Beware of scams"
    assert checkh3==extracth3,"fail"

    h4=driver.find_element(By.CSS_SELECTOR, x1.get("Latest Customer Notices"))
    extracth4=h4.text
    checkh4="Latest Customer Notices"
    assert checkh4==extracth4,"fail"

    h5=driver.find_element(By.CSS_SELECTOR, x1.get("System Maintenance Schedule"))
    extracth5=h5.text
    checkh5="System Maintenance Schedule"
    assert checkh5==extracth5,"fail"

    h6=driver.find_element(By.CSS_SELECTOR, x1.get("CHSlogo"))
    extracth6=h6.get_attribute("src")
    checkh6="XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX"
    assert checkh6==extracth6,"fail"
  
    h7=driver.find_element(By.CSS_SELECTOR, x1.get("Chong Hing Commodities & Futures"))
    extracth7=h7.text
    checkh7="Chong Hing Commodities & Futures"
    assert checkh7==extracth7,"fail"

    h8=driver.find_element(By.CSS_SELECTOR, x1.get("Chong Hing Bank"))
    extracth8=h8.text
    checkh8="Chong Hing Bank"
    assert checkh8==extracth8,"fail"

    h9=driver.find_element(By.CSS_SELECTOR, x1.get("Online Trading Login"))
    extracth9=h9.text
    checkh9="Online Trading Login"
    assert checkh9==extracth9,"fail"

    h10=driver.find_element(By.CSS_SELECTOR, x1.get("Home"))
    extracth10=h10.text
    checkh10="Home"
    assert checkh10==extracth10,"fail"

    h11=driver.find_element(By.CSS_SELECTOR, x1.get("News"))
    extracth11=h11.text
    checkh11="News"
    assert checkh11==extracth11,"fail"
   
    h12=driver.find_element(By.XPATH, '//*[@id="app"]/div[1]/div/header/section[3]/div/div/ul/li[2]/a[1]').click() #nav
    h122=driver.find_element(By.CSS_SELECTOR, x1.get("Financial News"))
    extracth122=h122.text
    checkh122="Financial News"
    assert checkh122==extracth122,"fail"

    h13=h12
    h133=driver.find_element(By.CSS_SELECTOR, x1.get("Exchange News"))
    extracth133=h133.text
    checkh133="Exchange News"
    assert checkh133==extracth133,"fail"
  
    h14=driver.find_element(By.CSS_SELECTOR, x1.get("Stock Quote"))
    extracth14=h14.text
    checkh14="Stock Quote"
    assert checkh14==extracth14, "fail"

    h15=driver.find_element(By.CSS_SELECTOR, "#app > div.Portalweb-mainNav > div > header > section.global_nav > div > div > ul > li:nth-child(4) > a.close-nav.ng-binding").click()
    h155=driver.find_element(By.CSS_SELECTOR, x1.get("Historical Chart"))
    extracth15=h155.text
    checkh155="Historical Chart"
    assert checkh155==extracth15, "fail"
    time.sleep(1)
    h16=driver.find_element(By.CSS_SELECTOR, x1.get("Short Sell"))
    extracth16=h16.text
    checkh16="Short Sell"
    assert checkh16==extracth16,"fail"
    
    h17=driver.find_element(By.CSS_SELECTOR, "#app > div.Portalweb-mainNav > div > header > section.global_nav > div > div > ul > li:nth-child(5) > a.close-nav.ng-binding").click()
    h177=driver.find_element(By.CSS_SELECTOR, x1.get("Comp. Info"))
    extracth17=h177.text
    checkh17="Comp. Info"
    assert checkh17==extracth17,"fail"

    for key, value in x2.items():
     #print(value)
     h18=driver.find_element(By.CSS_SELECTOR, value)
     extracth18=h18.text
     print(extracth18)
     checkh18=key
     assert checkh18==extracth18,"fail"
     
    driver.find_element(By.CSS_SELECTOR, "#app > div.Portalweb-mainNav > div > header > section.global_nav > div > div > ul > li:nth-child(6) > a.close-nav.ng-binding").click()
    for key, value in x3.items():
        h19=driver.find_element(By.CSS_SELECTOR, value)
        extracth19=h19.text
        print(extracth19)
        check19=key
        assert check19==extracth19,"fail"
                                
    h20=driver.find_element(By.CSS_SELECTOR, "#app > div.Portalweb-mainNav > div > header > section.global_nav > div > div > ul > li:nth-child(7) > a.close-nav.ng-binding").click()
    h200=driver.find_element(By.CSS_SELECTOR, "#app > div.Portalweb-mainNav > div > header > section.global_nav > div > div > ul > li:nth-child(7) > a.close-nav.ng-binding").text
    extracth20=h200   
    print(extracth20)
    checkh20="Global Market"
    assert checkh20==extracth20,"fail"
    
    h21=driver.find_element(By.CSS_SELECTOR, "#app > div.Portalweb-mainNav > div > header > section.global_nav > div > div > ul > li:nth-child(7) > ul > li:nth-child(1) > a").text 
    extracth21=h21
    print(extracth21)
    checkh21="Forex"
    assert checkh21==extracth21,"fail"

    h22=driver.find_element(By.CSS_SELECTOR, "#app > div.Portalweb-mainNav > div > header > section.global_nav > div > div > ul > li:nth-child(7) > ul > li:nth-child(2) > a").text
    extracth22=h22
    print(extracth22)
    checkh22="US Yield"
    assert checkh22==extracth22,"fail"
    
    h23=driver.find_element(By.CSS_SELECTOR, "#app > div.Portalweb-mainNav > div > header > section.global_nav > div > div > ul > li:nth-child(8) > a.close-nav.ng-binding").click()
    time.sleep(1)  #new add
    h233=driver.find_element(By.CSS_SELECTOR, "#app > div.Portalweb-mainNav > div > header > section.global_nav > div > div > ul > li:nth-child(8) > a.close-nav.ng-binding").text
    extracth23=h233
    print(extracth23)
    checkh23="IPO"
    assert checkh23==extracth23,"fail"

    h24=driver.find_element(By.CSS_SELECTOR, "#app > div.Portalweb-mainNav > div > header > section.global_nav > div > div > ul > li:nth-child(8) > ul > li:nth-child(1) > a").text
    extracth24=h24
    print(extracth24)
    checkh24="IPO Detail"
    assert checkh24==extracth24,"fail"

    h25=driver.find_element(By.CSS_SELECTOR, "#app > div.Portalweb-mainNav > div > header > section.global_nav > div > div > ul > li:nth-child(8) > ul > li:nth-child(2) > a").text
    extracth25=h25
    print(extracth25)
    checkh25="IPO Calendar"
    assert checkh25==extracth25,"fail"

    driver.find_element(By.CSS_SELECTOR, "#app > div.Portalweb-mainNav > div > header > section.global_nav > div > div > ul > li:nth-child(9) > a.close-nav.ng-binding").click()
    h26=driver.find_element(By.CSS_SELECTOR, "#app > div.Portalweb-mainNav > div > header > section.global_nav > div > div > ul > li:nth-child(9) > a.close-nav.ng-binding").text
    extracth26=h26
    print(extracth26)
    checkh26="About Us"
    assert checkh26==extracth26,"fail"

    for a, b in x4.items():     #a is key , b is value
       h27=driver.find_element(By.CSS_SELECTOR, b)
       extracth27=h27.text
       print(extracth27)
       checkh27=a
       assert checkh27==extracth27,"fail"


    
header()
    
#check tab
def News_tab():
    x5={
       "All News": "#SearchCol > div > div > div:nth-child(1) > span:nth-child(2) > select > option:nth-child(1)",
       "Market News": "#SearchCol > div > div > div:nth-child(1) > span:nth-child(2) > select > option:nth-child(2)",
       "Market Talk": "#SearchCol > div > div > div:nth-child(1) > span:nth-child(2) > select > option:nth-child(3)",
       "Result Ann": "#SearchCol > div > div > div:nth-child(1) > span:nth-child(2) > select > option:nth-child(4)",
       "Market Commentary": "#SearchCol > div > div > div:nth-child(1) > span:nth-child(2) > select > option:nth-child(5)",
       "Overseas News": "#SearchCol > div > div > div:nth-child(1) > span:nth-child(2) > select > option:nth-child(6)",
       "China News": "#SearchCol > div > div > div:nth-child(1) > span:nth-child(2) > select > option:nth-child(7)",
       "Research Reports": "#SearchCol > div > div > div:nth-child(1) > span:nth-child(2) > select > option:nth-child(8)",
       "Warrant News": "#SearchCol > div > div > div:nth-child(1) > span:nth-child(2) > select > option:nth-child(9)",
       "Share Buyback": "#SearchCol > div > div > div:nth-child(1) > span:nth-child(2) > select > option:nth-child(10)",
       "Major Indices": "#SearchCol > div > div > div:nth-child(1) > span:nth-child(2) > select > option:nth-child(11)",
       "AH Reference List": "#SearchCol > div > div > div:nth-child(1) > span:nth-child(2) > select > option:nth-child(12)",
       "SH-HK Connect": "#SearchCol > div > div > div:nth-child(1) > span:nth-child(2) > select > option:nth-child(13)",
       "IPO": "#SearchCol > div > div > div:nth-child(1) > span:nth-child(2) > select > option:nth-child(14)",
       "Hot Stocks": "#SearchCol > div > div > div:nth-child(1) > span:nth-child(2) > select > option:nth-child(15)",
       "Breaking News": "#SearchCol > div > div > div:nth-child(1) > span:nth-child(2) > select > option:nth-child(16)",
       "Short Sell": "#SearchCol > div > div > div:nth-child(1) > span:nth-child(2) > select > option:nth-child(17)",
       "US News": "#SearchCol > div > div > div:nth-child(1) > span:nth-child(2) > select > option:nth-child(18)"
       

    }
    Ne=driver.find_element(By.CSS_SELECTOR, "#app > div.Portalweb-mainNav > div > header > section.global_nav > div > div > ul > li:nth-child(3) > a.close-nav.ng-binding").click()
    Neclick=driver.find_element(By.CSS_SELECTOR, "#SearchCol > div > div > div:nth-child(1) > span:nth-child(2) > select").click()
    time.sleep(1)   #new add
    for key, value in x5.items():
        dr=driver.find_element(By.CSS_SELECTOR, value)
        extractne1=dr.text
        print(extractne1)
        checkne1=key
        assert checkne1==extractne1,"fail"

    Ne2=driver.find_element(By.CSS_SELECTOR, "#SearchCol > div > div > div:nth-child(1) > span.ng-binding").text
    extractne2=Ne2
    print(extractne2)
    checkne2="Type"
    assert checkne2==extractne2,"fail"

    Ne3=driver.find_element(By.CSS_SELECTOR, "#SearchCol > div > div > div:nth-child(2) > span.ng-binding").text
    extractne3=Ne3
    checkne3="Date"
    assert checkne3==extractne3,"fail"

    Ne4=driver.find_element(By.CSS_SELECTOR, "#SearchCol > div > div > div:nth-child(3) > span.ng-binding").text
    extractne4=Ne4
    print(extractne4)
    checkne4="to"
    assert checkne4==extractne4,"fail"

    Ne5=driver.find_element(By.CSS_SELECTOR, "#SearchCol > div > div > div:nth-child(4) > span.ng-binding").text
    extractne5=Ne5
    print(extractne5)
    checkne5="Stock Code"
    assert checkne5==extractne5,"fail"

    mainbody=driver.find_element(By.TAG_NAME, 'body')
    mainbody.send_keys(Keys.PAGE_DOWN)
    i=2
    for i in range(2, 10):   #2,5
        time.sleep(1)
        driver.find_element(By.XPATH, f'//*[@id="pagination-container"]/div/div[1]/ul/li[{i}]').click()

    mainbody=driver.find_element(By.TAG_NAME, 'body')
    mainbody.send_keys(Keys.PAGE_UP)
    time.sleep(1)
    driver.find_element(By.CSS_SELECTOR, "#portalWrapper > div > div > div > section > div > div > div.colNav > ul > li:nth-child(2) > div").click()
    time.sleep(1)
    #Exchange News
    Ne6=driver.find_element(By.CSS_SELECTOR, "#SearchCol > div > div > div:nth-child(1) > span.ng-binding").text
    extractne6=Ne6
    print(extractne6)
    checkne6="Date"
    assert checkne6==extractne6, "fail"
    Ne7=driver.find_element(By.CSS_SELECTOR, "#SearchCol > div > div > div:nth-child(2) > span.ng-binding").text
    extractne7=Ne7
    print(extractne7)
    checkne7="to"
    assert checkne7==extractne7, "fail"




    mainbody=driver.find_element(By.TAG_NAME, 'body')
    mainbody.send_keys(Keys.PAGE_DOWN)
    time.sleep(1)
    i=3
    while True:
        # i=8
        i=3
        driver.find_element(By.XPATH, f'//*[@id="pagination-container"]/div/div[1]/ul/li[{i}]').click()
        time.sleep(1)
        driver.find_element(By.XPATH, '//*[@id="pagination-container"]/div/div[1]/ul/li[4]').click()
        time.sleep(1)
        # driver.find_element(By.XPATH, '//*[@id="pagination-container"]/div/div[1]/ul/li[5]').click()
        # time.sleep(1)
        # driver.find_element(By.XPATH, '//*[@id="pagination-container"]/div/div[1]/ul/li[6]').click()
        break

        # driver.find_element(By.XPATH, '//*[@id="pagination-container"]/div/div[1]/ul/li[4]').click()
        # driver.find_element(By.XPATH, '//*[@id="pagination-container"]/div/div[1]/ul/li[5]').click()
        #time.sleep(3)
        
    mainbody=driver.find_element(By.TAG_NAME, 'body')
    mainbody.send_keys(Keys.PAGE_UP) 
    time.sleep(3)

News_tab()

def Stock_Quote_tab():
    driver.find_element(By.CSS_SELECTOR, '#app > div.Portalweb-mainNav > div > header > section.global_nav > div > div > ul > li:nth-child(4) > a.close-nav.ng-binding').click()
    x6={
        "Stock Code": "#amsWrapper > div.articlesearch > div:nth-child(1) > span.ng-binding",
        "00001 - CKH HOLDINGS": "#amsWrapper > div.stockcode.marginT > div.symbol.ng-binding",
        "Last Price (HKD)": "#amsWrapper > div.mobilequotedetail > div.caontainer.quotetable.maincol > div > div.currentCol > div > div > span.hidden-xs.ng-binding",
        "Change($)": "#amsWrapper > div.mobilequotedetail > div.caontainer.quotetable.maincol > div > div.detailCol > div > div.datablock.hidden-xs > div:nth-child(1) > span:nth-child(1)",
        "Day High": "#amsWrapper > div.mobilequotedetail > div.caontainer.quotetable.maincol > div > div.detailCol > div > div:nth-child(2) > div:nth-child(1) > span:nth-child(1)",
        "Day Low": "#amsWrapper > div.mobilequotedetail > div.caontainer.quotetable.maincol > div > div.detailCol > div > div:nth-child(3) > div:nth-child(1) > span:nth-child(1)",
        "Open": "#amsWrapper > div.mobilequotedetail > div.caontainer.quotetable.maincol > div > div.detailCol > div > div.datablock.last > div:nth-child(1) > span:nth-child(1)",
        "Change (%)": "#amsWrapper > div.mobilequotedetail > div.caontainer.quotetable.maincol > div > div.detailCol > div > div.datablock.hidden-xs > div:nth-child(2) > span:nth-child(1)",
        "Bid": "#amsWrapper > div.mobilequotedetail > div.caontainer.quotetable.maincol > div > div.detailCol > div > div:nth-child(2) > div:nth-child(2) > span:nth-child(1)",
        "Ask": "#amsWrapper > div.mobilequotedetail > div.caontainer.quotetable.maincol > div > div.detailCol > div > div:nth-child(3) > div:nth-child(2) > span:nth-child(1)",
        "Prev. Close": "#amsWrapper > div.mobilequotedetail > div.caontainer.quotetable.maincol > div > div.detailCol > div > div.datablock.last > div:nth-child(2) > span:nth-child(1)",
        "Volume(K)": "#amsWrapper > div.mobilequotedetail > div.quotetable.subdetail.seccol > div > div:nth-child(1) > span:nth-child(1)",
        "Turnover(M)": "#amsWrapper > div.mobilequotedetail > div.quotetable.subdetail.seccol > div > div:nth-child(2) > span:nth-child(1)",
        "Spread": "#amsWrapper > div.mobilequotedetail > div.quotetable.subdetail.seccol > div > div:nth-child(3) > span:nth-child(1)",
        "Lot Size": "#amsWrapper > div.mobilequotedetail > div.quotetable.subdetail.seccol > div > div:nth-child(4) > span:nth-child(1)",
        "P/E": "#amsWrapper > div.mobilequotedetail > div.quotetable.subdetail.seccol > div > div:nth-child(5) > span:nth-child(1)",
        "%Yield": "#amsWrapper > div.mobilequotedetail > div.quotetable.subdetail.seccol > div > div:nth-child(6) > span:nth-child(1)",
        "Market Capital ($m)": "#amsWrapper > div.mobilequotedetail > div.quotetable.subdetail.seccol > div > div:nth-child(7) > span:nth-child(1)",
        "52 Week Range": "#amsWrapper > div.mobilequotedetail > div.quotetable.subdetail.seccol > div > div:nth-child(8) > span:nth-child(1)"


    }

    for key,value in x6.items():
        SQ1=driver.find_element(By.CSS_SELECTOR, value)
        SQ11=SQ1.text
        print(SQ11)
        extractSQ1=key
        assert extractSQ1==SQ11, "fail"

    mainbody=driver.find_element(By.TAG_NAME, 'body')
    mainbody.send_keys(Keys.PAGE_DOWN) 

    time.sleep(3)
    #driver.find_element(By.CSS_SELECTOR, "#highcharts-0 > svg > g.highcharts-range-selector-buttons > g:nth-child(2) > text > tspan").click()
    SQ2=driver.find_element(By.CSS_SELECTOR, "#containerTabs > li.item.menuItem.ng-scope.active > div").text
    print(SQ2)
    checkSQ2="Historical Chart"
    assert checkSQ2==SQ2, "fail"

    driver.find_element(By.CSS_SELECTOR, "#containerTabs > li:nth-child(2) > div").click()
    SQ3=driver.find_element(By.CSS_SELECTOR, "#containerTabs > li:nth-child(2) > div").text
    print(SQ3)
    checkSQ3="Related News"
    assert checkSQ3==SQ3, "fail"

    time.sleep(1)
    SQ4=driver.find_element(By.TAG_NAME, 'tr')   #extract first row data
    print(SQ4.text)
    #extractSQ4=SQ44
    SQ5=driver.find_element(By.TAG_NAME, 'td')  #extract first row data
    print(SQ5.text)
    
    driver.find_element(By.CSS_SELECTOR, "#containerTabs > li:nth-child(3) > div").click()
    SQ6_0=driver.find_element(By.CSS_SELECTOR, "#containerTabs > li.item.menuItem.ng-scope.active > div").text   #SQ6_0 var is the missing this test case befare
    print(SQ6_0)
    checkSQ6_0="Short Selling"
    assert checkSQ6_0==SQ6_0, "fail"


    x7={
        "Date": "#stockDetailTable > thead > tr > th.ng-scope.verticalCenter.centerAlign > span",
        "Volume(K)": "#stockDetailTable > thead > tr > th:nth-child(2) > span",
        "Turnover(M)": "#stockDetailTable > thead > tr > th:nth-child(3) > span",
        "Total Turnover(M)": "#stockDetailTable > thead > tr > th:nth-child(4) > span",
        "% of Short to Total Turnover": "#stockDetailTable > thead > tr > th:nth-child(5) > span",
        "% of Total Short Transactions": "#stockDetailTable > thead > tr > th:nth-child(6) > span",
        "Total Amount(M)": "#stockDetailTable > thead > tr > th:nth-child(7) > span"

    }

    for key, value in x7.items():
        SQ6=driver.find_element(By.CSS_SELECTOR, value)
        extractSQ6=SQ6.text
        print(extractSQ6)
        checkSQ6=key
        assert checkSQ6==extractSQ6, "fail"
        
    SQ7=driver.find_element(By.XPATH, '/html/body/div[1]/div[2]/main/div[2]/div/div/div/section/div/div/div[2]/div/div/div/div/div/div/div/div[1]/div[4]/div[2]/div[6]/div[1]/table/tbody/tr[1]')
    SQ77=SQ7.text
    print(SQ77)
    print(type(SQ77))
    if SQ77== "2025/03/24 2,930.00 131.33 1,009.56 13.01 0.33% 39,735.59" :
        print('true')
    else :
        print('false')

    SQ8=driver.find_element(By.TAG_NAME, 'td')
    SQ88=SQ8.text
    print(SQ88)
    print(type(SQ88))
    if SQ88=="2025/03/24":
        print('true')
    else:
        print('false')

    time.sleep(1)
    driver.find_element(By.CSS_SELECTOR, "#containerTabs > li:nth-child(4) > div").click()
    SQ9=driver.find_element(By.CSS_SELECTOR, "#containerTabs > li.item.menuItem.ng-scope.active > div").text
    print(SQ9)
    checkSQ9="Share Repurchase"
    assert checkSQ9==SQ9, "fail"
    x8={
        "Date": "#stockDetailTable > thead > tr > th.ng-scope.verticalCenter.centerAlign > span",
        "Number of Shares": "#stockDetailTable > thead > tr > th:nth-child(2) > span",
        "Highest Price": "#stockDetailTable > thead > tr > th:nth-child(3) > span",
        "Lowest Price": "#stockDetailTable > thead > tr > th:nth-child(4) > span"

    }

    for key, value in x8.items():
        SQ10=driver.find_element(By.CSS_SELECTOR, value)
        extractSQ10=SQ10.text
        print(extractSQ10)
        checkSQ10=key
        assert checkSQ10==extractSQ10, "fail"

    driver.find_element(By.CSS_SELECTOR, "#containerTabs > li:nth-child(5) > div").click()
    SQ11=driver.find_element(By.CSS_SELECTOR, "#containerTabs > li.item.menuItem.ng-scope.active > div").text
    print(SQ11)
    checkSQ11="Related Warrants"
    assert checkSQ11==SQ11, "fail"

    x9={
        "Code": "#stockDetailTable > thead > tr > th:nth-child(1) > span",
        "Name": "#stockDetailTable > thead > tr > th:nth-child(2) > span",
        "Price($)": "#stockDetailTable > thead > tr > th:nth-child(3) > span",
        "Change(%)": "#stockDetailTable > thead > tr > th:nth-child(4) > span",
        "Strike": "#stockDetailTable > thead > tr > th:nth-child(5) > span",
        "I.V.(%)": "#stockDetailTable > thead > tr > th:nth-child(6) > span",
        "Expiry Date": "#stockDetailTable > thead > tr > th.ng-scope.verticalCenter.centerAlign > span",
        "Effective Gearing": "#stockDetailTable > thead > tr > th:nth-child(8) > span",
        "Turnover(K)": "#stockDetailTable > thead > tr > th:nth-child(9) > span"


    }

    for key, value in x9.items():
        SQ12=driver.find_element(By.CSS_SELECTOR, value)
        extractSQ12=SQ12.text
        print(extractSQ12)
        checkSQ12=key
        assert checkSQ12==extractSQ12, "fail"

    SQ13=driver.find_elements(By.TAG_NAME, "td")   #find all table "td" data
    #print(SQ13)  check list of find_elements
    print(type(SQ13))   
    for SQ133 in SQ13:      #loop for extract all table data
        extract=SQ133.text
        print(extract)

    driver.find_element(By.CSS_SELECTOR, "#relatedWarrantTabs > li:nth-child(2) > div").click()
    x10={
        "Code": "#stockDetailTable > thead > tr > th:nth-child(1) > span",
        "Name": "#stockDetailTable > thead > tr > th:nth-child(2) > span",
        "Price($)": "#stockDetailTable > thead > tr > th:nth-child(3) > span",
        "Change(%)": "#stockDetailTable > thead > tr > th:nth-child(4) > span",
        "Strike": "#stockDetailTable > thead > tr > th:nth-child(5) > span",
        "I.V.(%)": "#stockDetailTable > thead > tr > th:nth-child(6) > span",
        "Expiry Date": "#stockDetailTable > thead > tr > th.ng-scope.verticalCenter.centerAlign > span",
        "Effective Gearing": "#stockDetailTable > thead > tr > th:nth-child(8) > span",
        "Turnover(K)": "#stockDetailTable > thead > tr > th:nth-child(9) > span"

    }

    for key, value in x10.items():
        SQ14=driver.find_element(By.CSS_SELECTOR, value)
        extractSQ14=SQ14.text
        print(extractSQ14)
        checkSQ14=key
        assert checkSQ14==extractSQ14
    
    time.sleep(1)
    SQ15=driver.find_element(By.TAG_NAME, 'td')
    SQ155=SQ15.text
    print(SQ155)
    print(type(SQ155))
    SQ1555="14662"
    if SQ155 == SQ1555:
        print('true')
    else:
        print("false")

    driver.find_element(By.CSS_SELECTOR, "#containerTabs > li:nth-child(6) > div").click()
    SQ16=driver.find_element(By.CSS_SELECTOR, "#containerTabs > li.item.menuItem.ng-scope.active > div").text
    print(SQ16)
    checkSQ16="Related CBBC"
    assert checkSQ16==SQ16, "fail"

    x11={
        "Code": "#stockDetailTable > thead > tr > th:nth-child(1) > span",
        "Name": "#stockDetailTable > thead > tr > th:nth-child(2) > span",
        "Price($)" : "#stockDetailTable > thead > tr > th:nth-child(3) > span",
        "Change(%)": "#stockDetailTable > thead > tr > th:nth-child(4) > span",
        "Strike": "#stockDetailTable > thead > tr > th:nth-child(5) > span",
        "Call Level": "#stockDetailTable > thead > tr > th:nth-child(6) > span",
        "Expiry Date": "#stockDetailTable > thead > tr > th.ng-scope.verticalCenter.centerAlign > span",
        "Turnover(K)": "#stockDetailTable > thead > tr > th:nth-child(8) > span"

    }

    for key, value in x11.items():
        SQ17=driver.find_element(By.CSS_SELECTOR, value)
        extractSQ17=SQ17.text
        print(extractSQ17)
        checkSQ17=key
        assert checkSQ17==extractSQ17, "fail"

    driver.find_element(By.CSS_SELECTOR, "#cbbcTabs > li:nth-child(2) > div").click()
    for key, value in x11.items():
        SQ18=driver.find_element(By.CSS_SELECTOR, value)
        extractSQ18=SQ18.text
        print(extractSQ18)
        checkSQ18=key
        assert checkSQ18==extractSQ18, "fail"

    mainbody=driver.find_element(By.TAG_NAME, 'body')
    mainbody.send_keys(Keys.PAGE_UP)

    time.sleep(1)
    driver.find_element(By.CSS_SELECTOR, "#portalWrapper > div > div > div > section > div > div > div.colNav > ul > li:nth-child(2) > div").click()
    time.sleep(1)
    SQ19=driver.find_element(By.CSS_SELECTOR, "#portalWrapper > div > div > div > section > div > div > div.colContent.mobilecontent > div > div > div > div > div > div > div > div.pagewrapper.shortselling.ng-scope > div.tracsactitem > div.ng-binding > span").text
    print(SQ19)
    checkSQ19="Total Short Sell Transactions :"
    assert checkSQ19==SQ19, "fail"

    x12={
        "Code": "#portalWrapper > div > div > div > section > div > div > div.colContent.mobilecontent > div > div > div > div > div > div > div > div.pagewrapper.shortselling.ng-scope > div.tableoverflow > div > table > thead > tr > th:nth-child(1)",
        "Name": "#portalWrapper > div > div > div > section > div > div > div.colContent.mobilecontent > div > div > div > div > div > div > div > div.pagewrapper.shortselling.ng-scope > div.tableoverflow > div > table > thead > tr > th:nth-child(2)",
        "Volume(K)": "#portalWrapper > div > div > div > section > div > div > div.colContent.mobilecontent > div > div > div > div > div > div > div > div.pagewrapper.shortselling.ng-scope > div.tableoverflow > div > table > thead > tr > th:nth-child(3)",
        "Turnover(M)": "#portalWrapper > div > div > div > section > div > div > div.colContent.mobilecontent > div > div > div > div > div > div > div > div.pagewrapper.shortselling.ng-scope > div.tableoverflow > div > table > thead > tr > th:nth-child(4)",
        "Total Turnover(M)": "#portalWrapper > div > div > div > section > div > div > div.colContent.mobilecontent > div > div > div > div > div > div > div > div.pagewrapper.shortselling.ng-scope > div.tableoverflow > div > table > thead > tr > th:nth-child(5)",
        "% of Short to Total Turnover": "#portalWrapper > div > div > div > section > div > div > div.colContent.mobilecontent > div > div > div > div > div > div > div > div.pagewrapper.shortselling.ng-scope > div.tableoverflow > div > table > thead > tr > th:nth-child(6)",
        "% of Total Short Transaction": "#portalWrapper > div > div > div > section > div > div > div.colContent.mobilecontent > div > div > div > div > div > div > div > div.pagewrapper.shortselling.ng-scope > div.tableoverflow > div > table > thead > tr > th:nth-child(7)"


    }

    for key,value in x12.items():
        SQ20=driver.find_element(By.CSS_SELECTOR, value)
        extractSQ20=SQ20.text
        print(extractSQ20)
        checkSQ20=key
        assert checkSQ20==extractSQ20, "fail"

    time.sleep(1)
    SQ21=driver.find_element(By.TAG_NAME, 'td')  #td, 00001
    extractSQ21=SQ21.text
    print(extractSQ21)
    time.sleep(1)
    SQ211=driver.find_element(By.CSS_SELECTOR, "#data-container > tr:nth-child(1)")
    extractSQ211=SQ211.text
    print(extractSQ211)
    checkSQ211="00001 CKH HOLDINGS 835.50 37.78 373.10 10.13 0.16%"  #last 15 min delay short sell data in real time
    if checkSQ211==extractSQ211:
        print('true')
    else:
        print('fail')  #expected is fail because the data is real time 15 min delay about short sell
        
    mainbody=driver.find_element(By.TAG_NAME, 'body')
    mainbody.send_keys(Keys.PAGE_DOWN)
    time.sleep(1)
    for i in range(3, 5):
        time.sleep(1)
        x=driver.find_element(By.CSS_SELECTOR, f"#pagination-container > div > div.paginationjs-pages > ul > li:nth-child({i})")
        x.click()

    mainbody=driver.find_element(By.TAG_NAME, 'body')
    mainbody.send_keys(Keys.PAGE_UP)
    


Stock_Quote_tab()
time.sleep(1)
def CompInfo_tab():
    driver.find_element(By.CSS_SELECTOR, "#app > div.Portalweb-mainNav > div > header > section.global_nav > div > div > ul > li:nth-child(5) > a.close-nav.ng-binding").click()

    x13_0={
        "Stock Code": "/html/body/div[1]/div[2]/main/div[2]/div/div/div/section/div/div/div[2]/div/div/div/div/div/div/div/div[1]/div[1]/div[1]/span[1]",
        "CK Hutchison Holdings Limited (00001)": "/html/body/div[1]/div[2]/main/div[2]/div/div/div/section/div/div/div[2]/div/div/div/div/div/div/div/div[1]/div[2]",
        "Company Profile": "/html/body/div[1]/div[2]/main/div[2]/div/div/div/section/div/div/div[2]/div/div/div/div/div/div/div/div[1]/div[3]/div[1]/ol/li[1]/a",
        "Financial Record": "/html/body/div[1]/div[2]/main/div[2]/div/div/div/section/div/div/div[2]/div/div/div/div/div/div/div/div[1]/div[3]/div[1]/ol/li[2]/a",   #full xpath, work
        "Financial Ratios": "/html/body/div[1]/div[2]/main/div[2]/div/div/div/section/div/div/div[2]/div/div/div/div/div/div/div/div[1]/div[3]/div[1]/ol/li[3]/a",
        "Dividend": "/html/body/div[1]/div[2]/main/div[2]/div/div/div/section/div/div/div[2]/div/div/div/div/div/div/div/div[1]/div[3]/div[1]/ol/li[4]/a",
        "Capital Changes": "/html/body/div[1]/div[2]/main/div[2]/div/div/div/section/div/div/div[2]/div/div/div/div/div/div/div/div[1]/div[3]/div[1]/ol/li[5]/a",
        "Expert Corner": "/html/body/div[1]/div[2]/main/div[2]/div/div/div/section/div/div/div[2]/div/div/div/div/div/div/div/div[1]/div[3]/div[1]/ol/li[6]/a"
    
    
    }

    CI0_1=driver.find_element(By.XPATH, x13_0.get("Stock Code"))
    extractCI0_1=CI0_1.text
    print(extractCI0_1)
    checkCI0_1="Stock Code"
    assert checkCI0_1==extractCI0_1, "fail"

    CI0_2=driver.find_element(By.XPATH, x13_0.get("CK Hutchison Holdings Limited (00001)"))
    extractCI0_2=CI0_2.text
    print(extractCI0_2)
    checkCI0_2="CK Hutchison Holdings Limited (00001)"
    assert checkCI0_2==extractCI0_2, "fail"

    CI0_0=driver.find_element(By.XPATH, x13_0.get("Company Profile"))
    extractCI0_0=CI0_0.text
    print(extractCI0_0)
    checkCI0_0="Company Profile"
    assert checkCI0_0==extractCI0_0, "fail"

    CI0=driver.find_element(By.XPATH, x13_0.get("Financial Record"))
    extractCI0=CI0.text
    print(extractCI0)
    checkCI0="Financial Record"
    assert checkCI0==extractCI0, "fail"

    CI1=driver.find_element(By.XPATH, x13_0.get("Financial Ratios"))
    extractCI1=CI1.text
    print(extractCI1)
    checkCI1="Financial Ratios"
    assert checkCI1==extractCI1, "fail"

    CI2=driver.find_element(By.XPATH, x13_0.get("Dividend"))
    extractCI2=CI2.text
    print(extractCI2)
    checkCI2="Dividend"
    assert checkCI2==extractCI2, "fail"

    CI3=driver.find_element(By.XPATH, x13_0.get("Capital Changes"))
    extractCI3=CI3.text
    print(extractCI3)
    checkCI3="Capital Changes"
    assert checkCI3==extractCI3, "fail"

    CI4=driver.find_element(By.XPATH, x13_0.get("Expert Corner"))
    extractCI4=CI4.text
    print(extractCI4)
    checkCI4="Expert Corner"
    assert checkCI4==extractCI4, "fail"

    x13={
        "Li Tzar Kuoi, Victor": "#containerCompanyProfile > ol > li:nth-child(1) > div.ng-binding",
        "Li Tzar Kuoi, Victor (Chairman and Executive Director)": "#containerCompanyProfile > ol > li:nth-child(2) > div:nth-child(2) > span:nth-child(1)",  
        "Fok Kin Ning, Canning (Deputy Chairman and Executive Director)": "#containerCompanyProfile > ol > li:nth-child(2) > div:nth-child(2) > span:nth-child(2)"

    
    }
    
    
    for key,value in x13.items():
        CI5=driver.find_element(By.CSS_SELECTOR, value)
        extractCI5=CI5.text
        print(extractCI5)
        checkCI5=key
        assert checkCI5==extractCI5, "fail"

   
    CI6=driver.find_element(By.XPATH, '/html/body/div[1]/div[2]/main/div[2]/div/div/div/section/div/div/div[2]/div/div/div/div/div/div/div/div[1]/div[3]/div[2]/div[1]/ol/li[2]/div[2]')  #new method for checking the content
    extractCI6=CI6.text
    print(extractCI6)       #new method for checking the content
    exlist=[]           #new method for checking the content
    exlist.append(extractCI6)       #new method for checking the content
    print(exlist)
    checkCI6=['Li Tzar Kuoi, Victor (Chairman and Executive Director)\nFok Kin Ning, Canning (Deputy Chairman and Executive Director)\nFrank John SIXT (Co-Managing Director and Executive Director and Finance Director)\nLAI Kai Ming, Dominic (Co-Managing Director and Executive Director)\nKAM Hing Lam (Deputy Managing Director and Executive Director)\nIP Tak Chuen, Edmond (Deputy Managing Director and Executive Director)\nEdith Shih (Executive Director)\nAndrew John Hunter (Executive Director)\nChow Kun Chee, Roland (Non-Executive Director)\nLee Yeh Kwong, Charles (Non-Executive Director)\nWOO Mo Fong, Susan (Non-Executive Director)\nWong Kwai Lam (Independent Non-Executive Director)\nPaul Joseph Tighe (Independent Non-Executive Director)\nLau Yau Fun, Sophie (Independent Non-Executive Director)\nPhilip Lawrence Kadoorie (Independent Non-Executive Director)\nChow Ching Yee, Cynthia (Independent Non-Executive Director)\nTsim Sin Ling, Ruth (Independent Non-Executive Director)\nGraeme Allan Jack (Independent Non-Executive Director)']
    if exlist==checkCI6:
        print('true')
    else:
        print('false')   #new method for checking the content

    CI7=driver.find_element(By.XPATH, '/html/body/div[1]/div[2]/main/div[2]/div/div/div/section/div/div/div[2]/div/div/div/div/div/div/div/div[1]/div[3]/div[2]/div[1]/ol/li[3]/div[2]/span[1]')  #Principal Bankers data
    extractCI7=CI7.text
    CI8=driver.find_element(By.XPATH, '/html/body/div[1]/div[2]/main/div[2]/div/div/div/section/div/div/div[2]/div/div/div/div/div/div/div/div[1]/div[3]/div[2]/div[1]/ol/li[3]/div[2]/span[2]')
    extractCI8=CI8.text
    CI9=driver.find_element(By.XPATH, '/html/body/div[1]/div[2]/main/div[2]/div/div/div/section/div/div/div[2]/div/div/div/div/div/div/div/div[1]/div[3]/div[2]/div[1]/ol/li[4]/div[2]/span')
    extractCI9=CI9.text
    CI10=driver.find_element(By.XPATH, '/html/body/div[1]/div[2]/main/div[2]/div/div/div/section/div/div/div[2]/div/div/div/div/div/div/div/div[1]/div[3]/div[2]/div[1]/ol/li[5]/div[2]/span')
    extractCI10=CI10.text
    CI11=driver.find_element(By.XPATH, '/html/body/div[1]/div[2]/main/div[2]/div/div/div/section/div/div/div[2]/div/div/div/div/div/div/div/div[1]/div[3]/div[2]/div[1]/ol/li[6]/div[2]/span')
    extractCI11=CI11.text
    CI12=driver.find_element(By.XPATH, '/html/body/div[1]/div[2]/main/div[2]/div/div/div/section/div/div/div[2]/div/div/div/div/div/div/div/div[1]/div[3]/div[2]/div[1]/ol/li[7]/div[2]/span')
    extractCI12=CI12.text
    CI13=driver.find_element(By.XPATH, '/html/body/div[1]/div[2]/main/div[2]/div/div/div/section/div/div/div[2]/div/div/div/div/div/div/div/div[1]/div[3]/div[2]/div[1]/ol/li[8]/div[2]/span')
    extractCI13=CI13.text
    CI14=driver.find_element(By.XPATH, '/html/body/div[1]/div[2]/main/div[2]/div/div/div/section/div/div/div[2]/div/div/div/div/div/div/div/div[1]/div[3]/div[2]/div[1]/ol/li[9]/div[2]/span')
    extractCI14=CI14.text
    CI15=driver.find_element(By.XPATH, '/html/body/div[1]/div[2]/main/div[2]/div/div/div/section/div/div/div[2]/div/div/div/div/div/div/div/div[1]/div[3]/div[2]/div[1]/ol/li[10]/div[2]/span')
    extractCI15=CI15.text
    CI16=driver.find_element(By.XPATH, '/html/body/div[1]/div[2]/main/div[2]/div/div/div/section/div/div/div[2]/div/div/div/div/div/div/div/div[1]/div[3]/div[2]/div[1]/ol/li[11]/div[2]/span')
    extractCI16=CI16.text
    CI17=driver.find_element(By.XPATH, '/html/body/div[1]/div[2]/main/div[2]/div/div/div/section/div/div/div[2]/div/div/div/div/div/div/div/div[1]/div[3]/div[2]/div[1]/ol/li[12]/div[2]/span')
    extractCI17=CI17.text
    CI18=driver.find_element(By.XPATH, '/html/body/div[1]/div[2]/main/div[2]/div/div/div/section/div/div/div[2]/div/div/div/div/div/div/div/div[1]/div[3]/div[2]/div[1]/ol/li[13]/div[2]/span')
    extractCI18=CI18.text
    exlist1=[]
    exlist1.append(extractCI7)
    exlist1.append(extractCI8)
    exlist1.append(extractCI9)
    exlist1.append(extractCI10)
    exlist1.append(extractCI11)
    exlist1.append(extractCI12)
    exlist1.append(extractCI13)
    exlist1.append(extractCI14)
    exlist1.append(extractCI15)
    exlist1.append(extractCI16)
    exlist1.append(extractCI17)
    exlist1.append(extractCI18)
   
    print(exlist1)
    checklist=['The HongKong and Shanghai Banking Corporation Limited', 'Bank of China (Hong Kong) Limited', 'Edith SHIH', "48th Floor, Cheung Kong Center, 2 Queen's Road Central, Hong Kong", '(852) 2128-1188', '(852) 2128-1705', 'XXXXXXXXXXXXXXXX', '3,830,044,500', '173,501.02', 'CK Hutchison has five core businesses - ports and related services, retail, infrastructure, energy and telecommunications.', "The operating environment for the Group's businesses is expected to be both volatile and unpredictable. In such an environment, the Group will constrain capital spending and new investment and focus on stringent cash flow management. We will also task all our businesses to increase productivity and reduce operating spending, in particular through the rapid adoption of suitable emerging technology tools. Lastly our strong balance sheet and liquidity position ensure that the Group will be able to maintain a strong financial profile even in the severest of market conditions.I would like to thank the Board of Directors and all our dedicated employees around the world for their continued loyalty, diligence, professionalism and contributions to the Group. Source: CK Hutchison (00001) Annual Results Announcement.", 'Li Ka-Shing & Family']
    if exlist1==checklist:
        print('true')
    else:
        print('false')

    x14={
        "The HongKong and Shanghai Banking Corporation Limited": "#containerCompanyProfile > ol > li:nth-child(3) > div:nth-child(2) > span:nth-child(1)",
        "Bank of China (Hong Kong) Limited": "#containerCompanyProfile > ol > li:nth-child(3) > div:nth-child(2) > span:nth-child(2)",
        "Edith SHIH": "#containerCompanyProfile > ol > li:nth-child(4) > div:nth-child(2) > span",
        "48th Floor, Cheung Kong Center, 2 Queen's Road Central, Hong Kong": "#containerCompanyProfile > ol > li:nth-child(5) > div:nth-child(2) > span",
        "(852) 2128-1188": "#containerCompanyProfile > ol > li:nth-child(6) > div:nth-child(2) > span",
        "(852) 2128-1705": "#containerCompanyProfile > ol > li:nth-child(7) > div:nth-child(2) > span",
        "XXXXXXXXXXXXXXXX": "#containerCompanyProfile > ol > li:nth-child(8) > div:nth-child(2) > span",
        "3,830,044,500": "#containerCompanyProfile > ol > li:nth-child(9) > div:nth-child(2) > span",
        #"173,501.02": "#containerCompanyProfile > ol > li:nth-child(10) > div:nth-child(2) > span",             #MktCap (m) may change   old value 173,501.02
        "CK Hutchison has five core businesses - ports and related services, retail, infrastructure, energy and telecommunications.": "#containerCompanyProfile > ol > li:nth-child(11) > div:nth-child(2) > span",
        "The operating environment for the Group's businesses is expected to be both volatile and unpredictable. In such an environment, the Group will constrain capital spending and new investment and focus on stringent cash flow management. We will also task all our businesses to increase productivity and reduce operating spending, in particular through the rapid adoption of suitable emerging technology tools. Lastly our strong balance sheet and liquidity position ensure that the Group will be able to maintain a strong financial profile even in the severest of market conditions.I would like to thank the Board of Directors and all our dedicated employees around the world for their continued loyalty, diligence, professionalism and contributions to the Group. Source: CK Hutchison (00001) Annual Results Announcement.": "#containerCompanyProfile > ol > li:nth-child(12) > div:nth-child(2) > span",
        "Li Ka-Shing & Family": "#containerCompanyProfile > ol > li:nth-child(13) > div:nth-child(2) > span"

    }

    for key, value in x14.items():
        CI19=driver.find_element(By.CSS_SELECTOR, value)
        extractCI19=CI19.text
        print(extractCI19)
        checkCI9=key
        assert checkCI9==extractCI19, "fail"

    driver.find_element(By.XPATH, '/html/body/div[1]/div[2]/main/div[2]/div/div/div/section/div/div/div[2]/div/div/div/div/div/div/div/div[1]/div[3]/div[1]/ol/li[2]/a').click()   #financial record
    x15={
        "Profit & Loss Account": "#containerFinancialRecord > div > div:nth-child(1)",
        "Balance Sheet": "#containerFinancialRecord > div > div:nth-child(3)"

    }

    for key, value in x15.items():
        CI20=driver.find_element(By.CSS_SELECTOR, value)
        extractCI20=CI20.text
        print(extractCI20)
        checkIC20=key
        assert checkIC20==extractCI20, "fail"

    CI21=driver.find_element(By.CSS_SELECTOR, "#containerFinancialRecord > div > div:nth-child(2)")
    extractCI21=CI21.text
    exlist2=[]
    exlist2.append(extractCI21)
    print(extractCI21)
    print(exlist2)
    checlist2=['Date(DD/MM/YY)\n31/12/2024\n31/12/2023\n31/12/2022\nHKD(M)\nHKD(M)\nHKD(M)\nTurnover\n281,351.00\n275,575.00\n262,497.00\nOperating Profit/(Loss)\n25,302.00\n29,311.00\n41,741.00\nExceptional Items\n364.00\n2,057.00\n27,767.00\nProfit/(Loss) Before Tax\n28,570.00\n33,212.00\n51,933.00\nProfit/(Loss) After Tax\n17,088.00\n23,500.00\n36,680.00']
    if exlist2==checlist2:
        print('true')
    else:
        print('false')


    CI22=driver.find_element(By.CSS_SELECTOR, "#containerFinancialRecord > div > div:nth-child(4)")
    extractCI22=CI22.text
    exlist3=[]
    exlist3.append(extractCI22)
    print(extractCI22)
    print(exlist3)
    checklist3=['Date(DD/MM/YY)\n31/12/2024\n31/12/2023\n31/12/2022\nHKD(M)\nHKD(M)\nHKD(M)\nCurrent Assets\n192,193.00\n202,386.00\n224,275.00\nNon-current Assets\n920,349.00\n956,517.00\n924,162.00\nTotal Assets\n1,112,542.00\n1,158,903.00\n1,148,437.00\nCurrent Liabilities\n130,985.00\n162,525.00\n176,515.00\nNon-current Liabilities\n328,965.00\n325,829.00\n324,613.00\nTotal Liabilities\n459,950.00\n488,354.00\n501,128.00\n      Total Equity\n652,592.00\n670,549.00\n647,309.00']
    if exlist3==checklist3:
        print('true')
    else:
        print('false')


    driver.find_element(By.XPATH, '/html/body/div[1]/div[2]/main/div[2]/div/div/div/section/div/div/div[2]/div/div/div/div/div/div/div/div[1]/div[3]/div[1]/ol/li[3]/a').click()
    CI23=driver.find_element(By.CSS_SELECTOR, '#containerFinancialRatios')   #financial ratios
    extractCI23=CI23.text
    exlist4=[]
    exlist4.append(extractCI23)
    print(extractCI23)
    print(exlist4)
    checklist4=['Date(DD/MM/YY)\n31/12/2024\n31/12/2023\n31/12/2022\nReturn On Asset (ROA)\n1.54%\n2.03%\n3.19%\nReturn On Equity (ROE)\n2.62%\n3.50%\n5.67%\nNet Profit Margin\n6.07%\n8.53%\n13.97%\nOperating Margin\n8.99%\n10.64%\n15.90%\nDebt To Equity Ratio\n70.48%\n72.83%\n77.42%\nAsset To Equity Ratio\n170.48%\n172.83%\n177.42%\nCurrent Ratio(x)\n146.73%\n124.53%\n127.06%']
    if exlist4==checklist4:
        print('true')
    else:
        print('false')  


    driver.find_element(By.XPATH, '/html/body/div[1]/div[2]/main/div[2]/div/div/div/section/div/div/div[2]/div/div/div/div/div/div/div/div[1]/div[3]/div[1]/ol/li[4]/a').click()
    CI24=driver.find_element(By.CSS_SELECTOR, "#containerDividend")     #dividend
    extractCI24=CI24.text
    exlist5=[]
    exlist5.append(extractCI24)
    print(extractCI24)
    print(exlist5)
    checklist5=['Announce Date\nEx-Date\nPayable Date\nCurrency\nAmount (cent)\nType\n20/03/2025\n27/05/2025\n12/06/2025\nHKD\n151.40\nFinal\n15/08/2024\n13/09/2024\n26/09/2024\nHKD\n68.80\nInterim\n21/03/2024\n28/05/2024\n13/06/2024\nHKD\n177.50\nFinal\n03/08/2023\n04/09/2023\n14/09/2023\nHKD\n75.60\nInterim\n16/03/2023\n23/05/2023\n08/06/2023\nHKD\n208.60\nFinal\n04/08/2022\n05/09/2022\n16/09/2022\nHKD\n84.00\nInterim\n17/03/2022\n24/05/2022\n09/06/2022\nHKD\n186.00\nFinal\n05/08/2021\n06/09/2021\n16/09/2021\nHKD\n80.00\nInterim\n18/03/2021\n18/05/2021\n03/06/2021\nHKD\n170.00\nFinal\n06/08/2020\n07/09/2020\n17/09/2020\nHKD\n61.40\nInterim\n19/03/2020\n19/05/2020\n29/05/2020\nHKD\n230.00\nFinal\n01/08/2019\n02/09/2019\n12/09/2019\nHKD\n87.00\nInterim']
    if exlist5==checklist5:
        print('true')
    else:
        print('false')


    driver.find_element(By.XPATH, '/html/body/div[1]/div[2]/main/div[2]/div/div/div/section/div/div/div[2]/div/div/div/div/div/div/div/div[1]/div[3]/div[1]/ol/li[5]/a').click()   
    time.sleep(1)
  
    x16={
        "Share Placement": "#containerCapitalChanges > div:nth-child(1)",
        "Issues": "#containerCapitalChanges > div:nth-child(3)",
        "Share Repurchase": "#containerCapitalChanges > div:nth-child(5)",
        "Announcement Date":"#containerCapitalChanges > div:nth-child(2) > ol > li > div.centerAlign.lightBlueBackground > span",
        "No. of Placing Shares": "#containerCapitalChanges > div:nth-child(2) > ol > li > div:nth-child(2) > span",
        "Price ($)": "#containerCapitalChanges > div:nth-child(2) > ol > li > div:nth-child(3) > span",
        "Ex-Date": "#containerCapitalChanges > div:nth-child(4) > ol > li > div.centerAlign.lightBlueBackground > span",
        "Type": "#containerCapitalChanges > div:nth-child(4) > ol > li > div:nth-child(2) > span",
        "Description": "#containerCapitalChanges > div:nth-child(4) > ol > li > div:nth-child(3) > span"

    }

    for key, value in x16.items():
        CI25=driver.find_element(By.CSS_SELECTOR, value)
        extractCI25=CI25.text
        print(extractCI25)
        checkCI25=key
        assert checkCI25==extractCI25, "fail"
        
    
    CI26=driver.find_element(By.CSS_SELECTOR, "#containerCapitalChanges > div:nth-child(6)")  #capital changes
    extractCI26=CI26.text
    exlist6=[]
    exlist6.append(extractCI26)
    print(extractCI26)
    print(exlist6)
    checklist6=['Date Of Repurchase No. of Securities Highest Price ($) Lowest Price ($)\n08/12/2022 210,000 44.000 43.700\n07/12/2022 1,760,000 44.000 43.850\n02/12/2022 480,000 44.000 43.950\n28/11/2022 650,000 43.500 42.250\n24/11/2022 160,000 43.500 43.450\n21/11/2022 510,000 43.650 43.000\n18/11/2022 670,000 43.500 43.400\n22/03/2022 50,000 56.850 56.850\n22/12/2021 100,000 49.400 49.250\n20/12/2021 82,500 49.800 49.550']
    if exlist6==checklist6:
        print('true')
    else:
        print('false')


    mainbody=driver.find_element(By.TAG_NAME, 'body')
    mainbody.send_keys(Keys.PAGE_DOWN)
    time.sleep(1)
    for i in range(2,6):
        driver.find_element(By.CSS_SELECTOR, f"#pagination-container > div > div.paginationjs-pages > ul > li:nth-child({i})").click()
    
    mainbody=driver.find_element(By.TAG_NAME, 'body')
    mainbody.send_keys(Keys.PAGE_UP)
    time.sleep(1)
    driver.find_element(By.XPATH, '/html/body/div[1]/div[2]/main/div[2]/div/div/div/section/div/div/div[2]/div/div/div/div/div/div/div/div[1]/div[3]/div[1]/ol/li[6]/a').click()  #expert corner
    driver.find_element(By.XPATH, '/html/body/div[1]/div[2]/main/div[2]/div/div/div/section/div/div/div[1]/ul/li[2]/div').click()
    time.sleep(1)
    
    x17={
        "Sector Comparison": "#containerTabs > tbody > tr > td:nth-child(1) > div",
        "Sector Performance": "#containerTabs > tbody > tr > td:nth-child(2) > div",
        "Main Sectors": "#sectorComp > table > thead > tr > th:nth-child(1)",
        "Sub Sector(s)": "#sectorComp > table > thead > tr > th:nth-child(2)"

    }
    for key,value in x17.items():
        CI27=driver.find_element(By.CSS_SELECTOR, value)
        extractCI27=CI27.text
        print(extractCI27)
        checkCI27=key
        assert checkCI27==extractCI27, "fail"

    CI28=driver.find_element(By.CSS_SELECTOR, "#sectorComp > table > tbody > tr > td:nth-child(1) > div > select")
    extractCI28=CI28.text
    exlist7=[]
    exlist7.append(extractCI28)
    print(extractCI28)
    print(exlist7)
    checklist7=['Conglomerates\nAutomobiles\nFood & Beverages\nHousehold & Personal Products\nHousehold Durables\nLeisure Equipment & Products\nTextiles, Apparel & Luxury Goods\nAgricultural Products\nCoal\nOil & Gas\nBanks\nDiversified Financial Services\nInsurance\nHealth Care Equipment & Services\nPharmaceuticals & Biotechnology\nIndustrial Goods\nIndustrial Machinery & Equipment\nSemiconductors\nSoftware & Services\nIT Hardware & Equipment\nChemicals\nConstruction Materials\nContainers & Packaging\nMetals & Mining\nPaper & Forest Products\nGold & Precious Metals\nConstruction\nProperties\nSupport Services\nMedia & Entertainment\nRetailing\nHotels, Restaurants & Leisure\nTransportation\nTelecommunications\nUtilities\nExchange Traded Funds\nReal Estate Investment Trusts\nOther Unit Trusts/Mutual Funds\nLeveraged and Inverse Products\nSpecial Purpose Acquisition Company\nSpecialist Technology']
    if checklist7==exlist7:
        print('true')
    else:
        print('false')
      
    CI29=driver.find_element(By.CSS_SELECTOR, "#sectorComp > table > tbody > tr > td:nth-child(2) > div > select")
    extractCI29=CI29.text
    exlist8=[]
    exlist8.append(extractCI29)
    print(extractCI29)
    print(exlist8)
    
    for i in range(1,42):       #check sub sector(s)
        perfield=driver.find_element(By.CSS_SELECTOR, f"#sectorComp > table > tbody > tr > td:nth-child(1) > div > select > option:nth-child({i})")
        perfield.click()
        CI30=driver.find_element(By.CSS_SELECTOR, "#sectorComp > table > tbody > tr > td:nth-child(2) > div > select")
        extractCI30=CI30.text
        print(extractCI30)
        exlist9=[]
        exlist9.append(extractCI30)
        print(exlist9)


    CI31=driver.find_element(By.CSS_SELECTOR, "#sectorComp > div > div.articlesearch > div:nth-child(1) > span.ng-binding")   
    extractCI31=CI31.text
    print(extractCI31)
    checkCI31="Select below stock(s) to compare"
    assert checkCI31==extractCI31, "fail"

    CI32=driver.find_element(By.CSS_SELECTOR, "#sectorComp > div > div.articlesearch > div:nth-child(1) > span:nth-child(2) > select")
    extractCI32=CI32.text
    exlist10=[]
    exlist10.append(extractCI32)
    print(extractCI32)
    print(exlist10)
    checklist8 = ['Price & Valuation\nGrowth Trends\nFinancial Strength\nManagement Effectiveness\nDividend History']
    if checklist8==exlist10:
        print('true')
    else:
        print('false')

    CI33=driver.find_element(By.CSS_SELECTOR, "#sectorComp > div > div.ng-scope > div.tableoverflow.marginT > ol > li.title")  
    extractCI33=CI33.text
    exlist11=[]
    exlist11.append(extractCI33)
    print(extractCI33)
    print(exlist11)
    checklist9=['Stock Code\nCompany Name\nNominal ($)\nChange ($)\nDay H/L ($)\n52-wk H/L ($)\nMktCap ($M)']
    if checklist9==exlist11:
        print('true')
    else:
        print('false')

    CI34=driver.find_element(By.CSS_SELECTOR, "#sectorComp > div > div.articlesearch > div:nth-child(2) > button.clearbtn.ng-binding").text
    print(CI34)
    checkCI34="Clear"
    assert checkCI34==CI34, "fail"

    CI35=driver.find_element(By.CSS_SELECTOR, "#sectorComp > div > div.articlesearch > div:nth-child(2) > button.searchbtn.ng-binding").text
    print(CI35)
    checkCI35="Compare"
    assert checkCI35==CI35, "fail"

    driver.find_element(By.CSS_SELECTOR, "#containerTabs > tbody > tr > td:nth-child(2) > div").click()  #sector performance
    time.sleep(3)
    CI36=driver.find_element(By.XPATH, '/html/body/div[1]/div[2]/main/div[2]/div/div/div/section/div/div/div[2]/div/div/div/div/div/div/div/div[1]/div[2]/div/div/div/div').text  #full xpath
    exlist12=[]
    exlist12.append(CI36)
    print(CI36)
    print(exlist12)
    checklist10=['Fall >4%\nFall 2-4%\nFall 0-2%\nRise 0-2%\nRise 2-4%\nRise >4%']
    if checklist10==exlist12:
        print('true')
    else:
        print('false')

    driver.find_element(By.CSS_SELECTOR, "#portalWrapper > div > div > div > section > div > div > div.colNav > ul > li:nth-child(3) > div").click()  #sector performance tab
    time.sleep(1)
    CI37=driver.find_element(By.XPATH, '/html/body/div[1]/div[2]/main/div[2]/div/div/div/section/div/div/div[2]/div/div/div/div/div/div/div/div[1]/div/div/div/div').text
    exlist13=[]
    exlist13.append(CI37)
    print(CI37)
    print(exlist13)
    checklist11=['Fall >4%\nFall 2-4%\nFall 0-2%\nRise 0-2%\nRise 2-4%\nRise >4%']
    if checklist11==exlist13:
        print('true')
    else:
        print('false')


    driver.find_element(By.CSS_SELECTOR, "#portalWrapper > div > div > div > section > div > div > div.colNav > ul > li:nth-child(4) > div").click()  #stock screener tab
    time.sleep(1)
    
    CI38=driver.find_element(By.CSS_SELECTOR, "#portalWrapper > div > div > div > section > div > div > div.colContent.mobilecontent > div > div > div > div > div > div > div > div.pagewrapper.sectorComparison.stockScreener.ng-scope > span.hidden-xs > table")
    extractCI38=CI38.text
    exlist14=[]
    exlist14.append(extractCI38)
    print(extractCI38)
    print(exlist14)
    checklist12=['Market Cap\nMicro\nSmall\nMid\nLarge\nMega\nP/E Ratio\n<5\n5 to 10\n10 to 20\n20 to 30\n>30\nDiv Yield\n<1%\n1% to 3%\n3% to 5%\n5% to 10%\n>10%\nMA 10\n<-20%\n-20% to -5%\n+/-5%\n5% to 20%\n>20%\nRSI9\n<5\n5 to 10\n10 to 30\n30 to 70\n>70\n7D Price Range\n<-50%\n-50% to -10%\n+/-10%\n10% to 50%\n>50%\n52W Price Range\n<-50%\n-50% to -10%\n+/-10%\n10% to 50%\n>50%']
    if checklist12==exlist14:
        print('true')
    else:
        print('false')
    
    
    CI39=driver.find_element(By.CSS_SELECTOR, "#portalWrapper > div > div > div > section > div > div > div.colContent.mobilecontent > div > div > div > div > div > div > div > div.pagewrapper.sectorComparison.stockScreener.ng-scope > div.sectorheader.marginT > div")
    extractCI39=CI39.text
    print(extractCI39)
    checkCI40="Sector"
    assert checkCI40==extractCI39, "fail"
    
    CI40=driver.find_element(By.CSS_SELECTOR, "#portalWrapper > div > div > div > section > div > div > div.colContent.mobilecontent > div > div > div > div > div > div > div > div.pagewrapper.sectorComparison.stockScreener.ng-scope > table > thead > tr > th:nth-child(1)")
    extractCI40=CI40.text
    print(extractCI40)
    checkCI41="Main Sectors"
    assert checkCI41==extractCI40, "fail"

    CI41=driver.find_element(By.CSS_SELECTOR, "#portalWrapper > div > div > div > section > div > div > div.colContent.mobilecontent > div > div > div > div > div > div > div > div.pagewrapper.sectorComparison.stockScreener.ng-scope > table > thead > tr > th:nth-child(2)")
    extractCI41=CI41.text
    print(extractCI41)
    checkCI42="Sub Sector(s)"
    assert checkCI42==extractCI41, "fail"        

    mainbody=driver.find_element(By.TAG_NAME, 'body')
    mainbody.send_keys(Keys.PAGE_DOWN)
    time.sleep(1)
    for i in range(1,42):
        perfield1=driver.find_element(By.XPATH, f'/html/body/div[1]/div[2]/main/div[2]/div/div/div/section/div/div/div[2]/div/div/div/div/div/div/div/div[1]/table/tbody/tr/td[1]/div/select/option[{i}]')
        perfield1.click()                       
        print(perfield1.text)
        perfield2=driver.find_element(By.CSS_SELECTOR, "#portalWrapper > div > div > div > section > div > div > div.colContent.mobilecontent > div > div > div > div > div > div > div > div.pagewrapper.sectorComparison.stockScreener.ng-scope > table > tbody > tr > td:nth-child(2) > div")
        perfield2.text
        print(perfield2.text)
        exlist15=[]
        exlist15.append(perfield1.text)
        exlist15.append(perfield2.text)
        print(exlist15)
       
    CI42=driver.find_element(By.CSS_SELECTOR, "#portalWrapper > div > div > div > section > div > div > div.colContent.mobilecontent > div > div > div > div > div > div > div > div.pagewrapper.sectorComparison.stockScreener.ng-scope > div.mobilePadding.marginT > span:nth-child(1)").text
    checkCI43=CI42
    print(checkCI43)
    assert checkCI43==CI42, "fail"

    driver.find_element(By.CSS_SELECTOR, "#portalWrapper > div > div > div > section > div > div > div.colContent.mobilecontent > div > div > div > div > div > div > div > div.pagewrapper.sectorComparison.stockScreener.ng-scope > div.mobilePadding.marginT > input:nth-child(3)").click()
    CI43=driver.find_element(By.CSS_SELECTOR, "#portalWrapper > div > div > div > section > div > div > div.colContent.mobilecontent > div > div > div > div > div > div > div > div.pagewrapper.sectorComparison.stockScreener.ng-scope > div.dataTables_wrapper.dataTables_wrapper_portal > div.tableoverflow > table > thead > tr").text
    checkCI44=CI43
    exlist16=[]
    exlist16.append(checkCI44)
    print(checkCI44)
    print(exlist16)
    checklist13=['Stock Code Name Market Cap(M) P/E Ratio Div Yield Sector MA 10 RSI9 7D Price Range 52W Price Range']
    if checklist13==exlist16:
        print('true')
    else:
        print('false')

    mainbody=driver.find_element(By.TAG_NAME, 'body')
    mainbody.send_keys(Keys.PAGE_UP)

 
CompInfo_tab()

time.sleep(1)
def HK_Market():
    driver.find_element(By.CSS_SELECTOR, "#app > div.Portalweb-mainNav > div > header > section.global_nav > div > div > ul > li:nth-child(6) > a.close-nav.ng-binding").click()
    time.sleep(3)
    x18={
        "Flagship Indexes": "#portalWrapper > div > div > div > section > div > div > div.colContent.mobilecontent > div > div > div > div > div > div > div > div.pagewrapper.ng-scope > div > div.indexTab.marginT > div.tableoverflow > ul > li.item.menuItem.topItem.ng-scope.active > div",
        "Benchmark Indexes": "#portalWrapper > div > div > div > section > div > div > div.colContent.mobilecontent > div > div > div > div > div > div > div > div.pagewrapper.ng-scope > div > div.indexTab.marginT > div.tableoverflow > ul > li:nth-child(2) > div",
        "Thematic Indexes":"#portalWrapper > div > div > div > section > div > div > div.colContent.mobilecontent > div > div > div > div > div > div > div > div.pagewrapper.ng-scope > div > div.indexTab.marginT > div.tableoverflow > ul > li:nth-child(3) > div",
        "Strategy Indexes": "#portalWrapper > div > div > div > section > div > div > div.colContent.mobilecontent > div > div > div > div > div > div > div > div.pagewrapper.ng-scope > div > div.indexTab.marginT > div.tableoverflow > ul > li:nth-child(4) > div",
        "Cross-Market Indexes": "#portalWrapper > div > div > div > section > div > div > div.colContent.mobilecontent > div > div > div > div > div > div > div > div.pagewrapper.ng-scope > div > div.indexTab.marginT > div.tableoverflow > ul > li:nth-child(5) > div",
    	"HSI": "#portalWrapper > div > div > div > section > div > div > div.colContent.mobilecontent > div > div > div > div > div > div > div > div.pagewrapper.ng-scope > div > div.constituentTab > div.tableoverflow.marginT > ul > li.item.menuItem.bottomItem.ng-scope.subActive > div",
        "HSCCI": "#portalWrapper > div > div > div > section > div > div > div.colContent.mobilecontent > div > div > div > div > div > div > div > div.pagewrapper.ng-scope > div > div.constituentTab > div.tableoverflow.marginT > ul > li:nth-child(2) > div",
        "CEI": "#portalWrapper > div > div > div > section > div > div > div.colContent.mobilecontent > div > div > div > div > div > div > div > div.pagewrapper.ng-scope > div > div.constituentTab > div.tableoverflow.marginT > ul > li:nth-child(3) > div"				
						       
    }

    for key, value in x18.items():
        HM1=driver.find_element(By.CSS_SELECTOR, value)
        extractHM1=HM1.text
        print(extractHM1)
        checkHM1=key
        assert checkHM1==extractHM1, "fail"

    x19={
        "Name": "#flip-scroll > table > thead > tr > th.ng-scope.leftAlign.verticalCenter.companyInfoWidth > span",
        "Index": "#flip-scroll > table > thead > tr > th:nth-child(2) > span",
        "Change": "#flip-scroll > table > thead > tr > th:nth-child(3) > span",
        "Change(%)": "#flip-scroll > table > thead > tr > th:nth-child(4) > span",
        "Day High": "#flip-scroll > table > thead > tr > th:nth-child(5) > span",
        "Day Low": "#flip-scroll > table > thead > tr > th:nth-child(6) > span",
       

    }

    for key,value in x19.items():
        HM2=driver.find_element(By.CSS_SELECTOR, value)
        extractHM2=HM2.text
        print(extractHM2)
        checkHM2=key
        assert checkHM2==extractHM2, "fail"


    mainbody=driver.find_element(By.TAG_NAME, 'body')
    mainbody.send_keys(Keys.PAGE_DOWN)
    time.sleep(3)
    x20={
        "Code": '/html/body/div[1]/div[2]/main/div[2]/div/div/div/section/div/div/div[2]/div/div/div/div/div/div/div/div[1]/div/div[2]/div[5]/div[1]/table/thead/tr/th[1]',
        "Name": '/html/body/div[1]/div[2]/main/div[2]/div/div/div/section/div/div/div[2]/div/div/div/div/div/div/div/div[1]/div/div[2]/div[5]/div[1]/table/thead/tr/th[2]',
        "Last Price": '/html/body/div[1]/div[2]/main/div[2]/div/div/div/section/div/div/div[2]/div/div/div/div/div/div/div/div[1]/div/div[2]/div[5]/div[1]/table/thead/tr/th[3]',
        "Change(%)": '/html/body/div[1]/div[2]/main/div[2]/div/div/div/section/div/div/div[2]/div/div/div/div/div/div/div/div[1]/div/div[2]/div[5]/div[1]/table/thead/tr/th[4]',
        "Previous Close": '/html/body/div[1]/div[2]/main/div[2]/div/div/div/section/div/div/div[2]/div/div/div/div/div/div/div/div[1]/div/div[2]/div[5]/div[1]/table/thead/tr/th[5]',
        

    }

    for key,value in x20.items():
        HM3=driver.find_element(By.XPATH, value)
        extractHM3=HM3.text
        print(extractHM3)
        checkHM3=key
        assert checkHM3==extractHM3, "fail"

    HM4=driver.find_element(By.XPATH, '/html/body/div[1]/div[2]/main/div[2]/div/div/div/section/div/div/div[2]/div/div/div/div/div/div/div/div[1]/div/div[2]/div[5]/div[1]/table/thead/tr/th[6]')
    extractHM4=HM4.text
    print(extractHM4)
    checkHM4="Turnover\n($M)"
    assert checkHM4==extractHM4, "fail"
    
    HM5=driver.find_element(By.XPATH, '/html/body/div[1]/div[2]/main/div[2]/div/div/div/section/div/div/div[2]/div/div/div/div/div/div/div/div[1]/div/div[2]/div[5]/div[1]/table/thead/tr/th[7]')
    extractHM5=HM5.text
    print(extractHM5)
    checkHM5="Day High"
    assert checkHM5==extractHM5, "fail"

    HM6=driver.find_element(By.XPATH, '/html/body/div[1]/div[2]/main/div[2]/div/div/div/section/div/div/div[2]/div/div/div/div/div/div/div/div[1]/div/div[2]/div[5]/div[1]/table/thead/tr/th[8]')
    extractHM6=HM6.text
    print(extractHM6)
    checkHM6="Day Low"
    assert checkHM6==extractHM6, "fail"

    HM7=driver.find_element(By.XPATH, '/html/body/div[1]/div[2]/main/div[2]/div/div/div/section/div/div/div[2]/div/div/div/div/div/div/div/div[1]/div/div[2]/div[5]/div[1]/table/thead/tr/th[9]')
    extractHM7=HM7.text
    print(extractHM7)
    checkHM7="Volume\n(M shares)"
    assert checkHM7==extractHM7, "fail"

    HM8=driver.find_element(By.TAG_NAME, "td")
    extractHM8=HM8.text
    print(extractHM8)
    exlist17=[]
    if extractHM8 !=exlist17:
        print('true')
    else:
        print('false')

    driver.find_element(By.CSS_SELECTOR, "#portalWrapper > div > div > div > section > div > div > div.colContent.mobilecontent > div > div > div > div > div > div > div > div.pagewrapper.ng-scope > div > div.indexTab.marginT > div.tableoverflow > ul > li:nth-child(2) > div").click()  #benchmark indexes
    time.sleep(1)
    HM9=driver.find_element(By.CSS_SELECTOR, "#index-data-container > tr:nth-child(1)").text
    exlist9=[]
    exlist9.append(HM9)
    print(HM9)
    print(exlist9)
    if exlist9 != []:
        print('true')
    else:
        print('false')

    time.sleep(1)
    driver.find_element(By.CSS_SELECTOR, "#portalWrapper > div > div > div > section > div > div > div.colContent.mobilecontent > div > div > div > div > div > div > div > div.pagewrapper.ng-scope > div > div.indexTab.marginT > div.tableoverflow > ul > li:nth-child(3) > div").click()
    time.sleep(1)
    HM10=driver.find_element(By.CSS_SELECTOR, "#index-data-container > tr:nth-child(1)").text
    exlist10=[]
    exlist10.append(HM10)
    print(HM10)
    print(exlist10)
    if exlist10 != []:
        print('true')
    else:
        print('false')

    driver.find_element(By.CSS_SELECTOR, "#portalWrapper > div > div > div > section > div > div > div.colContent.mobilecontent > div > div > div > div > div > div > div > div.pagewrapper.ng-scope > div > div.indexTab.marginT > div.tableoverflow > ul > li:nth-child(4) > div").click() #strategy indexes
    time.sleep(1)
    HM11=driver.find_element(By.CSS_SELECTOR, "#index-data-container > tr:nth-child(1)").text
    exlist11=[]
    exlist11.append(HM11)
    print(HM11)
    print(exlist11)
    if exlist11 != []:
        print('true')
    else:
        print('false')

    driver.find_element(By.CSS_SELECTOR, "#portalWrapper > div > div > div > section > div > div > div.colContent.mobilecontent > div > div > div > div > div > div > div > div.pagewrapper.ng-scope > div > div.indexTab.marginT > div.tableoverflow > ul > li:nth-child(5) > div").click()
    time.sleep(1)
    HM12=driver.find_element(By.CSS_SELECTOR, "#index-data-container > tr:nth-child(1)").text
    exlist12=[]
    exlist12.append(HM12)
    print(HM12)
    print(exlist12)
    if exlist12 != []:
        print('true')
    else:
        print('false')

    mainbody=driver.find_element(By.TAG_NAME, 'body')
    mainbody.send_keys(Keys.PAGE_DOWN)
    time.sleep(1)
    HM13=driver.find_element(By.CSS_SELECTOR, "#constituent-data-container > tr:nth-child(1)").text
    exlist13=[]
    exlist13.append(HM13)
    print(HM13)
    print(exlist13)
    if exlist13 != []:
        print('true')
    else:
        print('false')

    driver.find_element(By.CSS_SELECTOR, "#portalWrapper > div > div > div > section > div > div > div.colContent.mobilecontent > div > div > div > div > div > div > div > div.pagewrapper.ng-scope > div > div.constituentTab > div.tableoverflow.marginT > ul > li:nth-child(2) > div").click()  #HSCCI
    time.sleep(1)
    HM14=driver.find_element(By.CSS_SELECTOR, "#constituent-data-container > tr:nth-child(1)").text
    exlist14=[]
    exlist14.append(HM14)
    print(HM14)
    print(exlist14)
    if exlist14 != []:
        print('true')
    else:
        print('false')

    driver.find_element(By.CSS_SELECTOR, "#portalWrapper > div > div > div > section > div > div > div.colContent.mobilecontent > div > div > div > div > div > div > div > div.pagewrapper.ng-scope > div > div.constituentTab > div.tableoverflow.marginT > ul > li:nth-child(3) > div").click()  #CEI
    time.sleep(1)
    HM15=driver.find_element(By.CSS_SELECTOR, "#constituent-data-container > tr:nth-child(1)").text
    exlist15=[]
    exlist15.append(HM15)
    print(HM15)
    print(exlist15)
    if exlist15 !=[]:
        print('true')
    else:
        print('false')


    for i in range(2,6):
        driver.find_element(By.CSS_SELECTOR, f"#constituent-pagination-container > div > div.paginationjs-pages > ul > li:nth-child({i})").click()

    mainbody=driver.find_element(By.TAG_NAME, 'body')
    mainbody.send_keys(Keys.PAGE_UP)
    time.sleep(1)
    driver.find_element(By.CSS_SELECTOR, "#portalWrapper > div > div > div > section > div > div > div.colNav > ul > li:nth-child(2) > div").click()
    time.sleep(1)
    HM16=driver.find_element(By.CSS_SELECTOR, "#portalWrapper > div > div > div > section > div > div > div.colContent.mobilecontent > div > div > div > div > div > div > div > div.pagewrapper.cbbcanalyzer.ng-scope > div > div.tableoverflow > ul").text
    exlist16=[]
    exlist16.append(HM16)
    print(HM16)
    print(exlist16)
    checkHM8=['Rise\nFall\nTurnover\nVolume'] 
    if checkHM8==exlist16:
        print('true')
    else:
        print('false')

    HM17=driver.find_element(By.CSS_SELECTOR, "#flip-scroll > table > thead > tr").text
    exlist18=[]
    exlist18.append(HM17)
    print(HM17)
    print(exlist18)
    checkHM19=['Code Name Last Price($) Change(%) Turnover ($M) Volume (M)']
    if checkHM19==exlist18:
        print('true')
    else:
        print('false')

    HM18=driver.find_element(By.CSS_SELECTOR, "#flip-scroll > table > tbody > tr:nth-child(1)").text
    exlist19=[]
    exlist19.append(HM18)
    print(HM18)
    print(exlist19)
    if exlist19 != []:
        print('true')
    else:
        print('false')

    driver.find_element(By.CSS_SELECTOR, "#portalWrapper > div > div > div > section > div > div > div.colContent.mobilecontent > div > div > div > div > div > div > div > div.pagewrapper.cbbcanalyzer.ng-scope > div > div.tableoverflow > ul > li:nth-child(2) > div").click()  #Fall tab
    time.sleep(1)
    HM19=driver.find_element(By.CSS_SELECTOR, "#flip-scroll > table > tbody > tr:nth-child(1)").text
    exlist20=[]
    exlist20.append(HM19)
    print(HM19)
    print(exlist20)
    if exlist20 != []:
        print('true')
    else:
        print('false')

    driver.find_element(By.CSS_SELECTOR, "#portalWrapper > div > div > div > section > div > div > div.colContent.mobilecontent > div > div > div > div > div > div > div > div.pagewrapper.cbbcanalyzer.ng-scope > div > div.tableoverflow > ul > li:nth-child(3) > div").click() #Turnover tab
    time.sleep(1)
    HM20=driver.find_element(By.CSS_SELECTOR, "#flip-scroll > table > tbody > tr:nth-child(1)").text
    exlist21=[]
    exlist21.append(HM20)
    print(HM20)
    print(exlist21)
    if exlist21 !=[]:
        print('true')
    else:
        print('false')

    driver.find_element(By.CSS_SELECTOR, "#portalWrapper > div > div > div > section > div > div > div.colContent.mobilecontent > div > div > div > div > div > div > div > div.pagewrapper.cbbcanalyzer.ng-scope > div > div.tableoverflow > ul > li:nth-child(4) > div").click()
    time.sleep(1)
    HM21=driver.find_element(By.CSS_SELECTOR, "#flip-scroll > table > tbody > tr:nth-child(1)").text
    exlist22=[]
    exlist22.append(HM21)
    print(HM21)
    print(exlist22)
    if exlist22 !=[]:
        print('true')
    else:
        print('false')

    driver.find_element(By.CSS_SELECTOR, "#portalWrapper > div > div > div > section > div > div > div.colNav > ul > li:nth-child(3) > div").click() #CBBC Analyzer
    time.sleep(1)
    x21={
        "Most Active CBBC": "#portalWrapper > div > div > div > section > div > div > div.colContent.mobilecontent > div > div > div > div > div > div > div > div.pagewrapper.dataTables_wrapper_portal.cbbcanalyzer.ng-scope > div:nth-child(1)",
        "New Listing CBBC": "#portalWrapper > div > div > div > section > div > div > div.colContent.mobilecontent > div > div > div > div > div > div > div > div.pagewrapper.dataTables_wrapper_portal.cbbcanalyzer.ng-scope > div:nth-child(3)",
        "Near Call CBBC": "#portalWrapper > div > div > div > section > div > div > div.colContent.mobilecontent > div > div > div > div > div > div > div > div.pagewrapper.dataTables_wrapper_portal.cbbcanalyzer.ng-scope > div:nth-child(7)",
        "Recent Called CBBC": "#portalWrapper > div > div > div > section > div > div > div.colContent.mobilecontent > div > div > div > div > div > div > div > div.pagewrapper.dataTables_wrapper_portal.cbbcanalyzer.ng-scope > div:nth-child(11)"
    }

    for key,value in x21.items():
        HM22=driver.find_element(By.CSS_SELECTOR, value)
        extractHM22=HM22.text
        print(extractHM22)
        checkHM20=key
        assert checkHM20==extractHM22, "fail"
        
    HM23=driver.find_element(By.CSS_SELECTOR, "#flip-scroll > table > thead > tr").text  #table header
    exlist23=[]
    exlist23.append(HM23)
    print(HM23)
    print(exlist23)
    if exlist23 ==['Code Issuer Underlying Type Last Price($) Change(%) Turnover ($M) Volume (M)']:
        print('true')
    else:
        print('false')

    HM24=driver.find_element(By.CSS_SELECTOR, "#flip-scroll > table > thead > tr").text  #table header
    for i in HM24:
        x=driver.find_elements(By.CSS_SELECTOR, "#flip-scroll > table > thead > tr")   #table header
        for xx in x:
            print(xx.text)
            exlist24=[]  #new add
            exlist24.append(xx.text)  #new add
            print(exlist24)  #new add
            checkHM25=['Code Issuer Underlying Type Last Price($) Change(%) Turnover ($M) Volume (M)']
            checkHM26=['Code Underlying Type Listing Date Call Level Strike Conv. Ratio Issuer']
            checkHM27=['Code Underlying Type Price($) Change(%) Call Diff. (%)']
            checkHM28=['Code Issuer Underlying Type Call Level Strike Conv. Ratio MCE Date']
            if exlist24== checkHM25:
                print('true')
            else:
                print('false')
            if exlist24== checkHM26:
                print('true')
            else:
                print('false')
            if exlist24== checkHM27:
                print('true')
            else:
                print('false')
            if exlist24== checkHM28:
                print('true')
            else:
                print('false')
            


        break  #new add
        
    time.sleep(1)    
    HM25=driver.find_element(By.CSS_SELECTOR, "#flip-scroll > table > tbody > tr:nth-child(1)").text   #table data  Rise
    for i in HM25:    
        x=driver.find_elements(By.CSS_SELECTOR, "#flip-scroll > table > tbody > tr:nth-child(1)")
        for xx in x:
            print(xx.text)
            exlist25=[]
            if xx.text != exlist25:
                print('true') 
            else:
                print('false')
        break

    for i in range(2,6):
        driver.find_element(By.CSS_SELECTOR, f"#newListing-pagination-container > div > div.paginationjs-pages > ul > li:nth-child({i}) > a").click()  #pagination
                                            
    for i in range(2,6):
        driver.find_element(By.CSS_SELECTOR, f"#nearCall-pagination-container > div > div.paginationjs-pages > ul > li:nth-child({i}) > a").click() 

    for i in range(2,6):
        driver.find_element(By.CSS_SELECTOR, f"#called-pagination-container > div > div.paginationjs-pages > ul > li:nth-child({i}) > a").click()

    print('pass')
    time.sleep(1)
    driver.find_element(By.CSS_SELECTOR, "#portalWrapper > div > div > div > section > div > div > div.colContent.mobilecontent > div > div > div > div > div > div > div > div.pagewrapper.dataTables_wrapper_portal.cbbcanalyzer.ng-scope > div.mostActiveTab.dtable.ui-tabs.ui-corner-all.ui-widget.ui-widget-content > div.tableoverflow.nomargin > ul > li:nth-child(2) > div").click()
    time.sleep(1)
    HM26=driver.find_element(By.CSS_SELECTOR, "#flip-scroll > table > tbody > tr:nth-child(1)").text  #CBBC Analyzer Fall tab table data
    for i in HM26:
        x=driver.find_elements(By.CSS_SELECTOR, "#flip-scroll > table > tbody > tr:nth-child(1)")
        for xx in x:
            print(xx.text)
            exlist26=[]
            if xx.text !=exlist26:
                print('true')
            else:
                print('false')
        break

    print('pass')
    driver.find_element(By.CSS_SELECTOR, "#portalWrapper > div > div > div > section > div > div > div.colContent.mobilecontent > div > div > div > div > div > div > div > div.pagewrapper.dataTables_wrapper_portal.cbbcanalyzer.ng-scope > div.mostActiveTab.dtable.ui-tabs.ui-corner-all.ui-widget.ui-widget-content > div.tableoverflow.nomargin > ul > li:nth-child(3) > div").click()  #CBBC Analyzer Turnover tab table data
    time.sleep(1)
    HM27=driver.find_element(By.CSS_SELECTOR, "#flip-scroll > table > tbody > tr:nth-child(1)").text
    for i in HM27:
        x=driver.find_elements(By.CSS_SELECTOR, "#flip-scroll > table > tbody > tr:nth-child(1)")
        for xx in x:
            print(xx.text)
            exlist27=[]
            if xx.text != exlist27:
                print('true')
            else:
                print('false')
        break

    print('pass')

    driver.find_element(By.CSS_SELECTOR, "#portalWrapper > div > div > div > section > div > div > div.colContent.mobilecontent > div > div > div > div > div > div > div > div.pagewrapper.dataTables_wrapper_portal.cbbcanalyzer.ng-scope > div.mostActiveTab.dtable.ui-tabs.ui-corner-all.ui-widget.ui-widget-content > div.tableoverflow.nomargin > ul > li:nth-child(4) > div").click() #CBBC Analyzer Volume tab table data
    time.sleep(1)
    HM28=driver.find_element(By.CSS_SELECTOR, "#flip-scroll > table > tbody > tr:nth-child(1)").text
    for i in HM28:
        x=driver.find_elements(By.CSS_SELECTOR, "#flip-scroll > table > tbody > tr:nth-child(1)")
        for xx in x:
            print(xx.text)
            exlist28=[]
            if xx.text != exlist28:
                print("true")
            else:
                print('false')
        break

    print('pass')

    driver.find_element(By.CSS_SELECTOR, "#portalWrapper > div > div > div > section > div > div > div.colNav > ul > li:nth-child(4) > div").click() #Warrants Analyzer
    time.sleep(1)
    x22={
        "Most Active Warrant": '/html/body/div[1]/div[2]/main/div[2]/div/div/div/section/div/div/div[2]/div/div/div/div/div/div/div/div[1]/div[1]',
        "New Listing Warrant": '/html/body/div[1]/div[2]/main/div[2]/div/div/div/section/div/div/div[2]/div/div/div/div/div/div/div/div[1]/div[3]'

    }

    for key, value in x22.items():
        HM29=driver.find_element(By.XPATH, value)
        extractHM23=HM29.text
        print(extractHM23)
        checkHM29=key
        if checkHM29==extractHM23:
            print('true')
        else:
            print('false')
    
    time.sleep(1)
    mainbody=driver.find_element(By.TAG_NAME, 'body')
    mainbody.send_keys(Keys.PAGE_DOWN)
    mainbody.send_keys(Keys.PAGE_DOWN)
    time.sleep(1)
    HM30=driver.find_element(By.XPATH, '/html/body/div[1]/div[2]/main/div[2]/div/div/div/section/div/div/div[2]/div/div/div/div/div/div/div/div[1]/div[5]').text
    print(HM30)
    checkHM30="Expiring Warrant"
    if checkHM30==HM30:
        print('true')
    else:
        print('false')

    HM31=driver.find_element(By.CSS_SELECTOR, "#flip-scroll > table > thead > tr").text
    for i in HM31:
        x=driver.find_elements(By.CSS_SELECTOR, "#flip-scroll > table > thead > tr")
        for xx in x:
            print(xx.text)
            exlist29=[]
            exlist29.append(xx.text)
            print(exlist29)
            checkHM31=['Code Issuer Underlying Type Last Price($) Change(%) Turnover ($M) Volume (K)']
            checkHM32=['Code Underlying Type Listing Date Strike Expiry Date Conv. Ratio Issuer']
            checkHM33=['Code Name Type Underlying Last Trade Date Expiry Date']
            if exlist29==checkHM31:
                print('true')
            else:
                print('false')
            if exlist29==checkHM32:
                print('true')
            else:
                print('false')
            if exlist29==checkHM33:
                print('true')
            else:
                print('false')


        break

    
    HM32=driver.find_element(By.CSS_SELECTOR, "#portalWrapper > div > div > div > section > div > div > div.colContent.mobilecontent > div > div > div > div > div > div > div > div.pageWrapper.dataTables_wrapper_portal.cbbcanalyzer.ng-scope > div.mostActiveTab.dtable.ui-tabs.ui-corner-all.ui-widget.ui-widget-content > div.tableoverflow.nomargin > ul").text   #tab button
    print(HM32)
    exlist30=[]
    exlist30.append(HM32)
    print(exlist30)
    checkHM34=['Rise\nFall\nTurnover\nVolume']
    assert exlist30==checkHM34, "fail"

    for i in range(2,6):    #loop the pagination
      driver.find_element(By.CSS_SELECTOR, f"#newListing-pagination-container > div > div.paginationjs-pages > ul > li:nth-child({i})").click()

    for i in range(2,6):
        driver.find_element(By.CSS_SELECTOR, f"#expiring-pagination-container > div > div.paginationjs-pages > ul > li:nth-child({i})").click()

    HM33=driver.find_element(By.CSS_SELECTOR, "#flip-scroll > table > tbody > tr:nth-child(1)").text  #Most Active Warrant Rise tab table data
    for i in HM33:
        x=driver.find_elements(By.CSS_SELECTOR, "#flip-scroll > table > tbody > tr:nth-child(1)")
        for xx in x:
            print(xx.text)
            exlist31=[]
            if xx.text != exlist31:
                print('true')
            else:
                print('false')
    
        break
    
    print('pass')
    driver.find_element(By.CSS_SELECTOR, "#portalWrapper > div > div > div > section > div > div > div.colContent.mobilecontent > div > div > div > div > div > div > div > div.pageWrapper.dataTables_wrapper_portal.cbbcanalyzer.ng-scope > div.mostActiveTab.dtable.ui-tabs.ui-corner-all.ui-widget.ui-widget-content > div.tableoverflow.nomargin > ul > li:nth-child(2) > div").click() #Most Active Warrant Fall tab table data
    time.sleep(1)
    HM34=driver.find_element(By.CSS_SELECTOR, "#flip-scroll > table > tbody > tr:nth-child(1)").text
    for i in HM34:
        x=driver.find_elements(By.CSS_SELECTOR, "#flip-scroll > table > tbody > tr:nth-child(1)")
        for xx in x:
            print(xx.text)
            exlist32=[]
            if xx.text != exlist32:
                print('true')
            else:
                print('false')
        break

    print('pass')    
    driver.find_element(By.CSS_SELECTOR, "#portalWrapper > div > div > div > section > div > div > div.colContent.mobilecontent > div > div > div > div > div > div > div > div.pageWrapper.dataTables_wrapper_portal.cbbcanalyzer.ng-scope > div.mostActiveTab.dtable.ui-tabs.ui-corner-all.ui-widget.ui-widget-content > div.tableoverflow.nomargin > ul > li:nth-child(3) > div").click()
    time.sleep(1)
    HM35=driver.find_element(By.CSS_SELECTOR, "#flip-scroll > table > tbody > tr:nth-child(1)").text
    for i in HM35:
        x=driver.find_elements(By.CSS_SELECTOR, "#flip-scroll > table > tbody > tr:nth-child(1)")
        for xx in x:
            print(xx.text)
            exlist33=[]
            if xx.text != exlist33:
                print('true')
            else:
                print('false')

        break

    print('pass')    
    driver.find_element(By.CSS_SELECTOR, "#portalWrapper > div > div > div > section > div > div > div.colContent.mobilecontent > div > div > div > div > div > div > div > div.pageWrapper.dataTables_wrapper_portal.cbbcanalyzer.ng-scope > div.mostActiveTab.dtable.ui-tabs.ui-corner-all.ui-widget.ui-widget-content > div.tableoverflow.nomargin > ul > li:nth-child(4) > div").click() #Most Active Warrant Volume tab table data
    time.sleep(1)
    HM36=driver.find_element(By.CSS_SELECTOR, "#flip-scroll > table > tbody > tr:nth-child(1)").text
    for i in HM36:
        x=driver.find_elements(By.CSS_SELECTOR, "#flip-scroll > table > tbody > tr:nth-child(1)")
        for xx in x:
            print(xx.text)
            exlist34=[]
            if xx.text != exlist34:
                print('true')
            else:
                print('false')

        break


    driver.find_element(By.CSS_SELECTOR, "#portalWrapper > div > div > div > section > div > div > div.colNav > ul > li:nth-child(5) > div").click() #Financial Calendar
    time.sleep(1)
    HM37=driver.find_element(By.CSS_SELECTOR, "#finCalendar_datepicker > div > div > div > select.ui-datepicker-month").text
    print(HM37)
    exlist35=[]
    exlist35.append(HM37)
    print(exlist35)
    checkHM35=['Jan\nFeb\nMar\nApr\nMay\nJun\nJul\nAug\nSep\nOct\nNov\nDec']
    assert checkHM35==exlist35, "fail"

    HM38=driver.find_element(By.CSS_SELECTOR, "#finCalendar_datepicker > div > table > thead > tr").text
    print(HM38)
    exlist36=[]
    exlist36.append(HM38)
    print(exlist36)
    checkHM36=['Su Mo Tu We Th Fr Sa']
    assert checkHM36==exlist36, "fail"

    HM39=driver.find_element(By.CSS_SELECTOR, "#flip-scroll > table > thead > tr").text  #Financial Calendar (Result Ann up to Delisting tab)
    print(HM39)
    exlist37=[]
    exlist37.append(HM39)
    print(exlist37)
    checkHM37=['Code Name Type']
    if checkHM37==exlist37:
        print('true')
    else:
        print('false')
    
    driver.find_element(By.CSS_SELECTOR, "#portalWrapper > div > div > div > section > div > div > div.colContent.mobilecontent > div > div > div > div > div > div > div > div.pageWrapper.ng-scope > div.tableoverflow > ul > li:nth-child(2) > div").click()
    time.sleep(1)
    HM40=driver.find_element(By.XPATH, '/html/body/div[1]/div[2]/main/div[2]/div/div/div/section/div/div/div[2]/div/div/div/div/div/div/div/div[1]/div[3]/div[2]/table/thead/tr').text
    print(HM40)
    exlist38=[]
    exlist38.append(HM40)
    print(exlist38)
    checkHM38=['Code Name Issue Price Ex. Price']
    if checkHM38==exlist38:
        print('true')
    else:
        print('false')
   
    driver.find_element(By.CSS_SELECTOR, "#portalWrapper > div > div > div > section > div > div > div.colContent.mobilecontent > div > div > div > div > div > div > div > div.pageWrapper.ng-scope > div.tableoverflow > ul > li:nth-child(3) > div").click()
    time.sleep(1)
    HM41=driver.find_element(By.XPATH, '/html/body/div[1]/div[2]/main/div[2]/div/div/div/section/div/div/div[2]/div/div/div/div/div/div/div/div[1]/div[3]/div[3]/table/thead/tr').text
    print(HM41)
    exlist39=[]
    exlist39.append(HM41)
    print(exlist39)
    checkHM39=['Code Name Amount (cent) Type Payable Date']
    if checkHM39==exlist39:
        print('true')
    else:
        print('false')


    driver.find_element(By.CSS_SELECTOR, "#portalWrapper > div > div > div > section > div > div > div.colContent.mobilecontent > div > div > div > div > div > div > div > div.pageWrapper.ng-scope > div.tableoverflow > ul > li:nth-child(4) > div").click()
    time.sleep(1)
    HM42=driver.find_element(By.XPATH, '/html/body/div[1]/div[2]/main/div[2]/div/div/div/section/div/div/div[2]/div/div/div/div/div/div/div/div[1]/div[3]/div[4]/table/thead/tr/th').text   #full xpath
    print(HM42)
    exlist40=[]
    exlist40.append(HM42)
    print(exlist40)
    checkHM40=['Detail']
    if checkHM40==exlist40:
        print('true')
    else:
        print('false')
   
    time.sleep(1) #new add
    driver.find_element(By.CSS_SELECTOR, "#portalWrapper > div > div > div > section > div > div > div.colContent.mobilecontent > div > div > div > div > div > div > div > div.pageWrapper.ng-scope > div.tableoverflow > ul > li:nth-child(5) > div").click()
    time.sleep(1)
    HM43=driver.find_element(By.XPATH, '/html/body/div[1]/div[2]/main/div[2]/div/div/div/section/div/div/div[2]/div/div/div/div/div/div/div/div[1]/div[3]/div[5]/table/thead/tr').text
    print(HM43)
    exlist41=[]
    exlist41.append(HM43)
    print(exlist41)
    checkHM41=['Code Name Type Detail']
    if checkHM41==exlist41:
        print('true')
    else:
        print('false')

    time.sleep(1)  #new add
    driver.find_element(By.CSS_SELECTOR, "#portalWrapper > div > div > div > section > div > div > div.colContent.mobilecontent > div > div > div > div > div > div > div > div.pageWrapper.ng-scope > div.tableoverflow > ul > li:nth-child(6) > div").click()
    time.sleep(1)
    HM44=driver.find_element(By.XPATH, '/html/body/div[1]/div[2]/main/div[2]/div/div/div/section/div/div/div[2]/div/div/div/div/div/div/div/div[1]/div[3]/div[6]/table/thead/tr').text
    print(HM44)
    exlist42=[]
    exlist42.append(HM44)
    print(exlist42)
    checkHM42=['Code Name']
    if checkHM42==exlist42:
        print('true')
    else:
        print('false')

    
HK_Market()

time.sleep(1)
def Global_Market():
    driver.find_element(By.CSS_SELECTOR, "#app > div.Portalweb-mainNav > div > header > section.global_nav > div > div > ul > li:nth-child(7)").click()
    time.sleep(1)
    exlist43=["#portalWrapper > div > div > div > section > div > div > div.colContent.mobilecontent > div > div > div > div > div > div > div > div.pagewrapper.forex.ng-scope > div > div:nth-child(1) > div.tabletitle.ng-binding",  #css selector
              "#portalWrapper > div > div > div > section > div > div > div.colContent.mobilecontent > div > div > div > div > div > div > div > div.pagewrapper.forex.ng-scope > div > div:nth-child(2) > div.tabletitle.ng-binding",
              "#portalWrapper > div > div > div > section > div > div > div.colContent.mobilecontent > div > div > div > div > div > div > div > div.pagewrapper.forex.ng-scope > div > div:nth-child(3) > div.tabletitle.ng-binding",
              "#portalWrapper > div > div > div > section > div > div > div.colContent.mobilecontent > div > div > div > div > div > div > div > div.pagewrapper.forex.ng-scope > div > div:nth-child(4) > div.tabletitle.ng-binding"
              
              ]
    
    for i in exlist43:
        for i in range(0,4):
            x=driver.find_element(By.CSS_SELECTOR, f'{exlist43[i]}')
            print(x.text)
            checkGM1=[]
            checkGM1.append(x.text)
            print(checkGM1)
            checkGM2=['Major']
            checkGM3=['Asia']
            checkGM4=['Europe']
            checkGM5=['America']
            if checkGM2==checkGM1:
                print('true')
            else:
                print('false')
            if checkGM3==checkGM1:
                    print('true')
            else:
                print('false')
            if checkGM4==checkGM1:
                print('true')
            else:
                print('false') 
            if checkGM5==checkGM1:
                print('true')
            else:
                print('false')   

        break

    exlist44=["#portalWrapper > div > div > div > section > div > div > div.colContent.mobilecontent > div > div > div > div > div > div > div > div.pagewrapper.forex.ng-scope > div > div:nth-child(1) > div.tableoverflow > ol > li.title",  #Global Market Forex tab
              "#portalWrapper > div > div > div > section > div > div > div.colContent.mobilecontent > div > div > div > div > div > div > div > div.pagewrapper.forex.ng-scope > div > div:nth-child(2) > div.tableoverflow > ol > li.title",
              "#portalWrapper > div > div > div > section > div > div > div.colContent.mobilecontent > div > div > div > div > div > div > div > div.pagewrapper.forex.ng-scope > div > div:nth-child(3) > div.tableoverflow > ol > li.title",
              "#portalWrapper > div > div > div > section > div > div > div.colContent.mobilecontent > div > div > div > div > div > div > div > div.pagewrapper.forex.ng-scope > div > div:nth-child(4) > div.tableoverflow > ol > li.title"
              
              ]    
    for i in exlist44:
        for i in range(1,4):
            x=driver.find_element(By.CSS_SELECTOR, f'{exlist44[i]}')
            print(x.text)
            checkGM6=[]
            checkGM6.append(x.text)

            
        break

    exlist45=["#portalWrapper > div > div > div > section > div > div > div.colContent.mobilecontent > div > div > div > div > div > div > div > div.pagewrapper.forex.ng-scope > div > div:nth-child(1) > div.tableoverflow > ol",  #Global Market forex tab table data
              "#portalWrapper > div > div > div > section > div > div > div.colContent.mobilecontent > div > div > div > div > div > div > div > div.pagewrapper.forex.ng-scope > div > div:nth-child(2) > div.tableoverflow > ol",
              "#portalWrapper > div > div > div > section > div > div > div.colContent.mobilecontent > div > div > div > div > div > div > div > div.pagewrapper.forex.ng-scope > div > div:nth-child(3) > div.tableoverflow > ol",
              "#portalWrapper > div > div > div > section > div > div > div.colContent.mobilecontent > div > div > div > div > div > div > div > div.pagewrapper.forex.ng-scope > div > div:nth-child(4) > div.tableoverflow > ol"
              
              ]

    for i in exlist45:
        for i in range(0,4):
            x=driver.find_elements(By.CSS_SELECTOR, f'{exlist45[i]}')
            for xx in x:
                print(xx.text)
                checkGM7=[]
                checkGM7.append(xx.text)
                if xx != checkGM7:
                    print('true')
                else:
                    print("false")
        break    

    driver.find_element(By.CSS_SELECTOR, "#portalWrapper > div > div > div > section > div > div > div.colNav > ul > li:nth-child(2) > div").click()
    time.sleep(1)
    GM1=driver.find_element(By.CSS_SELECTOR, "#portalWrapper > div > div > div > section > div > div > div.colContent.mobilecontent > div > div > div > div > div > div > div > div.pagewrapper.ng-scope > div > ol > li.title").text
    print(GM1)
    exlist46=[]
    exlist46.append(GM1)
    print (exlist46)
    checkGM8=['Type\nRate(%)']
    if checkGM8==exlist46:
        print('true')
    else:
        print('false')

    
    for i in range(2,13):
        x=driver.find_element(By.CSS_SELECTOR, f"#portalWrapper > div > div > div > section > div > div > div.colContent.mobilecontent > div > div > div > div > div > div > div > div.pagewrapper.ng-scope > div > ol > li:nth-child({i})") #Global Market US yield tab table data
        print(x.text)
        exlist47=[]
        exlist47.append(x.text)
        print(exlist47)
        if exlist47 != []:
            print('true')
        else:
            print('false')

    driver.find_element(By.CSS_SELECTOR, "#app > div.Portalweb-mainNav > div > header > section.global_nav > div > div > ul > li:nth-child(8) > a.close-nav.ng-binding").click()
    

        #x=driver.find_element(By.CSS_SELECTOR, f'{exlist43[1]}')
        # x=driver.find_elemenet(By.CSS_SELECTOR, f'{exlist43}')
        # print(x.text)
        #print(i)

      
            
Global_Market()

print('pass')
def IPO():
    driver.find_element(By.CSS_SELECTOR, "#app > div.Portalweb-mainNav > div > header > section.global_nav > div > div > ul > li:nth-child(8) > a.close-nav.ng-binding").click()
    time.sleep(1)


x23={"IPO Insight": "#ipoReminder > div:nth-child(1) > div.tabletitle.ng-binding",
    "IPO Performance": "#ipoReminder > div.tabletitle.marginT.ng-binding",
    "IPO Lockup": "#ipoReminder > div:nth-child(5) > div.tabletitle.ng-binding",
    "IPO Reminder": "#ipoReminder > div:nth-child(6) > div.tabletitle.ng-binding"
}

    

for key, value in x23.items():
        I1=driver.find_element(By.CSS_SELECTOR, value)
        extractI1=I1.text
        print(extractI1)
        exlist48=[]
        exlist48.append(I1.text)
        print(exlist48)
        checkH1=['IPO Insight']
        checkH2=['IPO Performance\nIPOs within:\n90 Days\n184 Days\n365 Days']
        checkH3=['IPO Lockup']
        checkH4=['IPO Reminder']
        if checkH1==exlist48:
            print('true')
        else:
            print('false')
        if checkH2==exlist48:
            print('true')
        else:
            print('false')
        if checkH3==exlist48:
            print('true')
        else:
            print('false')
        if checkH4==exlist48:
            print('true')
        else:
            print('false')
                
time.sleep(1)
I2=driver.find_element(By.CSS_SELECTOR, "#insight-data-container")
extractI2=I2.text
print(extractI2)
exlist49=[]
exlist49.append(I2.text)
print(exlist49)
if exlist49 !=[]:
    print('true')
else:
    print('false')

I3=driver.find_element(By.CSS_SELECTOR, "#performance-data-container")
extractI3=I3.text
print(extractI3)
exlist50=[]
exlist50.append(I3.text)
print(exlist50)
if exlist50 !=[]:
    print('true')
else:
    print('false')

I4=driver.find_element(By.CSS_SELECTOR, "#lockup-data-container")
extractI4=I4.text
print(extractI4)
exlist51=[]
exlist51.append(I4.text)
print(exlist51)
if exlist51 !=[]:
    print('true')
else:
    print('false')

I5=driver.find_element(By.CSS_SELECTOR, "#reminder-data-container")  #IPO Reminder
extractI5=I5.text
print(extractI5)
exlist52=[]
exlist52.append(I5.text)
print(exlist52)
if exlist52 != []:
    print('true')
else:
    print('false')

time.sleep(1)
driver.find_element(By.XPATH, '/html/body/div[1]/div[2]/main/div[2]/div/div/div/section/div/div/div[1]/ul/li[2]').click()
time.sleep(5)
I6=driver.find_element(By.XPATH, '/html/body/div[1]/div[2]/main/div[2]/div/div/div/section/div/div/div[2]/div/div/div/div/div/div/div/div[1]/div[1]/div/table/tbody').text  #ipo calendar table data (full xpath)
print(I6)
print('pass')

I7=driver.find_element(By.CSS_SELECTOR, "#ipo_calendar_table > thead > tr:nth-child(1) > td:nth-child(1)").text
print(I7)
checkI1="Code"
assert checkI1==I7, "fail"

I8=driver.find_element(By.CSS_SELECTOR, "#ipo_calendar_table > thead > tr:nth-child(1) > td:nth-child(2)").text
print(I8)
checkI2="Name"
assert checkI2==I8, "fail"


IPO()


def About_Us():
    driver.find_element(By.CSS_SELECTOR, "#app > div.Portalweb-mainNav > div > header > section.global_nav > div > div > ul > li:nth-child(9) > a.close-nav.ng-binding").click()
    time.sleep(1)
    AU1=driver.find_element(By.CSS_SELECTOR, "#portalWrapper > div > div > div > section > div > div > div.colContent.mobilecontent > div > div > div > div > div.staticspage.ng-binding.ng-scope").text
    print(AU1)
    exlist53=[]
    exlist53.append(AU1)
    print(exlist53)
    checkAU1=['Chong Hing Securities Limited\n\n\nChong Hing Securities Limited ("CHS") is a wholly owned subsidiary of Chong Hing Bank Limited. Since 1987, CHS has been offering quick, easy and convenient securities trading services to customers.\n\nTrading orders can be placed by phone or in person at any branches of CHS and will be executed accordingly. Once an order is successfully filled, we will inform the relevant customer promptly. Besides, customers who have adopted the i-Web Services can place trading orders and check their securities transactions via our online services anytime and anywhere.\n\nIn addition to the "Monthly Statement", you will receive a "Combined Statement of Account and Contract Notes" outlining the transaction details, service charges and the latest stock holding of your securities account on the stated trading day.\n\nEnquiry Hotline: (852) 3768 9888 / (852) 3768 9818\n\nDealing Hotline: (852) 3768 9111\n\nFax Number: (852) 37681933\n\nEmail: cs@chsec.com.hk\n\nComplaint Procedures Note']
    assert checkAU1==exlist53, "fail"

    driver.find_element(By.CSS_SELECTOR, "#portalWrapper > div > div > div > section > div > div > div.colNav > ul > li:nth-child(2) > div").click()
    time.sleep(1)
    AU2=driver.find_element(By.CSS_SELECTOR, "#aboutUsContent").text
    print(AU2)
    exlist54=[]
    exlist54.append(AU2)
    print(exlist54)
    checkAU2=['  Securities Centre\n\n  Central\n\n  2/F, Chong Hing Bank Centre, 24 Des Voeux Road Central, Hong Kong\n\n  Tel: 3768 9888 / 3768 9818\n\n  Mongkok\n\n  Unit No. 1B, 11/F., Ginza Square, 567 Nathan Road, Kowloon\n\n  Tel: 3768 9148\n\n  Kwun Tong (How Ming Street)\n\n  Flat B, Upper Ground Floor, Speedy Industrial Building, 114 How Ming Street, Kowloon\n\n  Tel: 3768 9628\n\n  Sheung Shui\n\n  1/F, No. 71 San Fung Avenue, Shek Wu Hui, Sheung Shui, New Territories\n\n  Tel: 3768 0681']
    assert checkAU2==exlist54, "fail"

    driver.find_element(By.CSS_SELECTOR, "#portalWrapper > div > div > div > section > div > div > div.colNav > ul > li:nth-child(3) > div").click()
    time.sleep(1)
    AU3=driver.find_element(By.CSS_SELECTOR, "#portalWrapper > div > div > div > section > div > div > div.colContent.mobilecontent > div > div > div").text
    print(AU3)
    exlist55=[]
    exlist55.append(AU3)
    print(exlist55)
    checkAU3 = ['File Date\nPRIVATE BANKING ACCOUNT TERMS AND CONDITIONS 2024/11/11\n"iWeb" User Manual 2024/11/12\n"iWeb" User Manual 2024/11/07\n"iWeb" User Manual 2017/04/25\nTERMS AND CONDITIONS FOR SECURITIES TRADING 2024/08/29\nImportant Notice for Clients - Securities Account & Other Services 2024/09/04\ntesting for URL 2025/02/24\nChong Hing Securities Limited -- Service Charges 2024/09/04\nChong Hing Securities Limited -- Securities Withdrawal 2024/09/04\nReset Securities Account(Phone Order Hotline)PIN Application Form 2024/09/04\n«\n1\n2\n3\n»\nShowing 30 to 1 of 10']
    assert checkAU3==exlist55, "fail"

    driver.find_element(By.CSS_SELECTOR, "#portalWrapper > div > div > div > section > div > div > div.colNav > ul > li:nth-child(4) > div").click()
    time.sleep(1)
    AU4=driver.find_element(By.CSS_SELECTOR, "#portalWrapper > div > div > div > section > div > div > div.colContent.mobilecontent > div > div > div").text
    print(AU4)
    exlist56=[]
    exlist56.append(AU4)
    print(exlist56)
    checkAU4=['File Date\n1.1 2024/05/09\n"CHS 2FA" application 2023/12/08\n"CHS 2FA" application 2023/12/08\n"CHS 2FA" application 2024/12/13\n«\n1\n»\nShowing 4 to 1 of 4']
    assert checkAU4==exlist56, "fail"

    driver.find_element(By.CSS_SELECTOR, "#portalWrapper > div > div > div > section > div > div > div.colNav > ul > li:nth-child(5) > div").click()
    time.sleep(1)
    AU5=driver.find_element(By.CSS_SELECTOR, "#portalWrapper > div > div > div > section > div > div > div.colContent.mobilecontent > div > div > div > div > div.staticspage.ng-binding.ng-scope").text
    print(AU5)
    exlist57=[]
    exlist57.append(AU5)
    print(exlist57)
    checkAU5=["Frequently Asked Questions\n\n \n \nQ: What are the benefits of downloading and using the CHS APP?\n\nCHS APP is an upgraded version of the mobile securities trading platform, which contains all kinds of real-time financial and stock information. It is safe and convenient to log in to the stock trading platform and perform 2FA dual authentication in the same APP.\n\n \nQ: I have registered for two-factor authentication through the mobile app in the past. Why do I need to register for two-factor authentication again when downloading and using the CHS APP?\n\nThe two-factor authentication function that has been integrated into the CHS APP is a two-factor authentication process designed to allow customers to log in to the CHS APP in one stop. When a customer logs in using the CHS APP for the first time, the system will automatically prompt the user to register for two-factor authentication in the APP.\n\n \nQ: Can the built-in two-factor authentication (2FA) function of CHS APP replace mobile app for two-factor authentication when logging into i-Web (desktop version)?\n\nNo, the CHS APP has built-in integrated two-factor authentication (2FA) function, which is only used for one-stop two-factor authentication when customers log in the CHS APP.\n\n \nQ: After downloading and using the CHS APP, can the mobile app in the existing mobile phone be deleted?\n\nWhen customers use a desktop/laptop computer to log in i-Web, they still need to use the existing mobile app to perform two-factor authentication to log in to their account.\n\n \nQ: Why do you need to use two-factor authentication (2FA)?\n\nIn order to comply with the guidelines of Securities and Futures Commission to strengthen the security of Internet transactions, customers must use two-factor authentication (2FA) to log in to their Internet trading accounts. In addition to using their existing account number and password, Chong Hing Securities customers are also required to use the (CHS 2FA) mobile app for PIN code or biometric authentication (such as fingerprint or facial recognition, etc., depending on whether your mobile phone supports it) to complete the login process.\n\n \nQ: What are the consequences of not performing two-factor authentication (2FA)?\n\nCustomers must complete two-factor authentication (2FA) to log in an account and bind their mobile phone before they can access the company's securities trading platform through a computer.\n\n \nQ: Can I trade securities on Chong Hing Securities if I don’t have a smartphone/tablet?\n\nCustomers can only conduct transactions via traditional telephone hotlines and cannot conduct securities transactions through the Internet.\n\n \nQ: Do customers need two-factor authentication (2FA) when placing orders via the hotline?\n\nWhen placing orders through hotline, two-factor authentication (2FA) is not required.\n\n \nQ: If an account holder owns 2 smartphones, can he/she install (CHS 2FA) mobile app on both phones at the same time?\n\nYes.\n\n \nQ: If a customer has successfully installed (CHS 2FA) mobile app on more than one electronic devices and completed the registration of the same securities account, can any one of them be used for two-factor authentication (2FA)?\n\nYes, any electronic device can be used for two-factor authentication (2FA).\n\n \nQ: If a customer has installed (CHS 2FA) mobile app on his mobile phone and completed account registration, but when the mobile network is not covered, can he use the WI-FI connection at home or work to go online for two-factor authentication (2FA)?\n\nYes, as long as the mobile phone can connect to the Internet, (CHS 2FA) mobile app can be used normally.\n\n \nQ: When customers return to the Mainland, they will change the Mainland SIM card for their mobile phones to access the Internet. Will (CHS 2FA) mobile app still work? Do they need to reinstall (CHS 2FA) mobile app and re-register their accounts?\n\nYes, the (CHS 2FA) mobile app can operate normally as long as cusotmers can connect to the Internet normally. There is no need to reinstall the (CHS 2FA) mobile app or/and register an account.\n\n \nQ: The customer has successfully registered his/her single-name account in (CHS 2FA) mobile app using his mobile phone. What should he/she does if he wants to register his/her joint account (or another single-name account) on the same mobile phone?\n\nAfter the customer has completed the 2FA registration for the single-name account, he can call the company's customer service hotline 37689818 to apply for linking the joint account under the customer's name (or another single-name account of the customer) with his single-name account. Then the customer can perform two-factor authentication (2FA) account login for their joint account (or another single-name account) through the mobile phone bound to their single-name account.\n\n "]
    if checkAU5==exlist57:
        print('true')
    else:
        print('false')  #it expected due to some\n make them diff


    print("pass finish testing check content element")
About_Us()
    #portalWrapper > div > div > div > section > div > div > div.colContent.mobilecontent > div > div > div > div > div > div > div > div.pagewrapper.forex.ng-scope > div > div:nth-child(1) > div.tabletitle.ng-binding
    #portalWrapper > div > div > div > section > div > div > div.colContent.mobilecontent > div > div > div > div > div > div > div > div.pagewrapper.forex.ng-scope > div > div:nth-child(2) > div.tabletitle.ng-binding
    #portalWrapper > div > div > div > section > div > div > div.colContent.mobilecontent > div > div > div > div > div > div > div > div.pagewrapper.forex.ng-scope > div > div:nth-child(3) > div.tabletitle.ng-binding
    #portalWrapper > div > div > div > section > div > div > div.colContent.mobilecontent > div > div > div > div > div > div > div > div.pagewrapper.forex.ng-scope > div > div:nth-child(4) > div.tabletitle.ng-binding

# def fullul():
#     getdata=driver.find_elements(By.CSS_SELECTOR, 'li>li')
#     # getdata2=driver.find_elements(By.CLASS_NAME, 'has_sub')
#     for i in getdata:
#         # xx=driver.find_elements(By.CSS_SELECTOR, 'ul> li')
#         print(i.text)

# fullul()


'''
Ref 
#copy
    #  for i in range(1,42):
        # perfield=driver.find_element(By.CSS_SELECTOR, f"#sectorComp > table > tbody > tr > td:nth-child(1) > div > select > option:nth-child({i})")
        # CI30=driver.find_element(By.CSS_SELECTOR, "#sectorComp > table > tbody > tr > td:nth-child(2) > div > select")
        # extractCI30=CI30.text
        # print(extractCI30)
        # perfield.click()    
    #sectorComp > table > tbody > tr > td:nth-child(1) > div > select > option:nth-child(1)
    #sectorComp > table > tbody > tr > td:nth-child(1) > div > select > option:nth-child(41)
    #ref

    # checkCI27="Date of Report"
    # assert checkCI27==extractCI27, "fail"
    # time.sleep(1)
    # CI28=driver.find_element(By.XPATH, '/html/body/div/div[1]')   ##infoportal > div > div.pagewrapper
    # extractCI28=CI28.text
    # exlist7=[]
    # exlist7.append(extractCI28)
    # print(extractCI28)
    # print(exlist7)
    # checklist7=[]
    # CI27=driver.find_element(By.CSS_SELECTOR, "#infoportal > div > div.pagewrapper > div > div > div > table")
    # extractCI27=CI27.text
    # print(extractCI27)
   
    # x=print(extractCI6)           
    # exlist=[]
    # saveexlist=exlist.append(extractCI6)
    # print(saveexlist)
        # time.sleep(1)
        # addexlist=driver.find_element(By.CSS_SELECTOR, key)
        # flist=addexlist.text
        # print(list(flist))


    # }

    # for key,value in x13.items():
    #     CI1=driver.find_element(By.CSS_SELECTOR, value)
    #     extractCI1=CI1.text
    #     print(extractCI1)
    #     checkCI1=key
    #     assert checkCI1==extractCI1, "fail"

    # x14={
    #     "Li Tzar Kuoi, Victor": "#containerCompanyProfile > ol > li:nth-child(1) > div.ng-binding",
    #     "Li Tzar Kuoi, Victor (Chairman and Executive Director)": "#containerCompanyProfile > ol > li:nth-child(2) > div:nth-child(2) > span:nth-child(1)",
    #     "Fok Kin Ning, Canning (Deputy Chairman and Executive Director)":"#containerCompanyProfile > ol > li:nth-child(2) > div:nth-child(2) > span:nth-child(2)"
    # }

    # for key, value in x14.items():
    #     CI2=driver.find_element(By.CSS_SELECTOR, value)
    #     extractCI2=CI2.text
    #     print(extractCI2)
    #     checkCI2=key
    #     assert checkCI2==extractCI2, "fail"


   #f4=driv
# expectedvalue1= "Viewing Note"
# assert extractvalue1 == expectedvalue1, "Viewing Note"

  # hp3=driver.find_element(By.CLASS_NAME, x.get("PICS System Login"))
    # extracthp3=hp3.text
    # checkhp3="PICS System Login "
    # assert checkhp3==extracthp3,"fail"

 # "Code": "#flip-scroll > table > thead > tr > th.ng-scope.leftAlign.verticalCenter.cbbcAnalyzerWidth > span",
        # "Name": "#flip-scroll > table > thead > tr > th.ng-scope.leftAlign.verticalCenter.WidthFor20Pec > span",
        # "Last Price": "#flip-scroll > table > thead > tr > th:nth-child(3) > span",
        # "Change(%)": "#flip-scroll > table > thead > tr > th:nth-child(4) > span",
        # "Previous Close": "#flip-scroll > table > thead > tr > th:nth-child(5) > span"
        #"Turnover":"#flip-scroll > table > thead > tr > th:nth-child(6) > span"

'''
