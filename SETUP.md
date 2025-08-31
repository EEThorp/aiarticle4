# JobHunt AI Assistant Setup Guide

This guide will help you set up the JobHunt AI Assistant for finding jobs using CrewAI and Firecrawl.

## Prerequisites

- Python 3.10 or higher
- A Firecrawl API key (get one from [firecrawl.dev](https://firecrawl.dev))
- An OpenAI API key (for CrewAI agents)

## Installation

1. **Clone and navigate to the project:**
   ```bash
   cd jobhunt
   ```

2. **Install dependencies using uv (recommended) or pip:**
   ```bash
   # Using uv (faster)
   uv sync
   
   # Or using pip
   pip install -e .
   ```

## Configuration

1. **Create a `.env` file in the project root:**
   ```bash
   # Copy the example and edit it
   cp .env.example .env
   ```

2. **Add your API keys to `.env`:**
   ```
   FIRECRAWL_API_KEY=your_firecrawl_api_key_here
   OPENAI_API_KEY=your_openai_api_key_here
   ```

3. **Optional: Set default job search parameters:**
   ```
   JOB_TITLE=Software Engineer
   LOCATION=Reading, England
   EXPERIENCE_LEVEL=entry_level
   SKILLS=Python, JavaScript, SQL
   ```

## Usage

### Option 1: Streamlit Web Interface (Recommended)

1. **Start the Streamlit app:**
   ```bash
   streamlit run src/jobhunt/streamlit_app.py
   ```

2. **Open your browser** and go to `http://localhost:8501`

3. **Configure your settings:**
   - Enter your Firecrawl API key in the sidebar
   - Fill in job search parameters
   - Click "Start Job Search"

### Option 2: Command Line Interface

1. **Set environment variables:**
   ```bash
   export FIRECRAWL_API_KEY="your_api_key"
   export JOB_TITLE="Software Engineer"
   export LOCATION="Reading, England"
   export EXPERIENCE_LEVEL="entry_level"
   export SKILLS="Python, JavaScript, SQL"
   ```

2. **Run the job search:**
   ```bash
   python src/jobhunt/main.py
   ```

3. **Check the results:**
   - View the generated `job_search_report.md` file
   - Contains comprehensive job analysis and recommendations

## How It Works

The JobHunt AI Assistant uses three specialized AI agents:

1. **Job Researcher** 🔍
   - Scrapes Indeed.com using Firecrawl
   - Finds jobs matching your criteria
   - Extracts detailed job information

2. **Job Analyzer** 📊
   - Analyzes scraped job listings
   - Ranks jobs by relevance to your profile
   - Identifies skills gaps and market trends

3. **Job Report Writer** 📝
   - Creates comprehensive reports
   - Provides career advice and next steps
   - Formats findings into actionable insights

## Customization

### Modify Search Parameters

Edit the default values in `src/jobhunt/main.py` or use environment variables:

```python
inputs = {
    'job_title': os.getenv('JOB_TITLE', 'Your Default Title'),
    'location': os.getenv('LOCATION', 'Your Default Location'),
    'experience_level': os.getenv('EXPERIENCE_LEVEL', 'entry_level'),
    'skills': os.getenv('SKILLS', 'Your, Default, Skills'),
}
```

### Update User Profile

Edit `knowledge/user_preference.txt` to include your background:

```
User name is [Your Name].
User is [your experience level] with experience in [your skills].
User is interested in [your interests].
User is based in [your location].
```

### Customize Agents and Tasks

- **Agents**: Edit `src/jobhunt/config/agents.yaml`
- **Tasks**: Edit `src/jobhunt/config/tasks.yaml`
- **Tools**: Modify `src/jobhunt/tools/custom_tool.py`

## Troubleshooting

### Common Issues

1. **"FIRECRAWL_API_KEY not set" error:**
   - Ensure your `.env` file contains the correct API key
   - Verify the API key is valid on firecrawl.dev

2. **"No module named 'jobhunt'" error:**
   - Run `pip install -e .` from the project root
   - Ensure you're in the correct directory

3. **Streamlit not starting:**
   - Install streamlit: `pip install streamlit`
   - Check if port 8501 is available

4. **No job results found:**
   - Try broader search terms
   - Check if Indeed.com is accessible from your location
   - Verify your search parameters are valid

### Getting Help

1. Check the console output for detailed error messages
2. Ensure all dependencies are installed correctly
3. Verify your API keys are valid and have sufficient credits
4. Try running with simpler search parameters first

## Next Steps

After your first successful job search:

1. Review the generated report in `job_search_report.md`
2. Customize your user profile for better results
3. Experiment with different search parameters
4. Use the insights to improve your job applications

## Advanced Features

- **Training**: Use `python -m jobhunt.main train <iterations> <filename>` to train the crew
- **Replay**: Use `python -m jobhunt.main replay <task_id>` to replay specific tasks
- **Testing**: Use `python -m jobhunt.main test <iterations> <eval_llm>` to test performance

Happy job hunting! 🚀
