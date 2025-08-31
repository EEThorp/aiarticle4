from crewai.tools import BaseTool
from typing import Type, Optional, List
from pydantic import BaseModel, Field
import urllib.parse
import os
from dotenv import load_dotenv
from firecrawl import FirecrawlApp

load_dotenv()

class JobScraperInput(BaseModel):
    """Input schema for JobScraperTool."""
    job_title: str = Field(..., description="The job title to search for (e.g., 'Software Engineer', 'Data Scientist')")
    location: str = Field(..., description="The location to search in (e.g., 'Reading, England', 'Remote')")
    experience_level: str = Field(default="", description="Experience level filter (e.g., 'entry_level', 'mid_level', 'senior_level')")
    skills: Optional[str] = Field(default="", description="Additional skills to include in search (comma-separated)")

class JobScraperTool(BaseTool):
    name: str = "Indeed Job Scraper"
    description: str = (
        "A specialized tool for scraping job listings from Indeed.com based on job title, location, "
        "experience level, and skills. Returns structured job data including titles, companies, "
        "locations, descriptions, and links."
    )
    args_schema: Type[BaseModel] = JobScraperInput

    def _run(self, job_title: str, location: str, experience_level: str = "", skills: str = "") -> str:
        try:
            # Ensure .env file is loaded
            load_dotenv()
            
            # Check for API key
            api_key = os.getenv("FIRECRAWL_API_KEY")
            if not api_key:
                return "Error: FIRECRAWL_API_KEY environment variable not set. Please set your Firecrawl API key in your .env file."
            
            # Construct Indeed search URL
            base_url = "https://uk.indeed.com/jobs"
            
            # Build search query
            search_query = job_title
            if skills:
                search_query += f" {skills.replace(',', ' ')}"
            
            params = {
                'q': search_query,
                'l': location,
            }
            
            # Add experience level filter if provided
            experience_mapping = {
                'entry_level': 'entry_level',
                'mid_level': 'mid_level', 
                'senior_level': 'senior_level'
            }
            
            if experience_level.lower() in experience_mapping:
                params['explvl'] = experience_mapping[experience_level.lower()]
            
            # Construct final URL
            query_string = urllib.parse.urlencode(params)
            search_url = f"{base_url}?{query_string}"
            
            # Use Firecrawl API directly for better control
            app = FirecrawlApp(api_key=api_key)
            
            # Scrape the Indeed page with correct parameters
            scrape_result = app.scrape(
                url=search_url,
                formats=['markdown'],
                only_main_content=True,
                timeout=30000  # 30 seconds timeout
            )
            
            # Extract content from the result
            if hasattr(scrape_result, 'markdown') and scrape_result.markdown:
                content = scrape_result.markdown
            elif hasattr(scrape_result, 'content') and scrape_result.content:
                content = scrape_result.content
            else:
                content = str(scrape_result)
            
            # Add metadata about the search
            metadata = f"""
# Job Search Results

**Search Parameters:**
- Job Title: {job_title}
- Location: {location}
- Experience Level: {experience_level if experience_level else 'Not specified'}
- Skills: {skills if skills else 'Not specified'}
- Search URL: {search_url}

---

{content}
"""
            return metadata
                
        except Exception as e:
            return f"Error occurred while scraping jobs: {str(e)}"


class MyCustomToolInput(BaseModel):
    """Input schema for MyCustomTool."""
    argument: str = Field(..., description="Description of the argument.")

class MyCustomTool(BaseTool):
    name: str = "Name of my tool"
    description: str = (
        "Clear description for what this tool is useful for, your agent will need this information to use it."
    )
    args_schema: Type[BaseModel] = MyCustomToolInput

    def _run(self, argument: str) -> str:
        # Implementation goes here
        return "this is an example of a tool output, ignore it and move along."
