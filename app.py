"""
Flask Backend for Threat Analyst Crew Web Application
------------------------------------------------------
A web API that runs Crew.AI agents to analyze cyber threats and generate security bulletins.
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
import os
from dotenv import load_dotenv
from crewai import Agent, Task, Crew, Process
from crewai_tools import SerperDevTool
from langchain_groq import ChatGroq

# Load environment variables
load_dotenv()

# Initialize Flask app
app = Flask(__name__)
CORS(app)  # Enable CORS for frontend requests

# Initialize LLM - Using Groq (works reliably with CrewAI 0.28.8)
# Note: Gemini has compatibility issues with current CrewAI version
print("Initializing Groq LLM for Crew.AI agents...")
llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0.7,
    groq_api_key=os.getenv("GROQ_API_KEY")
)

# Initialize Google Search Tool
search_tool = SerperDevTool()

# Define Agents
threat_researcher = Agent(
    role="Cyber Threat Intelligence Specialist",
    goal=(
        "Use Google Search to gather all necessary, current technical facts, "
        "initial reports, indicators of compromise (IOCs), and affected systems "
        "related to the specified cyber threat."
    ),
    backstory=(
        "You are an elite cyber threat intelligence specialist with over 15 years "
        "of experience in tracking emerging threats, malware campaigns, and APT groups. "
        "Your expertise lies in rapidly gathering and synthesizing threat data from "
        "multiple sources including security blogs, threat feeds, and research papers."
    ),
    tools=[search_tool],
    verbose=True,
    allow_delegation=False,
    llm=llm
)

vulnerability_analyst = Agent(
    role="Security Vulnerability Analyst",
    goal=(
        "Analyze the raw technical data and determine HOW the threat works. "
        "Identify vulnerabilities, affected software/OS versions, and suggest "
        "immediate technical mitigation steps."
    ),
    backstory=(
        "You are a highly skilled security vulnerability analyst with deep expertise in "
        "reverse engineering malware, analyzing exploit chains, and understanding "
        "software vulnerabilities. Your analysis has helped patch critical "
        "security flaws before they could be exploited at scale."
    ),
    tools=[],
    verbose=True,
    allow_delegation=False,
    llm=llm
)

security_report_writer = Agent(
    role="Executive Communications Officer",
    goal=(
        "Transform technical findings into a concise, non-technical, professional "
        "Security Bulletin for department heads and managers. Use the structure: "
        "Summary, Technical Impact, and Recommended Actions."
    ),
    backstory=(
        "You are an experienced executive communications officer specializing in "
        "cybersecurity reporting. You excel at translating complex technical threats "
        "into clear, actionable guidance for C-level executives and department heads."
    ),
    tools=[],
    verbose=True,
    allow_delegation=False,
    llm=llm
)

def create_tasks(threat_topic):
    """Create the three tasks for threat analysis"""
    
    research_task = Task(
        description=(
            f"Research the following cyber threat: '{threat_topic}'\n\n"
            "Your research MUST include:\n"
            "1. Current technical facts about the threat\n"
            "2. Initial discovery reports and timeline\n"
            "3. Known Indicators of Compromise (IOCs)\n"
            "4. Affected systems, software, or OS versions\n"
            "5. Known threat actors or attribution\n"
            "6. Attack vectors and infection methods\n"
            "7. Original source links and references\n\n"
            "Use the Google Search tool to find credible information."
        ),
        agent=threat_researcher,
        expected_output="A detailed research report with key findings, IOCs, and references"
    )
    
    analysis_task = Task(
        description=(
            "Analyze the technical threat data provided.\n\n"
            "Your analysis MUST cover:\n"
            "1. HOW the threat works (attack chain)\n"
            "2. Underlying vulnerabilities (CVE numbers, types, CVSS scores)\n"
            "3. Affected software versions and configurations\n"
            "4. Operating systems at risk\n"
            "5. Prerequisites for successful exploitation\n"
            "6. Immediate technical mitigation steps\n"
            "7. Long-term remediation recommendations"
        ),
        agent=vulnerability_analyst,
        expected_output="A detailed vulnerability analysis with mitigation procedures",
        context=[research_task]
    )
    
    reporting_task = Task(
        description=(
            "Create a professional Security Bulletin for department heads.\n\n"
            "The bulletin MUST be structured with these exact headings:\n\n"
            "1. SUMMARY:\n"
            "   - Brief threat overview in non-technical language\n"
            "   - Why this matters to the organization\n"
            "   - Severity level (Critical/High/Medium/Low)\n"
            "   - Date of discovery and current status\n\n"
            "2. TECHNICAL IMPACT:\n"
            "   - What systems or data are at risk\n"
            "   - Potential business consequences\n"
            "   - Likelihood of being targeted\n\n"
            "3. RECOMMENDED ACTIONS:\n"
            "   - Immediate actions required (priority order)\n"
            "   - Responsible teams or departments\n"
            "   - Timeline for implementation\n"
            "   - Long-term strategic recommendations\n\n"
            "Use clear, executive-friendly language and bullet points."
        ),
        agent=security_report_writer,
        expected_output="A professional Security Bulletin with Summary, Technical Impact, and Recommended Actions",
        context=[analysis_task]
    )
    
    return [research_task, analysis_task, reporting_task]

@app.route('/run_crew', methods=['POST'])
def run_crew():
    """
    API endpoint to run the Threat Analyst Crew
    Accepts: JSON with 'threat_topic' field
    Returns: JSON with 'bulletin' field containing the security report
    """
    try:
        # Get threat topic from request
        data = request.get_json()
        threat_topic = data.get('threat_topic', '')
        
        if not threat_topic:
            return jsonify({
                'error': 'Please provide a threat_topic in the request'
            }), 400
        
        print(f"\n{'='*80}")
        print(f"Received threat analysis request: {threat_topic}")
        print(f"{'='*80}\n")
        
        # Create tasks
        tasks = create_tasks(threat_topic)
        
        # Create and execute crew
        crew = Crew(
            agents=[threat_researcher, vulnerability_analyst, security_report_writer],
            tasks=tasks,
            process=Process.sequential,
            verbose=True
        )
        
        # Execute the crew
        result = crew.kickoff()
        
        # Format the response
        bulletin = f"""{'='*80}
