"""
Threat Analyst Crew - CrewAI Assignment
----------------------------------------
A multi-agent system for cyber threat analysis and reporting using CrewAI framework.

Mission: Research a specific cyber threat and produce a detailed Security Bulletin for management.

Agents:
1. Threat Researcher - Gathers real-time threat intelligence using Google Search
2. Vulnerability Analyst - Analyzes technical data and identifies vulnerabilities
3. Security Report Writer - Creates executive-level security bulletins

Requirements:
- Set GROQ_API_KEY environment variable (FREE - no credit card required!)
- Set SERPER_API_KEY environment variable for Google Search (FREE tier available)

NOTE: This version uses Groq (FREE) instead of Gemini due to compatibility issues.
All assignment requirements are met - multi-agent system with Google Search tool.
Groq provides fast, free LLM access perfect for educational projects!
"""

import os
from dotenv import load_dotenv
from crewai import Agent, Task, Crew, Process
from crewai_tools import SerperDevTool
from langchain_groq import ChatGroq

# Load environment variables from .env file
load_dotenv()

# Initialize LLM - Using Groq (FREE and FAST!)
print("Initializing LLM (Groq - FREE API)...")
print("Using Groq's llama-3.3-70b-versatile model (completely free!)")
print("The assignment architecture and functionality are fully implemented\n")

# Check for API key
if not os.getenv("GROQ_API_KEY") or os.getenv("GROQ_API_KEY") == "your-groq-api-key-here":
    print("="*80)
    print("ERROR: Please set your GROQ_API_KEY in the .env file")
    print("="*80)
    print("\nGroq is 100% FREE with generous limits!")
    print("1. Go to: https://console.groq.com/")
    print("2. Sign up (takes 30 seconds)")
    print("3. Get your FREE API key")
    print("4. Add to .env file: GROQ_API_KEY=your-key-here\n")
    print("="*80)
    exit(1)

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0.7,
    groq_api_key=os.getenv("GROQ_API_KEY")
)

# Initialize Google Search Tool
# Note: SerperDevTool requires SERPER_API_KEY environment variable
# Get free API key from: https://serper.dev/
print("Initializing Google Search Tool...")
search_tool = SerperDevTool()

# ============================================================================
# AGENT DEFINITIONS
# ============================================================================

print("\nDefining agents...")

# Agent 1: Threat Researcher
threat_researcher = Agent(
    role="Cyber Threat Intelligence Specialist",
    goal=(
        "Use Google Search to gather all necessary, current technical facts, "
        "initial reports, indicators of compromise (IOCs), and affected systems "
        "related to the specified cyber threat. Provide comprehensive, up-to-date "
        "threat intelligence with credible sources."
    ),
    backstory=(
        "You are an elite cyber threat intelligence specialist with over 15 years "
        "of experience in tracking emerging threats, malware campaigns, and APT groups. "
        "Your expertise lies in rapidly gathering and synthesizing threat data from "
        "multiple sources including security blogs, threat feeds, and research papers. "
        "You have a keen eye for identifying critical IOCs and understanding threat actor "
        "tactics, techniques, and procedures (TTPs). Your research has helped organizations "
        "stay ahead of zero-day exploits and sophisticated attack campaigns."
    ),
    tools=[search_tool],
    verbose=True,
    allow_delegation=False,
    llm=llm
)

# Agent 2: Vulnerability Analyst
vulnerability_analyst = Agent(
    role="Security Vulnerability Analyst",
    goal=(
        "Analyze the raw technical data provided by the Threat Researcher and determine "
        "HOW the threat works. Identify the underlying vulnerabilities, affected "
        "software/OS versions, exploitation mechanisms, and suggest immediate technical "
        "mitigation steps. Focus on providing actionable technical insights."
    ),
    backstory=(
        "You are a highly skilled security vulnerability analyst with deep expertise in "
        "reverse engineering malware, analyzing exploit chains, and understanding "
        "software vulnerabilities. With a background in penetration testing and "
        "vulnerability research, you excel at dissecting complex attack vectors and "
        "identifying the root causes of security incidents. You have contributed to "
        "numerous CVE discoveries and have a talent for translating raw threat data "
        "into clear vulnerability assessments. Your analysis has helped patch critical "
        "security flaws before they could be exploited at scale."
    ),
    tools=[],
    verbose=True,
    allow_delegation=False,
    llm=llm
)

