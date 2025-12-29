import time
import json
import os
import threading
import random
import matplotlib.pyplot as plt
import numpy as np
from datetime import datetime, timedelta

class AIVAProductivityEvaluator:
    """
    AIVA Productivity Evaluator
    
    This class implements the productivity scoring formula:
    PS = (0.3×TA) + (0.2×IT) + (0.2×MLA) + (0.2×PA) − (0.1×RT)
    
    Where:
    - TA = Task Automation Score (How well AIVA automates tasks)
    - IT = Integration with Productivity Tools (How many external tools AIVA supports)
    - MLA = Machine Learning Adaptation (How well AIVA personalizes responses)
    - PA = Personalized Assistance Score (How effectively AIVA tailors assistance)
    - RT = Response Time in seconds (Lower is better)
    """
    
    def __init__(self):
        # Initialize default evaluation parameters
        self.task_automation_score = 0
        self.integration_score = 0
        self.ml_adaptation_score = 0
        self.personalized_assistance_score = 0
        self.response_times = []
        
        # Tracking for task completion
        self.tasks_attempted = 0
        self.tasks_completed = 0
        
        # Load previous evaluation data if exists
        self.evaluation_history = []
        self.load_evaluation_history()
        
        # Initialize performance test scenarios
        self.test_scenarios = self._initialize_test_scenarios()
        
    def _initialize_test_scenarios(self):
        """Define test scenarios for AIVA evaluation"""
        return {
            "email_tasks": [
                "send an email to test@example.com regarding project update",
                "email to John about meeting tomorrow",
                "send a mail to support team with subject system issue"
            ],
            "excel_tasks": [
                "create new sheet",
                "write quarterly sales in cell A1",
                "sum formula in cell B5 for B1 to B4",
                "bold row 1",
                "currency format column B"
            ],
            "web_tasks": [
                "open gmail",
                "search for artificial intelligence news",
                "open youtube",
                "new tab",
                "close tab"
            ],
            "system_tasks": [
                "time",
                "joke",
                "who are you",
                "what can you do"
            ]
        }
    
    def start_task_timer(self):
        """Start timer for task execution"""
        self.task_start_time = time.time()
    
    def end_task_timer(self, success=True):
        """
        End timer for task execution and record metrics
        
        Args:
            success: Whether the task was completed successfully
        """
        if not hasattr(self, 'task_start_time'):
            return
            
        task_time = time.time() - self.task_start_time
        self.response_times.append(task_time)
        
        self.tasks_attempted += 1
        if success:
            self.tasks_completed += 1
            
        delattr(self, 'task_start_time')
    
    def calculate_productivity_score(self):
        """
        Calculate the AIVA Productivity Score using the formula:
        PS = (0.3×TA) + (0.2×IT) + (0.2×MLA) + (0.2×PA) − (0.1×RT)
        
        Returns:
            float: Productivity score out of 100
        """
        # Calculate average response time (cap at 10 seconds)
        avg_response_time = min(10.0, sum(self.response_times) / max(1, len(self.response_times)))
        
        # Task completion rate influence on task automation score
        completion_factor = self.get_task_completion_rate() / 100
        self.task_automation_score *= completion_factor
        
        # Apply the formula
        productivity_score = (
            (0.3 * self.task_automation_score) +
            (0.2 * self.integration_score) +
            (0.2 * self.ml_adaptation_score) +
            (0.2 * self.personalized_assistance_score) -
            (0.1 * avg_response_time)
        )
        
        # Ensure score is between 0 and 100
        return max(0, min(100, productivity_score))
    
    def get_task_completion_rate(self):
        """Calculate the percentage of tasks successfully completed"""
        if self.tasks_attempted == 0:
            return 0
        return (self.tasks_completed / self.tasks_attempted) * 100
    
    def get_average_response_time(self):
        """Calculate the average response time in seconds"""
        if not self.response_times:
            return 0
        return sum(self.response_times) / len(self.response_times)
    
    def set_evaluation_scores(self, task_automation, integration, ml_adaptation, personalized_assistance):
        """
        Set the evaluation scores for AIVA
        
        Args:
            task_automation: Score for how well AIVA automates tasks (0-100)
            integration: Score for tool integration capabilities (0-100)
            ml_adaptation: Score for machine learning adaptation (0-100)
            personalized_assistance: Score for personalization (0-100)
        """
        self.task_automation_score = max(0, min(100, task_automation))
        self.integration_score = max(0, min(100, integration))
        self.ml_adaptation_score = max(0, min(100, ml_adaptation))
        self.personalized_assistance_score = max(0, min(100, personalized_assistance))
    
    def run_performance_evaluation(self, aiva_module=None):
        """
        Run automated performance evaluation on AIVA
        This function will test response times and task completion for various scenarios
        
        Args:
            aiva_module: Reference to the aiva module (if None, will use mock testing)
        """
        print("Starting AIVA Performance Evaluation...")
        
        # Reset metrics for new evaluation
        self.tasks_attempted = 0
        self.tasks_completed = 0
        self.response_times = []
        
        if aiva_module is None:
            # Mock testing mode
            print("Running in mock testing mode (no actual AIVA module provided)")
            self._run_mock_performance_tests()
        else:
            # Actual testing with AIVA module
            self._run_actual_performance_tests(aiva_module)
        
        # Calculate and store results
        completion_rate = self.get_task_completion_rate()
        avg_response_time = self.get_average_response_time()
        
        # Update scores based on performance
        # This is a simplified approach - in a real implementation, 
        # these would be calculated from more detailed metrics
        self.task_automation_score = 95 * (completion_rate / 100)
        
        # Calculate final productivity score
        productivity_score = self.calculate_productivity_score()
        
        # Record this evaluation
        evaluation = {
            'date': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            'productivity_score': productivity_score,
            'task_completion_rate': completion_rate,
            'avg_response_time': avg_response_time,
            'task_automation_score': self.task_automation_score,
            'integration_score': self.integration_score,
            'ml_adaptation_score': self.ml_adaptation_score,
            'personalized_assistance_score': self.personalized_assistance_score
        }
        
        self.evaluation_history.append(evaluation)
        self.save_evaluation_history()
        
        # Print results
        self._print_evaluation_results(evaluation)
        
        return evaluation
    
    def _run_mock_performance_tests(self):
        """Run mock performance tests when no AIVA module is provided"""
        # Simulate running through all test scenarios
        total_tests = sum(len(tests) for tests in self.test_scenarios.values())
        
        for category, tests in self.test_scenarios.items():
            print(f"Testing {category} ({len(tests)} tests)...")
            
            for test in tests:
                # Simulate task execution time between 0.5 and 2.5 seconds
                self.start_task_timer()
                
                # Simulate processing time
                time.sleep(random.uniform(0.5, 2.5))
                
                # Simulate success rate of approximately 92%
                success = random.random() < 0.92
                
                self.end_task_timer(success)
                
                result = "✓" if success else "✗"
                print(f"  {result} Testing: \"{test}\" - {self.response_times[-1]:.2f}s")
    
    def _run_actual_performance_tests(self, aiva_module):
        """
        Run actual performance tests using the AIVA module
        
        Args:
            aiva_module: Reference to the aiva module
        """
        # TODO: Implement actual testing with aiva module
        # This would involve calling actual aiva functions and measuring their performance
        pass
    
    def _print_evaluation_results(self, evaluation):
        """Print the evaluation results in a formatted way"""
        print("\n" + "="*50)
        print("AIVA PERFORMANCE EVALUATION RESULTS")
        print("="*50)
        print(f"Date: {evaluation['date']}")
        print(f"Productivity Score: {evaluation['productivity_score']:.1f}/100")
        print("-"*50)
        print(f"Task Completion Rate: {evaluation['task_completion_rate']:.1f}%")
        print(f"Average Response Time: {evaluation['avg_response_time']:.2f} seconds")
        print("-"*50)
        print("Component Scores:")
        print(f"  Task Automation: {evaluation['task_automation_score']:.1f}/100")
        print(f"  Tool Integration: {evaluation['integration_score']:.1f}/100")
        print(f"  ML Adaptation: {evaluation['ml_adaptation_score']:.1f}/100")
        print(f"  Personalized Assistance: {evaluation['personalized_assistance_score']:.1f}/100")
        print("="*50)
    
    def generate_performance_report(self, output_file="AIVA_performance_report.pdf"):
        """
        Generate a comprehensive performance report
        
        Args:
            output_file: Path to output PDF file
        """
        if not self.evaluation_history:
            print("No evaluation data available for reporting.")
            return
            
        # Create visualization of performance data
        self._create_performance_visualizations()
        
        # For now, just print that we would generate a report
        print(f"Performance report would be generated to {output_file}")
        print("(Report generation functionality requires additional libraries)")
    
    def _create_performance_visualizations(self):
        """Create visualizations of performance data"""
        if not self.evaluation_history:
            return
            
        # Extract data from history
        dates = [datetime.strptime(eval['date'], "%Y-%m-%d %H:%M:%S") for eval in self.evaluation_history]
        scores = [eval['productivity_score'] for eval in self.evaluation_history]
        completion_rates = [eval['task_completion_rate'] for eval in self.evaluation_history]
        response_times = [eval['avg_response_time'] for eval in self.evaluation_history]
        
        # Plotting
        plt.figure(figsize=(12, 10))
        
        # Plot 1: Productivity Score over time
        plt.subplot(3, 1, 1)
        plt.plot(dates, scores, 'b-', marker='o')
        plt.title('AIVA Productivity Score Over Time')
        plt.ylabel('Score (0-100)')
        plt.grid(True)
        
        # Plot 2: Task Completion Rate
        plt.subplot(3, 1, 2)
        plt.plot(dates, completion_rates, 'g-', marker='s')
        plt.title('Task Completion Rate')
        plt.ylabel('Completion Rate (%)')
        plt.grid(True)
        
        # Plot 3: Response Time
        plt.subplot(3, 1, 3)
        plt.plot(dates, response_times, 'r-', marker='^')
        plt.title('Average Response Time')
        plt.ylabel('Time (seconds)')
        plt.grid(True)
        
        plt.tight_layout()
        plt.savefig('AIVA_performance_trends.png')
        plt.close()
        
        print("Performance visualizations saved to AIVA_performance_trends.png")
        
        # Component scores radar chart for the most recent evaluation
        latest = self.evaluation_history[-1]
        
        categories = ['Task Automation', 'Tool Integration', 
                     'ML Adaptation', 'Personalized Assistance']
        
        values = [
            latest['task_automation_score'],
            latest['integration_score'],
            latest['ml_adaptation_score'],
            latest['personalized_assistance_score']
        ]
        
        # Create radar chart
        angles = np.linspace(0, 2*np.pi, len(categories), endpoint=False).tolist()
        values.append(values[0])
        angles.append(angles[0])
        
        fig, ax = plt.subplots(figsize=(8, 8), subplot_kw=dict(polar=True))
        ax.plot(angles, values, 'o-', linewidth=2)
        ax.fill(angles, values, alpha=0.25)
        ax.set_thetagrids(np.degrees(angles[:-1]), categories)
        ax.set_ylim(0, 100)
        ax.grid(True)
        ax.set_title('AIVA Component Scores', size=15)
        
        plt.savefig('AIVA_component_scores.png')
        plt.close()
        
        print("Component scores visualization saved to AIVA_component_scores.png")
    
    def save_evaluation_history(self, filename="aiva_evaluation_history.json"):
        """Save evaluation history to file"""
        try:
            with open(filename, 'w') as f:
                json.dump(self.evaluation_history, f, indent=4)
        except Exception as e:
            print(f"Error saving evaluation history: {e}")
    
    def load_evaluation_history(self, filename="aiva_evaluation_history.json"):
        """Load evaluation history from file"""
        try:
            if os.path.exists(filename):
                with open(filename, 'r') as f:
                    self.evaluation_history = json.load(f)
        except Exception as e:
            print(f"Error loading evaluation history: {e}")


