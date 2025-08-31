#!/usr/bin/env python
"""
Streamlit UI for the JobHunt CrewAI application.
This provides a user-friendly interface for job searching using AI agents.
"""

import streamlit as st
import os
import sys
from datetime import datetime
from dotenv import load_dotenv

# Add the src directory to the Python path
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from jobhunt.main import run_with_params

# Load environment variables
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="JobHunt AI Assistant",
    page_icon="🔍",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .sub-header {
        font-size: 1.5rem;
        color: #ff7f0e;
        margin-bottom: 1rem;
    }
    .info-box {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 1rem 0;
    }
    .success-box {
        background-color: #d4edda;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 5px solid #28a745;
        margin: 1rem 0;
    }
    .warning-box {
        background-color: #fff3cd;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 5px solid #ffc107;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

def main():
    # Header
    st.markdown('<h1 class="main-header">🔍 JobHunt AI Assistant</h1>', unsafe_allow_html=True)
    st.markdown('<p style="text-align: center; font-size: 1.2rem; color: #666;">Find your dream job with AI-powered job search and analysis</p>', unsafe_allow_html=True)
    
    # Sidebar for API key configuration
    with st.sidebar:
        st.markdown('<h2 class="sub-header">⚙️ Configuration</h2>', unsafe_allow_html=True)
        
        # API Key input
        existing_api_key = os.getenv("FIRECRAWL_API_KEY", "")
        
        if existing_api_key:
            st.success("✅ API Key loaded from environment!")
            st.info(f"🔑 Using API key: {existing_api_key[:8]}{'*' * (len(existing_api_key) - 8)}")
            api_key = existing_api_key
        else:
            api_key = st.text_input(
                "Firecrawl API Key",
                type="password",
                value="",
                help="Get your API key from https://firecrawl.dev or set FIRECRAWL_API_KEY environment variable"
            )
            
            if api_key:
                os.environ["FIRECRAWL_API_KEY"] = api_key
                st.success("✅ API Key configured!")
            else:
                st.warning("⚠️ Please enter your Firecrawl API key or set it as an environment variable.")
        
        st.markdown("---")
        
        # User preferences from knowledge base
        st.markdown('<h3 class="sub-header">👤 Your Profile</h3>', unsafe_allow_html=True)
        try:
            with open("knowledge/user_preference.txt", "r") as f:
                user_info = f.read()
            st.markdown(f'<div class="info-box"><strong>Profile:</strong><br>{user_info}</div>', unsafe_allow_html=True)
        except FileNotFoundError:
            st.info("💡 Add your profile information to knowledge/user_preference.txt for personalized results.")
    
    # Main content area
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown('<h2 class="sub-header">🎯 Job Search Parameters</h2>', unsafe_allow_html=True)
        
        # Job search form
        with st.form("job_search_form"):
            # Job title input
            job_title = st.text_input(
                "Job Title *",
                value="Software Engineer",
                help="Enter the job title you're looking for (e.g., 'Software Engineer', 'Data Scientist', 'Product Manager')"
            )
            
            # Location input
            location = st.text_input(
                "Location *",
                value="Reading, England",
                help="Enter the location where you want to work (e.g., 'Reading, England', 'Remote', 'New York, NY')"
            )
            
            # Experience level selection
            experience_level = st.selectbox(
                "Experience Level",
                options=["", "entry_level", "mid_level", "senior_level"],
                index=1,
                help="Select your experience level to filter appropriate job listings"
            )
            
            # Skills input
            skills = st.text_area(
                "Skills (Optional)",
                value="Python, JavaScript, SQL",
                help="Enter relevant skills separated by commas (e.g., 'Python, JavaScript, React, AWS')",
                height=80
            )
            
            # Advanced options
            with st.expander("🔧 Advanced Options"):
                st.info("Additional filtering options will be added in future versions.")
                
            # Submit button
            submitted = st.form_submit_button(
                "🚀 Start Job Search",
                use_container_width=True
            )
    
    with col2:
        st.markdown('<h2 class="sub-header">📋 How It Works</h2>', unsafe_allow_html=True)
        
        steps = [
            "🔍 **Research**: AI agent scrapes Indeed.com for relevant job listings with direct URLs",
            "📊 **Analyze**: AI agent filters and ranks jobs with clickable application links", 
            "📝 **Report**: AI agent creates a comprehensive report with immediate action items and job URLs"
        ]
        
        for i, step in enumerate(steps, 1):
            st.markdown(f"**{i}.** {step}")
        
        st.markdown("---")
        
        st.markdown('<h3 class="sub-header">💡 Tips</h3>', unsafe_allow_html=True)
        tips = [
            "Be specific with job titles for better results",
            "Include location preferences or use 'Remote' for remote work",
            "List your key skills to find the best matches",
            "Get direct URLs to apply immediately to relevant jobs",
            "The AI provides prioritized action items with clickable links"
        ]
        
        for tip in tips:
            st.markdown(f"• {tip}")
    
    # Handle form submission
    if submitted:
        if not api_key or not api_key.strip():
            st.error("❌ Please configure your Firecrawl API key in the sidebar or set the FIRECRAWL_API_KEY environment variable before starting the job search.")
            return
            
        if not job_title.strip() or not location.strip():
            st.error("❌ Please fill in both Job Title and Location fields.")
            return
        
        # Display search parameters
        st.markdown('<h2 class="sub-header">🔄 Running Job Search...</h2>', unsafe_allow_html=True)
        
        search_params = {
            "Job Title": job_title,
            "Location": location,
            "Experience Level": experience_level if experience_level else "Not specified",
            "Skills": skills if skills.strip() else "Not specified"
        }
        
        params_df = [{"Parameter": k, "Value": v} for k, v in search_params.items()]
        st.table(params_df)
        
        # Progress indicators
        progress_bar = st.progress(0)
        status_text = st.empty()
        
        try:
            # Update progress
            status_text.text("🔍 Starting job research agent...")
            progress_bar.progress(20)
            
            # Run the crew
            result = run_with_params(
                job_title=job_title,
                location=location,
                experience_level=experience_level,
                skills=skills
            )
            
            progress_bar.progress(100)
            status_text.text("✅ Job search completed successfully!")
            
            # Display success message
            st.markdown(f'''
            <div class="success-box">
                <h3>🎉 Job Search Completed!</h3>
                <p>Your comprehensive job search report has been generated successfully.</p>
                <p><strong>Report saved to:</strong> job_search_report.md</p>
                <p><strong>Search completed at:</strong> {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}</p>
            </div>
            ''', unsafe_allow_html=True)
            
            # Display report if available
            try:
                with open("job_search_report.md", "r", encoding="utf-8") as f:
                    report_content = f.read()
                
                st.markdown('<h2 class="sub-header">📄 Your Job Search Report</h2>', unsafe_allow_html=True)
                
                # Create tabs for different views
                tab1, tab2 = st.tabs(["📖 Formatted Report", "📝 Raw Markdown"])
                
                with tab1:
                    st.markdown(report_content)
                
                with tab2:
                    st.code(report_content, language="markdown")
                
                # Download button
                st.download_button(
                    label="💾 Download Report",
                    data=report_content,
                    file_name=f"job_search_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.md",
                    mime="text/markdown"
                )
                
            except FileNotFoundError:
                st.warning("⚠️ Report file not found. The job search may have completed with errors.")
                
        except Exception as e:
            progress_bar.progress(0)
            status_text.text("")
            st.error(f"❌ An error occurred during the job search: {str(e)}")
            st.markdown(f'''
            <div class="warning-box">
                <h3>🔧 Troubleshooting Tips:</h3>
                <ul>
                    <li>Check your Firecrawl API key is valid</li>
                    <li>Ensure you have a stable internet connection</li>
                    <li>Try simplifying your search parameters</li>
                    <li>Check the console for detailed error messages</li>
                </ul>
            </div>
            ''', unsafe_allow_html=True)

    # Footer
    st.markdown("---")
    st.markdown(
        '<p style="text-align: center; color: #666; font-size: 0.9rem;">'
        'Built with ❤️ using CrewAI, Firecrawl, and Streamlit | '
        f'© {datetime.now().year} JobHunt AI Assistant'
        '</p>', 
        unsafe_allow_html=True
    )

if __name__ == "__main__":
    main()
