from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.proxy import Proxy,ProxyType
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import csv
import pyautogui

proxy_ip_port = '38.153.152.244'

proxy = proxy_type = ProxyType.MANUAL
proxy.http_proxy = proxy_ip_port
proxy.ssl_proxy = proxy_ip_port
capabilites = webdriver.DesiredCapabilities.CHROME
proxy.add_to_capabilites(capabilites)
# Initialize WebDriver
driver = webdriver.Chrome('/tmp/chromedriver',desired_capabilites=capabilites)
driver.maximize_window()

# Open Daraz
url = "https://www.daraz.pk/"
driver.get(url)
time.sleep(4)

# Click Login Button
login_button = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.XPATH, '//*[@id="anonLogin"]/a'))
)
login_button.click()

print(pyautogui.click(x=939, y=393))
pyautogui.press("tab")
pyautogui.write("afafzainab0@gmail.com",interval=0.1)
time.sleep(1)
pyautogui.press("tab")
print(pyautogui.click(x=825, y=509))
pyautogui.write("fatuu1122",interval=0.1)
time.sleep(1)
# Wait for the search box
search_box = WebDriverWait(driver, 10).until(
    EC.presence_of_element_located((By.NAME, "q"))
)
search_box.send_keys("iPhone")
search_box.send_keys(Keys.RETURN)
time.sleep(2)

# Apply Apple Brand Filter
apple_filter = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.XPATH, '//*[@id="root"]/div/div[2]/div[1]/div/div[2]/div/div[2]/div[2]/div/div[1]/a[2]/label/span[2]'))
)
apple_filter.click()
time.sleep(2)

# Function to Extract Data from Current Page
# Function to Extract Data from Current Page
def extract_data():
    data = []
    products = driver.find_elements(By.CLASS_NAME, "Bm3ON")
    print(f"Total products found on this page: {len(products)}")  # Debugging

    for product in products:
        try:
            title = product.find_element(By.CLASS_NAME, "RfADt").text.strip()
        except:
            title = "N/A"

        try:
            price = product.find_element(By.CLASS_NAME, "ooOxS").text.strip()
        except:
            price = "N/A"

        try:
            sold = product.find_element(By.CLASS_NAME, "_1cEkb").text.strip()
        except:
            sold = "N/A"

        try:
            location = product.find_element(By.CLASS_NAME, "oa6ri").text.strip()
        except:
            location = "N/A"

        # Append extracted data to list
        data.append([title, price, sold, location])

    return data

# **Step 1: Extract Data from Page 1**
all_data = extract_data()

# **Step 2: Click on Next Page & Extract Data**
try:
    next_page_button = driver.find_element(By.XPATH, '//*[@id="root"]/div/div[2]/div[1]/div/div[1]/div[4]/div/ul/li[3]/a[1]')
    next_page_button.click()
    print("✅ Successfully clicked on the 2nd page!")
    time.sleep(5)  # Wait for next page to load

    # Extract data from 2nd page
    all_data.extend(extract_data())

except:
    print("⚠️ Next page button not found!")

# ✅ **Save All Data to CSV**
csv_filename = "daraz_products.csv"
with open(csv_filename, "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["Title", "Price", "Sold", "Location"])  # Write headers
    writer.writerows(all_data)  # Write all product data

print(f"\n✅ Data from both pages saved in {csv_filename}")

# Close the WebDriver
driver.quit()