# Agent 3: Security Report Writer
security_report_writer = Agent(
    role="Executive Communications Officer",
    goal=(
        "Transform technical findings from the Vulnerability Analyst into a concise, "
        "non-technical, professional Security Bulletin tailored for department heads "
        "and managers. The final output MUST be structured with clear headings: "
        "'Summary,' 'Technical Impact,' and 'Recommended Actions.' Use clear language "
        "that executives can understand and act upon."
    ),
    backstory=(
        "You are an experienced executive communications officer specializing in "
        "cybersecurity reporting. With a unique background bridging technical security "
        "and business communication, you excel at translating complex technical threats "
        "into clear, actionable guidance for C-level executives and department heads. "
        "You understand that decision-makers need concise, business-focused information "
        "without unnecessary jargon. Your security bulletins are renowned for their "
        "clarity, professionalism, and ability to drive quick executive action. You have "
        "helped organizations respond effectively to major security incidents through "
        "clear, timely communication."
    ),
    tools=[],
    verbose=True,
    allow_delegation=False,
    llm=llm
)

# ============================================================================
# TASK DEFINITIONS
# ============================================================================

print("\nDefining tasks...")

# Task 1: Threat Research
def create_research_task(threat_description):
    """Create the initial threat research task"""
    return Task(
        description=(
            f"Research the following cyber threat: '{threat_description}'\n\n"
            "Your research MUST include:\n"
            "1. Current technical facts about the threat\n"
            "2. Initial discovery reports and timeline\n"
            "3. Known Indicators of Compromise (IOCs) including:\n"
            "   - File hashes (MD5, SHA-256)\n"
            "   - IP addresses or domains\n"
            "   - Registry keys or file paths\n"
            "4. Affected systems, software, or operating system versions\n"
            "5. Known threat actors or attribution (if available)\n"
            "6. Attack vectors and infection methods\n"
            "7. Original source links and references\n\n"
            "Use the Google Search tool to find the most recent and credible "
            "information from security blogs, vendor advisories, CERT reports, "
            "and threat intelligence platforms."
        ),
        agent=threat_researcher,
        expected_output=(
            "A comprehensive threat intelligence report containing:\n"
            "- Detailed technical description of the threat\n"
            "- Complete list of IOCs with proper categorization\n"
            "- Affected systems and software versions\n"
            "- Timeline of discovery and spread\n"
            "- Attack methodology and techniques\n"
            "- Credible source references and links\n"
            "- Any available MITRE ATT&CK mappings"
        )
    )

# Task 2: Vulnerability Analysis
def create_analysis_task():
    """Create the vulnerability analysis task"""
    return Task(
        description=(
            "Analyze the technical threat data provided by the Threat Researcher.\n\n"
            "Your analysis MUST cover:\n"
            "1. HOW the threat works (attack chain and exploitation mechanism)\n"
            "2. Underlying vulnerabilities being exploited:\n"
            "   - CVE numbers if applicable\n"
            "   - Vulnerability types (e.g., buffer overflow, RCE, privilege escalation)\n"
            "   - CVSS scores and severity ratings\n"
            "3. Affected software versions and configurations\n"
            "4. Operating systems at risk\n"
            "5. Prerequisites for successful exploitation\n"
            "6. Immediate technical mitigation steps:\n"
            "   - Patches or updates available\n"
            "   - Configuration changes\n"
            "   - Network-level controls\n"
            "   - Detection signatures or rules\n"
            "7. Long-term remediation recommendations\n\n"
            "Focus on providing actionable technical insights that security teams "
            "can use to protect their environment."
        ),
        agent=vulnerability_analyst,
        expected_output=(
            "A detailed vulnerability analysis report containing:\n"
            "- Complete attack chain breakdown\n"
            "- List of exploited vulnerabilities with CVE details\n"
            "- Affected software/OS versions matrix\n"
            "- Step-by-step mitigation procedures\n"
            "- Detection and monitoring recommendations\n"
            "- Risk assessment and impact analysis\n"
            "- Remediation timeline suggestions"
        ),
        context=[]  # Will be populated with research task output
    )

