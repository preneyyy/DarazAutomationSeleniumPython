# Import necessary modules for web automation
from selenium import webdriver
from selenium.webdriver.common.by import By
import time
# Import WebDriverWait for explicit waits
from selenium.webdriver.support.ui import WebDriverWait
# Import expected_conditions for explicit waits
from selenium.webdriver.support import expected_conditions as EC

# Import page object model for login page (POM - Page Object Model)
from pages.login_page import LoginPage
# Import assertion functions to verify test results
from utils.assertions import assert_false
# Import ExtentReport class for generating detailed test reports
from utils.extent_report import ExtentReport
# Import test runner to create webdriver instance
from utils.test_runner import create_driver


def test_login():
    """
    Test function to perform login on Daraz website
    Demonstrates Page Object Model (POM), Extent Reports, and Assertions
    """
    # Create report instance to track test execution and generate reports
    report = ExtentReport("Login Test Report")
    # Start a new test case in the report with name and description
    report.start_test("Login Test", "Testing login functionality with POM and extent report")
    
    try:
        # Initialize driver using the test runner utility
        driver = create_driver()
        # Create LoginPage object with the driver to access page elements and methods (POM)
        login_page = LoginPage(driver)
        
        # Navigate to the Daraz website
        driver.get("https://www.daraz.com.np/#?")
        # Add a step to the report indicating navigation was successful
        report.add_test_step("Navigated to Daraz website", "PASS")
        
        # Perform login using POM by calling the click_login_link method
        login_page.click_login_link()
        # Add a step to the report indicating login link was clicked
        report.add_test_step("Clicked on login link", "PASS")
        
        # Enter username using POM method
        login_page.enter_username("abc.com")
        # Add a step to the report indicating username was entered
        report.add_test_step("Entered username: abc.com", "PASS")
        
        # Enter password using POM method
        login_page.enter_password("abcd*88")
        # Add a step to the report indicating password was entered
        report.add_test_step("Entered password: abcd*88", "PASS")
        
        # Click login button using POM method
        login_page.click_login_button()
        # Add a step to the report indicating login button was clicked
        report.add_test_step("Clicked login button", "PASS")
        
        # Add a small wait to allow for page transition and elements to load
        time.sleep(3)
        
        # Assertion to verify login was successful by checking if login elements are still present
        # If login was successful, login elements should no longer be present on the page
        login_link_present = login_page.is_element_present(login_page.LOGIN_LINK)
        # Use custom assertion to verify that login link is not present (meaning login was successful)
        assert_false(login_link_present, "Login was not successful - login elements still present")
        # Add a step to the report indicating successful verification
        report.add_test_step("Verified login was successful using assertion", "PASS")
        
        # Close the browser using driver.quit() method
        driver.quit()
        # Add a step to the report indicating browser was closed
        report.add_test_step("Closed the browser", "PASS")
        
        # Mark the test as passed in the report
        report.pass_test("Login test passed successfully")
        
    except Exception as e:
        # If any exception occurs, mark the test as failed in the report
        report.fail_test(f"Login test failed: {str(e)}")
        # Check if driver exists and quit it to prevent hanging processes
        if 'driver' in locals():
            driver.quit()
        # Re-raise the exception to indicate test failure
        raise


if __name__ == "__main__":
    # Run the test function when the script is executed directly
    test_login()
    
    # Print a message to indicate that test execution is completed
    print("Test execution completed with extent reporting.")

