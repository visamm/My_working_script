from selenium import webdriver
#import pyautogui
import time
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

PATH =(r'C:\Users\samuel.lee\Desktop\chromedriver.exe')
driver = webdriver.Chrome(PATH)

driver.get('XXXXXXXXXXXXXXXX')
driver.maximize_window()

time.sleep(2)

#company info
#driver.find_element_by_xpath('//*[@id="app"]/div[1]/div/header/section[3]/div/div/ul/li[4]/a[1]').click()
#time.sleep(1)
# driver.find_element_by_xpath('//*[@id="portalWrapper"]/div/div/div/section/div/div/div[1]/ul/li[2]').click()
# driver.find_element_by_xpath('//*[@id="portalWrapper"]/div/div/div/section/div/div/div[1]/ul/li[3]/div').click()
# driver.find_element_by_xpath('//*[@id="portalWrapper"]/div/div/div/section/div/div/div[1]/ul/li[4]/div').click()

# i=2
# for i in range(3,4):
#     driver.find_element_by_xpath('//*[@id="portalWrapper"]/div/div/div/section/div/div/div[1]/ul/li["i"]/div').click()


#Stock quote
def stock_quote(driver):
    driver.find_element_by_xpath('//*[@id="app"]/div[1]/div/header/section[3]/div/div/ul/li[3]/a[1]').click()
    driver.find_element_by_xpath('//*[@id="portalWrapper"]/div/div/div/section/div/div/div[1]/ul/li[2]').click()
stock_quote(driver)
#driver.implicitly_wait(2)  #avoid 卡 must del this row, will 卡死, 卡要clear browser cache


#company info
def company_info():
    driver.find_element_by_xpath('//*[@id="app"]/div[1]/div/header/section[3]/div/div/ul/li[4]/a[1]').click()
    driver.implicitly_wait(2)
    i=2
    while  i <5:
            driver.implicitly_wait(2)
            driver.find_element_by_xpath(f'//*[@id="portalWrapper"]/div/div/div/section/div/div/div[1]/ul/li[{i}]/div').click()
            driver.implicitly_wait(2)
            i=i+1

#HK Market
def HK_Market():
    driver.find_element_by_xpath('//*[@id="app"]/div[1]/div/header/section[3]/div/div/ul/li[5]/a[1]').click()
    time.sleep(2)
    for i in range(2,7):
        driver.find_element_by_xpath(f'//*[@id="portalWrapper"]/div/div/div/section/div/div/div[1]/ul/li[{i}]').click()

time.sleep(1)
def Global_market():
#Global Market
    driver.find_element_by_xpath('//*[@id="app"]/div[1]/div/header/section[3]/div/div/ul/li[6]/a[1]').click()
    time.sleep(2)
    for i in range(2,5):
        driver.find_element_by_xpath(f'//*[@id="portalWrapper"]/div/div/div/section/div/div/div[1]/ul/li[{i}]').click()
    
#IPO
def IPO():
     driver.find_element_by_xpath('//*[@id="app"]/div[1]/div/header/section[3]/div/div/ul/li[7]/a[1]').click()
     driver.find_element_by_xpath('//*[@id="portalWrapper"]/div/div/div/section/div/div/div[1]/ul/li[2]').click()
#driver.find_element_by_xpath('//*[@id="app"]/div[1]/div/header/section[3]/div/div/ul/li[7]/a[1]').click()
#driver.find_element_by_xpath('//*[@id="app"]/div[1]/div/header/section[3]/div/div/ul/li[7]/a[2]').click()

#river.execute_script('window.scrollBy(0,100)').click()


#call()
company_info()
Global_market()
IPO()

time.sleep(2) #ensure can load the page
driver.execute_script("window.scrollTo(0, 500)")  #use javascript
