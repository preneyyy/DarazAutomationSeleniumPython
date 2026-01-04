# Import datetime module to get current date and time for timestamps
from datetime import datetime
# Import os module to handle file system operations like creating directories
import os


class ExtentReport:
    # Constructor method to initialize the ExtentReport with a title
    def __init__(self, report_title="Test Report"):
        # Store the report title as an instance variable
        self.report_title = report_title
        # Initialize an empty list to store test results
        self.test_results = []
        # Initialize current_test to None (will store the currently executing test)
        self.current_test = None

    # Method to start a new test case in the report
    def start_test(self, test_name, description=""):
        """Start a new test case"""
        # Create a dictionary to store current test information
        self.current_test = {
            # Set the test name
            "name": test_name,
            # Set the test description
            "description": description,
            # Record the start time of the test
            "start_time": datetime.now(),
            # Set initial status as RUNNING
            "status": "RUNNING",
            # Initialize an empty list to store test steps
            "steps": [],
            # Initialize failure message as None (will be set if test fails)
            "failure_message": None
        }

    # Method to add a step to the current test
    def add_test_step(self, step_name, status="PASS", details=""):
        """Add a step to the current test"""
        # Check if there is a current test running
        if self.current_test:
            # Append a new step to the steps list of the current test
            self.current_test["steps"].append({
                # Name of the test step
                "step": step_name,
                # Status of the step (PASS, FAIL, etc.)
                "status": status,
                # Additional details about the step
                "details": details,
                # Timestamp when the step was added
                "timestamp": datetime.now().strftime("%H:%M:%S")
            })

    # Method to mark current test as passed
    def pass_test(self, message="Test passed"):
        """Mark current test as passed"""
        # Check if there is a current test
        if self.current_test:
            # Set the test status to PASS
            self.current_test["status"] = "PASS"
            # Record the end time of the test
            self.current_test["end_time"] = datetime.now()
            # Add the current test to the test results list
            self.test_results.append(self.current_test)
            # Print a success message to console
            print(f"✓ {self.current_test['name']}: {message}")

    # Method to mark current test as failed
    def fail_test(self, message="Test failed"):
        """Mark current test as failed"""
        # Check if there is a current test
        if self.current_test:
            # Set the test status to FAIL
            self.current_test["status"] = "FAIL"
            # Store the failure message
            self.current_test["failure_message"] = message
            # Record the end time of the test
            self.current_test["end_time"] = datetime.now()
            # Add the current test to the test results list
            self.test_results.append(self.current_test)
            # Print a failure message to console
            print(f"✗ {self.current_test['name']}: {message}")

    # Method to mark current test as skipped
    def skip_test(self, message="Test skipped"):
        """Mark current test as skipped"""
        # Check if there is a current test
        if self.current_test:
            # Set the test status to SKIP
            self.current_test["status"] = "SKIP"
            # Record the end time of the test
            self.current_test["end_time"] = datetime.now()
            # Add the current test to the test results list
            self.test_results.append(self.current_test)
            # Print a skip message to console
            print(f"→ {self.current_test['name']}: {message}")

    # Method to generate HTML report
    def generate_report(self, output_file="test_report.html"):
        """Generate HTML report"""
        # Generate HTML content by calling the private method
        html_content = self._generate_html_report()
        
        # Create reports directory if it doesn't exist
        os.makedirs("reports", exist_ok=True)
        # Create the full path for the report file
        report_path = os.path.join("reports", output_file)
        
        # Write the HTML content to the report file
        with open(report_path, "w", encoding="utf-8") as f:
            f.write(html_content)
        
        # Print a message indicating where the report was generated
        print(f"Extent report generated: {report_path}")
        # Return the path to the generated report
        return report_path

    # Private method to generate HTML content for the report
    def _generate_html_report(self):
        """Generate HTML content for the report"""
        # Calculate summary statistics for the report
        # Total number of tests executed
        total_tests = len(self.test_results)
        # Number of passed tests
        passed_tests = len([t for t in self.test_results if t["status"] == "PASS"])
        # Number of failed tests
        failed_tests = len([t for t in self.test_results if t["status"] == "FAIL"])
        # Number of skipped tests
        skipped_tests = len([t for t in self.test_results if t["status"] == "SKIP"])

        # Start building HTML with document type declaration
        html = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <title>{self.report_title}</title>
            <style>
                /* CSS styles for the report */
                body {{ font-family: Arial, sans-serif; margin: 20px; }}
                .header {{ background-color: #f2f2; padding: 20px; border-radius: 5px; }}
                .summary {{ display: flex; justify-content: space-around; margin: 20px 0; }}
                .summary-box {{ padding: 10px; border-radius: 5px; text-align: center; }}
                .passed {{ background-color: #d4edda; color: #15724; }}
                .failed {{ background-color: #f8d7da; color: #721c24; }}
                .skipped {{ background-color: #fff3cd; color: #856404; }}
                .test-result {{ margin: 10px 0; padding: 10px; border: 1px solid #ddd; border-radius: 5px; }}
                .test-name {{ font-weight: bold; font-size: 1.1em; }}
                .test-passed {{ border-left: 5px solid #28a745; }}
                .test-failed {{ border-left: 5px solid #dc3545; }}
                .test-skipped {{ border-left: 5px solid #ffc107; }}
                .step {{ margin: 5px 0; padding: 5px; background-color: #f9f9f9; }}
                .step-pass {{ color: #28a745; }}
                .step-fail {{ color: #dc3545; }}
            </style>
        </head>
        <body>
            <div class="header">
                <h1>{self.report_title}</h1>
                <p>Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
            </div>
            
            <div class="summary">
                <div class="summary-box passed">
                    <div>Total: {total_tests}</div>
                    <div>Passed: {passed_tests}</div>
                </div>
                <div class="summary-box failed">
                    <div>Failed: {failed_tests}</div>
                </div>
                <div class="summary-box skipped">
                    <div>Skipped: {skipped_tests}</div>
                </div>
            </div>
        """

        # Add individual test results to the HTML
        for test in self.test_results:
            # Create CSS class based on test status
            status_class = f"test-{test['status'].lower()}"
            # Get the status text
            status_text = test['status']
            
            # Add test information to HTML
            html += f"""
            <div class="test-result {status_class}">
                <div class="test-name">{test['name']} - {status_text}</div>
                <div>Start Time: {test['start_time'].strftime('%H:%M:%S')}</div>
                <div>End Time: {test['end_time'].strftime('%H:%M:%S') if 'end_time' in test else 'N/A'}</div>
            """
            
            # Add test description if it exists
            if test['description']:
                html += f"<div>Description: {test['description']}</div>"
            
            # Add failure message if test failed
            if test['failure_message']:
                html += f"<div>Failure: {test['failure_message']}</div>"
            
            # Add test steps if they exist
            if test['steps']:
                html += "<div><strong>Steps:</strong></div>"
                # Add each step to the HTML
                for step in test['steps']:
                    # Create CSS class based on step status
                    step_class = f"step-{step['status'].lower()}"
                    # Add step information to HTML
                    html += f"""
                    <div class="step {step_class}">
                        [{step['timestamp']}] {step['step']} - {step['status']}
                        {f': {step["details"]}' if step['details'] else ''}
                    </div>
                    """
            
            html += "</div>"  # Close test-result div

        # Close the HTML document
        html += """
        </body>
        </html>
        """
        
        # Return the complete HTML content
        return html