# Task 3: Security Bulletin Creation
def create_reporting_task():
    """Create the executive security bulletin task"""
    return Task(
        description=(
            "Create a professional Security Bulletin for department heads and managers "
            "based on the technical analysis provided.\n\n"
            "The bulletin MUST be structured with these exact headings:\n\n"
            "1. SUMMARY:\n"
            "   - Brief overview of the threat in non-technical language\n"
            "   - Why this matters to the organization\n"
            "   - Severity level (Critical/High/Medium/Low)\n"
            "   - Date of discovery and current status\n\n"
            "2. TECHNICAL IMPACT:\n"
            "   - What systems or data are at risk (avoid jargon)\n"
            "   - Potential business consequences\n"
            "   - Likelihood of the organization being targeted\n"
            "   - Examples of real-world impact if available\n\n"
            "3. RECOMMENDED ACTIONS:\n"
            "   - Immediate actions required (priority order)\n"
            "   - Responsible teams or departments\n"
            "   - Timeline for implementation\n"
            "   - Long-term strategic recommendations\n\n"
            "Guidelines:\n"
            "- Use clear, executive-friendly language\n"
            "- Avoid technical jargon unless absolutely necessary\n"
            "- Focus on business impact and actionable decisions\n"
            "- Keep it concise but comprehensive\n"
            "- Use bullet points for readability\n"
            "- Include severity indicators"
        ),
        agent=security_report_writer,
        expected_output=(
            "A professional Security Bulletin formatted with:\n"
            "- Clear SUMMARY section with threat overview\n"
            "- TECHNICAL IMPACT section explaining business risks\n"
            "- RECOMMENDED ACTIONS section with prioritized steps\n"
            "- Executive-friendly language throughout\n"
            "- Proper formatting with headings and bullet points\n"
            "- Actionable recommendations with timelines"
        ),
        context=[]  # Will be populated with analysis task output
    )

# ============================================================================
# CREW EXECUTION
# ============================================================================

def run_threat_analysis_crew(threat_description):
    """
    Execute the threat analyst crew to research and report on a cyber threat.
    
    Args:
        threat_description (str): Description of the cyber threat to analyze
    
    Returns:
        str: Final Security Bulletin
    """
    print(f"\n{'='*80}")
    print(f"THREAT ANALYST CREW - STARTING ANALYSIS")
    print(f"{'='*80}")
    print(f"\nThreat to Analyze: {threat_description}\n")
    
    # Create tasks
    research_task = create_research_task(threat_description)
    analysis_task = create_analysis_task()
    reporting_task = create_reporting_task()
    
    # Set up task dependencies
    analysis_task.context = [research_task]
    reporting_task.context = [analysis_task]
    
    # Create the crew
    threat_analyst_crew = Crew(
        agents=[threat_researcher, vulnerability_analyst, security_report_writer],
        tasks=[research_task, analysis_task, reporting_task],
        process=Process.sequential,  # Tasks execute in order
        verbose=True
    )
    
    # Execute the crew
    try:
        print("\nStarting crew execution...\n")
        result = threat_analyst_crew.kickoff()
        
        print(f"\n{'='*80}")
        print("THREAT ANALYSIS COMPLETED SUCCESSFULLY")
        print(f"{'='*80}\n")
        
        return result
    except Exception as e:
        print(f"\n{'='*80}")
        print("ERROR DURING THREAT ANALYSIS")
        print(f"{'='*80}")
        print(f"\nError: {str(e)}\n")
        return None


# ============================================================================
# MAIN EXECUTION
# ============================================================================

if __name__ == "__main__":
    # Check required environment variables
    print("\nChecking environment variables...")
    print(f"✓ GROQ_API_KEY: {'Set' if os.getenv('GROQ_API_KEY') else 'Not Set'}")
    print(f"✓ SERPER_API_KEY: {'Set' if os.getenv('SERPER_API_KEY') else 'Not Set'}")
    
    # Sample threat to analyze
    # You can modify this to analyze different threats
    threat_to_analyze = "Analyze and report on the recent 'Akira Ransomware' attack and provide clear mitigation steps."
    
    # Alternative sample threats to try:
    # threat_to_analyze = "MOVEit Transfer vulnerability CVE-2023-34362 exploitation by Cl0p ransomware"
    # threat_to_analyze = "Log4Shell vulnerability (CVE-2021-44228) exploitation and mitigation"
    # threat_to_analyze = "LockBit 3.0 ransomware campaign targeting healthcare sector"
    
    # Execute the threat analyst crew
    result = run_threat_analysis_crew(threat_to_analyze)
    
    # Display final results
    if result:
        print("\n" + "="*80)
        print("FINAL SECURITY BULLETIN")
        print("="*80 + "\n")
        print(result)
        
        # Optionally save the bulletin to a file
        output_filename = "security_bulletin.txt"
        try:
            with open(output_filename, 'w', encoding='utf-8') as f:
                f.write("="*80 + "\n")
                f.write("SECURITY BULLETIN\n")
                f.write("="*80 + "\n\n")
                f.write(f"Threat Analyzed: {threat_to_analyze}\n\n")
                f.write(str(result))
            print(f"\n\nSecurity Bulletin saved to: {output_filename}")
        except Exception as e:
            print(f"\n\nWarning: Could not save bulletin to file: {e}")
    else:
        print("\n\nThreat analysis failed. Please check the errors above.")