# Example usage
if __name__ == "__main__":
    # Create evaluator
    evaluator = AIVAProductivityEvaluator()
    
    # Set initial scores
    evaluator.set_evaluation_scores(
        task_automation=95,  # Task automation score
        integration=80,      # Integration with tools score
        ml_adaptation=90,    # Machine learning adaptation score
        personalized_assistance=85  # Personalized assistance score
    )
    
    # Run performance evaluation
    evaluation = evaluator.run_performance_evaluation()
    
    # Generate performance report
    evaluator.generate_performance_report()
    
    # Display the PS calculation as shown in your requirements
    print("\nCalculation of Productivity Score (PS):")
    print("PS = (0.3×TA) + (0.2×IT) + (0.2×MLA) + (0.2×PA) − (0.1×RT)")
    
    ta = evaluator.task_automation_score
    it = evaluator.integration_score
    mla = evaluator.ml_adaptation_score
    pa = evaluator.personalized_assistance_score
    rt = evaluator.get_average_response_time()
    
    print(f"PS = (0.3×{ta:.1f}) + (0.2×{it:.1f}) + (0.2×{mla:.1f}) + (0.2×{pa:.1f}) − (0.1×{rt:.1f})")
    
    part1 = 0.3 * ta
    part2 = 0.2 * it
    part3 = 0.2 * mla
    part4 = 0.2 * pa
    part5 = 0.1 * rt
    
    print(f"PS = {part1:.1f} + {part2:.1f} + {part3:.1f} + {part4:.1f} - {part5:.1f}")
    
    total = part1 + part2 + part3 + part4 - part5
    
    print(f"PS = {total:.1f}")
