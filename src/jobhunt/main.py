#!/usr/bin/env python
import sys
import warnings
import os
from datetime import datetime
from dotenv import load_dotenv

from jobhunt.crew import Jobhunt

# Load environment variables
load_dotenv()

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")

# This main file is intended to be a way for you to run your
# crew locally, so refrain from adding unnecessary logic into this file.
# Replace with inputs you want to test with, it will automatically
# interpolate any tasks and agents information

def run():
    """
    Run the crew with job search parameters.
    """
    # Default job search parameters - can be overridden via environment variables or command line
    inputs = {
        'job_title': os.getenv('JOB_TITLE', 'Software Engineer'),
        'location': os.getenv('LOCATION', 'Reading, England'),
        'experience_level': os.getenv('EXPERIENCE_LEVEL', 'entry_level'),
        'skills': os.getenv('SKILLS', 'Python, JavaScript, SQL'),
        'current_year': str(datetime.now().year)
    }
    
    print(f"Starting job search with parameters:")
    print(f"Job Title: {inputs['job_title']}")
    print(f"Location: {inputs['location']}")
    print(f"Experience Level: {inputs['experience_level']}")
    print(f"Skills: {inputs['skills']}")
    print("-" * 50)
    
    try:
        result = Jobhunt().crew().kickoff(inputs=inputs)
        print("\n" + "="*50)
        print("JOB SEARCH COMPLETED SUCCESSFULLY!")
        print("="*50)
        print("Check the 'job_search_report.md' file for your comprehensive job search report.")
        return result
    except Exception as e:
        raise Exception(f"An error occurred while running the crew: {e}")

def run_with_params(job_title: str, location: str, experience_level: str = "", skills: str = ""):
    """
    Run the crew with specific job search parameters.
    This function is designed to be called from the Streamlit interface.
    """
    inputs = {
        'job_title': job_title,
        'location': location,
        'experience_level': experience_level,
        'skills': skills,
        'current_year': str(datetime.now().year)
    }
    
    try:
        result = Jobhunt().crew().kickoff(inputs=inputs)
        return result
    except Exception as e:
        raise Exception(f"An error occurred while running the crew: {e}")

def train():
    """
    Train the crew for a given number of iterations.
    """
    inputs = {
        'job_title': 'Software Engineer',
        'location': 'Reading, England',
        'experience_level': 'entry_level',
        'skills': 'Python, JavaScript, SQL',
        'current_year': str(datetime.now().year)
    }
    try:
        Jobhunt().crew().train(n_iterations=int(sys.argv[1]), filename=sys.argv[2], inputs=inputs)

    except Exception as e:
        raise Exception(f"An error occurred while training the crew: {e}")

def replay():
    """
    Replay the crew execution from a specific task.
    """
    try:
        Jobhunt().crew().replay(task_id=sys.argv[1])

    except Exception as e:
        raise Exception(f"An error occurred while replaying the crew: {e}")

def test():
    """
    Test the crew execution and returns the results.
    """
    inputs = {
        'job_title': 'Software Engineer',
        'location': 'Reading, England', 
        'experience_level': 'entry_level',
        'skills': 'Python, JavaScript, SQL',
        'current_year': str(datetime.now().year)
    }
    
    try:
        Jobhunt().crew().test(n_iterations=int(sys.argv[1]), eval_llm=sys.argv[2], inputs=inputs)

    except Exception as e:
        raise Exception(f"An error occurred while testing the crew: {e}")

if __name__ == "__main__":
    run()
