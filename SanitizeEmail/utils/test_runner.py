from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options

def create_driver():
    """Create and return a Chrome WebDriver instance"""
    chrome_options = Options()
    chrome_options.add_argument("--start-maximized")
    
    # Update this path to your actual chromedriver location
    service = Service("/Users/sumana/Downloads/chromedriver-mac-arm64 2/chromedriver")
    
    driver = webdriver.Chrome(service=service, options=chrome_options)
    return driver