from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
import time

# ------------------------------
# Setup ChromeDriver with exact .exe path
# ------------------------------
service = Service("C:/Users/basne/Downloads/chromedriver-win64/chromedriver-win64/chromedriver.exe")
driver = webdriver.Chrome(service=service)

# Open your mini-ecommerce frontend
driver.get("file:///C:/Users/basne/Documents/mini-ecommerce/index.html")

print("\n===== MINI E-COMMERCE SELENIUM TESTING =====\n")

# ------------------------------
# Test Case 1: Check homepage title
# ------------------------------
expected_title = "Mini E-commerce"
actual_title = driver.title

if expected_title == actual_title:
    print("✅ [TC01] Homepage Title Test Passed")
else:
    print(f"❌ [TC01] Homepage Title Test Failed | Expected: {expected_title}, Got: {actual_title}")

# ------------------------------
# Test Case 2: Verify header exists
# ------------------------------
try:
    header = driver.find_element(By.TAG_NAME, "h1")
    print(f"✅ [TC02] Header Found: {header.text}")
except:
    print("❌ [TC02] Header Missing")

# ------------------------------
# Test Case 3: Verify search input exists
# ------------------------------
try:
    search_input = driver.find_element(By.ID, "search-input")
    print("✅ [TC03] Search Input Found")
except:
    print("❌ [TC03] Search Input Missing")

# ------------------------------
# Test Case 4: Verify at least one product is loaded
# ------------------------------
time.sleep(2)  # wait for JS to load products
try:
    product = driver.find_element(By.CLASS_NAME, "product-card")
    print(f"✅ [TC04] Product Found: {product.text}")
except:
    print("❌ [TC04] No Products Displayed")

# ------------------------------
# Test Case 5: Navigate to Cart page
# ------------------------------
try:
    cart_link = driver.find_element(By.LINK_TEXT, "🛒 Cart")
    cart_link.click()
    time.sleep(2)

    if driver.title == "Shopping Cart":
        print("✅ [TC05] Navigated to Cart Page Successfully")
    else:
        print(f"❌ [TC05] Cart Page Title Incorrect | Got: {driver.title}")
except:
    print("❌ [TC05] Cart Link Missing or Navigation Failed")

# ------------------------------
# End Testing
# ------------------------------
time.sleep(2)
driver.quit()
print("\n===== TESTING COMPLETED =====\n")
