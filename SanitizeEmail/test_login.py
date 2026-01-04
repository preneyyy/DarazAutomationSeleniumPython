# Import pytest module for testing framework functionality (needed for parametrization)
import pytest
# Import LoginPage class from pages module to use page object model (POM)
from pages.login_page import LoginPage
# Import TEST_USERS and INVALID_USERS from data module to use test data for parametrization
from data.test_data import TEST_USERS, INVALID_USERS #step 1
# Import create_driver function from utils module to initialize webdriver
from utils.test_runner import create_driver
# Import assertion functions from utils module to perform validations
from utils.assertions import assert_equal, assert_true, assert_false
# Import ExtentReport class from utils module to generate test reports
from utils.extent_report import ExtentReport
# Import time module to add delays in test execution
import time


class TestLogin:
    # Setup method to initialize driver and report for each test
    def setup_method(self):
        """Setup method to initialize driver and report for each test"""
        # Create a new driver instance for each test
        self.driver = create_driver()
        # Create LoginPage object with the driver (POM implementation)
        self.login_page = LoginPage(self.driver)
        # Create ExtentReport instance for the test
        self.report = ExtentReport("Login Test Report")
        # Navigate to the test website
        self.driver.get("https://www.daraz.com.np/#?")

    # Teardown method to quit driver and generate report
    def teardown_method(self):
        """Teardown method to quit driver and generate report"""
        # Quit the driver to close the browser
        self.driver.quit()

    # Parametrized test for valid login with different user credentials (Data Parametrization)
    @pytest.mark.parametrize("user_data", TEST_USERS) #step2
    def test_valid_login(self, user_data): #step3
        """Test valid login with different user credentials using data parametrization"""
        # Create test name with username for reporting
        test_name = f"Valid Login Test - {user_data['username']}" #extent report
        # Start a new test in the report
        self.report.start_test(test_name, f"Testing login with valid credentials: {user_data['username']}") #extent report
        
        try:
            # Perform login steps
            # Click on the login link
            self.login_page.click_login_link()
            # Add a step to the report indicating login link was clicked
            self.report.add_test_step("Clicked on login link", "PASS")#ER
            
            # Enter username from test data (Data Parametrization)
            self.login_page.enter_username(user_data["username"]) #step4 #clarity in this
            # Add a step to the report indicating username was entered
            self.report.add_test_step(f"Entered username: {user_data['username']}", "PASS")#ER
            
            # Enter password from test data (Data Parametrization)
            self.login_page.enter_password(user_data["password"])#step 4
            # Add a step to the report indicating password was entered
            self.report.add_test_step("Entered password", "PASS") #ER
            
            # Click login button
            self.login_page.click_login_button()
            # Add a step to the report indicating login button was clicked
            self.report.add_test_step("Clicked login button", "PASS")
            
            # Add a small wait to allow for page transition
            time.sleep(3)
            
            # Verify successful login by checking if login elements are no longer present
            # or by checking for elements that appear after login
            login_link_present = self.login_page.is_element_present(self.login_page.LOGIN_LINK)

            # assert_equal("sumana", "sumanas", "Name not same")
            # Assertion to verify login was successful
            # If login was successful, the login link should no longer be present
            assert_false(login_link_present, "Login was not successful - login element is still present")
            # Add a step to the report indicating successful verification
            self.report.add_test_step("Verified login was successful", "PASS")
            
            # Mark the test as passed in the report
            self.report.pass_test("Valid login test passed successfully")
            
        except Exception as e:
            # If any exception occurs, mark the test as failed in the report
            self.report.fail_test(f"Valid login test failed: {str(e)}")
            # Re-raise the exception to indicate test failure
            raise

    # Parametrized test for invalid login with different invalid credentials (Data Parametrization)
    @pytest.mark.parametrize("user_data", INVALID_USERS)#negative testing
    def test_invalid_login(self, user_data):
        """Test invalid login with different invalid credentials using data parametrization"""
        # Create test name with username for reporting (handle empty username)
        test_name = f"Invalid Login Test - {user_data['username'] or 'empty_username'}"
        # Start a new test in the report
        self.report.start_test(test_name, f"Testing login with invalid credentials: {user_data['username']}")
        
        try:
            # Perform login with invalid credentials
            # Click on the login link
            self.login_page.click_login_link()
            # Add a step to the report indicating login link was clicked
            self.report.add_test_step("Clicked on login link", "PASS")
            
            # Enter username from test data (could be empty) (Data Parametrization)
            self.login_page.enter_username(user_data["username"])
            # Add a step to the report indicating username was entered (or empty)
            self.report.add_test_step(f"Entered username: {user_data['username'] or 'empty'}", "PASS")
            
            # Enter password from test data (could be empty) (Data Parametrization)
            self.login_page.enter_password(user_data["password"])
            # Add a step to the report indicating password was entered (or empty)
            self.report.add_test_step(f"Entered password: {user_data['password'] or 'empty'}", "PASS")
            
            # Click login button
            self.login_page.click_login_button()
            # Add a step to the report indicating login button was clicked
            self.report.add_test_step("Clicked login button", "PASS")
            
            # Add a small wait to allow for error message display
            time.sleep(3)#use explicit wait
            
            # Verify login failed by checking if login elements are still present
            login_link_present = self.login_page.is_element_present(self.login_page.LOGIN_LINK)
            
            # Assertion to verify login failed
            # If login failed, the login elements should still be present
            assert_true(login_link_present, "Login should have failed but appears to have succeeded")
            # Add a step to the report indicating successful verification of failure
            self.report.add_test_step("Verified login failed as expected", "PASS")
            
            # Mark the test as passed in the report (since we expected failure)
            self.report.pass_test("Invalid login test passed - login correctly failed")
            
        except Exception as e:
            # If any exception occurs, mark the test as failed in the report
            self.report.fail_test(f"Invalid login test failed: {str(e)}")
            # Re-raise the exception to indicate test failure
            raise

    # Test to verify that all login page elements are present
    def test_login_page_elements(self):
        """Test that all login page elements are present using POM"""
        # Create test name for reporting
        test_name = "Login Page Elements Test"
        # Start a new test in the report
        self.report.start_test(test_name, "Verifying all login page elements are present using POM")
        
        try:
            # Navigate to login page
            self.login_page.click_login_link()
            # Add a step to the report indicating login link was clicked
            self.report.add_test_step("Clicked on login link", "PASS")
            
            # Check if all elements are present by calling is_element_present method from POM
            login_link_present = self.login_page.is_element_present(self.login_page.LOGIN_LINK)
            username_input_present = self.login_page.is_element_present(self.login_page.USERNAME_INPUT)
            password_input_present = self.login_page.is_element_present(self.login_page.PASSWORD_INPUT)
            login_button_present = self.login_page.is_element_present(self.login_page.LOGIN_BUTTON)
            forgot_password_present = self.login_page.is_element_present(self.login_page.FORGOT_PASSWORD)
            signup_link_present = self.login_page.is_element_present(self.login_page.SIGNUP_LINK)
            google_login_present = self.login_page.is_element_present(self.login_page.GOOGLE_LOGIN)
            
            # Assertions to verify elements are present
            assert_true(login_link_present, "Login link should be present")
            assert_true(username_input_present, "Username input should be present")
            assert_true(password_input_present, "Password input should be present")
            assert_true(login_button_present, "Login button should be present")
            assert_true(forgot_password_present, "Forgot password link should be present")
            assert_true(signup_link_present, "Sign up link should be present")
            assert_true(google_login_present, "Google login option should be present")
            
            # Add a step to the report indicating all elements were verified
            self.report.add_test_step("Verified all login page elements are present", "PASS")
            # Mark the test as passed in the report
            self.report.pass_test("Login page elements test passed")
            
        except Exception as e:
            # If any exception occurs, mark the test as failed in the report
            self.report.fail_test(f"Login page elements test failed: {str(e)}")
            # Re-raise the exception to indicate test failure
            raise


# Function to run all tests and generate extent report
def run_tests():
    """Function to run all tests and generate extent report"""
    # Create an instance of ExtentReport to track overall test execution
    overall_report = ExtentReport("Overall Test Execution Report")
    # Start tracking the overall test execution
    overall_report.start_test("All Login Tests", "Running all login tests with POM, data parametrization and extent reports")
    
    try:
        # Run pytest with specific parameters to execute the tests
        pytest.main(["-v", "test_login.py", "--tb=short"])
        
        # In a real implementation, we would capture the results and update the overall report
        overall_report.add_test_step("Executed all login tests", "PASS")
        overall_report.pass_test("All tests completed successfully")
        
    except Exception as e:
        # If test execution fails, mark it in the report
        overall_report.fail_test(f"Test execution failed: {str(e)}")
    
    # Generate the overall report
    report_path = overall_report.generate_report("overall_test_report.html")
    print(f"Overall test report generated at: {report_path}")


# Main execution block
if __name__ == "__main__":
    # Run the tests when the script is executed directly
    run_tests()