SECURITY BULLETIN
{'='*80}

Threat Analyzed: {threat_topic}

{str(result)}
"""
        
        print(f"\n{'='*80}")
        print("Threat analysis completed successfully!")
        print(f"{'='*80}\n")
        
        return jsonify({
            'success': True,
            'bulletin': bulletin,
            'threat_topic': threat_topic
        })
    
    except Exception as e:
        print(f"\nError during threat analysis: {str(e)}\n")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/', methods=['GET'])
def home():
    """Home route - serves a simple API info page"""
    return """
    <h1>Threat Analyst Crew API</h1>
    <p>POST to /run_crew with JSON: {"threat_topic": "your threat description"}</p>
    <p>Use index.html for the web interface</p>
    """

@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'groq_api_configured': bool(os.getenv('GROQ_API_KEY')),
        'serper_api_configured': bool(os.getenv('SERPER_API_KEY'))
    })

if __name__ == '__main__':
    # Check required environment variables
    if not os.getenv('GROQ_API_KEY'):
        print("="*80)
        print("WARNING: GROQ_API_KEY not set!")
        print("Please set it in your .env file")
        print("="*80)
    
    if not os.getenv('SERPER_API_KEY'):
        print("="*80)
        print("WARNING: SERPER_API_KEY not set!")
        print("Please set it in your .env file")
        print("="*80)
    
    print("\n" + "="*80)
    print("Starting Threat Analyst Crew Web Application")
    print("="*80)
    print("\nFlask server starting on http://localhost:5000")
    print("Open index.html in your browser to use the web interface\n")
    
    app.run(debug=True, host='0.0.0.0', port=5000)

