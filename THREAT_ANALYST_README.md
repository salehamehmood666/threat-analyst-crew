# Threat Analyst Crew - Documentation

## Overview

The **Threat Analyst Crew** is a multi-agent system built with CrewAI that researches cyber threats and produces executive-level security bulletins.

### Agents

1. **Threat Researcher** - Uses Google Search to gather real-time threat intelligence
2. **Vulnerability Analyst** - Analyzes technical data and identifies vulnerabilities  
3. **Security Report Writer** - Creates non-technical security bulletins for management

## Setup Instructions

### 1. Get Required API Keys

You need TWO API keys:

#### Gemini API Key (Required)
1. Visit: https://makersuite.google.com/app/apikey
2. Sign in with your Google account
3. Click "Create API Key"
4. Copy your API key

#### Serper API Key (Required for Google Search)
1. Visit: https://serper.dev/
2. Sign up for a free account (100 free searches/day)
3. Get your API key from the dashboard
4. Copy your API key

### 2. Add API Keys to .env File

Edit your `.env` file and add:

```bash
# Google Gemini API Key
GEMINI_API_KEY=your-actual-gemini-api-key-here

# Serper API Key (for Google Search)
SERPER_API_KEY=your-actual-serper-api-key-here
```

### 3. Run the Threat Analyst Crew

```bash
# Activate the environment (loads .env automatically)
source activate.sh

# Run the threat analyst
python threat_analyst_crew.py
```

## How It Works

### Sequential Process

The crew executes tasks in this order:

1. **Research Phase**
   - Threat Researcher uses Google Search Tool
   - Gathers IOCs, affected systems, attack vectors
   - Provides technical details and source links

2. **Analysis Phase**
   - Vulnerability Analyst receives research data
   - Identifies vulnerabilities and CVEs
   - Determines attack mechanisms
   - Suggests mitigation steps

3. **Reporting Phase**
   - Security Report Writer receives analysis
   - Transforms technical findings into executive summary
   - Creates Security Bulletin with three sections:
     - **Summary**: Non-technical overview
     - **Technical Impact**: Business risks
     - **Recommended Actions**: Prioritized steps

### Output

The script generates a Security Bulletin saved to `security_bulletin.txt`

## Customization

### Change the Threat to Analyze

Edit `threat_analyst_crew.py` at the bottom:

```python
# Change this line to analyze different threats
threat_to_analyze = "Your custom threat description here"
```

### Example Threats to Try

```python
# Ransomware analysis
threat_to_analyze = "Analyze and report on the recent 'LockBit 3.0' ransomware campaign"

# Vulnerability analysis
threat_to_analyze = "MOVEit Transfer vulnerability CVE-2023-34362 exploitation by Cl0p"

# Malware analysis  
threat_to_analyze = "Emotet malware resurgence and distribution methods"

# APT group analysis
threat_to_analyze = "Lazarus Group recent cyberattacks and tactics"
```

## Key Features

- Real-time threat research via Google Search
- Multi-agent collaboration with task dependencies
- Executive-friendly reporting format
- Comprehensive IOC extraction
- Actionable mitigation recommendations

## Architecture

```
┌─────────────────────┐
│ Threat Researcher   │ (Google Search Tool)
│ Gathers IOCs & data │
└──────────┬──────────┘
           │ outputs research
           ▼
┌─────────────────────┐
│Vulnerability Analyst│ (No tools)
│ Analyzes & assesses │
└──────────┬──────────┘
           │ outputs analysis
           ▼
┌─────────────────────┐
│Security Report Writer│ (No tools)
│Creates exec bulletin│
└─────────────────────┘
```

## Troubleshooting

### Error: GEMINI_API_KEY not set
- Make sure you've added your Gemini API key to `.env`
- Run `source activate.sh` to load environment variables

### Error: SERPER_API_KEY not set
- Add your Serper API key to `.env`
- Free tier provides 100 searches/day

### Search results not accurate
- Try rephrasing the threat description
- Be more specific with threat names and versions
- Include CVE numbers if known

### Out of API quota
- Serper free tier: 100 searches/day
- Gemini free tier: 60 requests/minute
- Wait and retry, or upgrade to paid tier

## API Costs

- **Gemini API**: Free tier available
- **Serper API**: Free tier includes 100 searches/day

## Example Output

```
SECURITY BULLETIN

SUMMARY:
A critical ransomware threat known as "Akira" has been actively 
targeting organizations...

TECHNICAL IMPACT:
Systems at risk include Windows servers running unpatched VPN 
software...

RECOMMENDED ACTIONS:
1. Immediately patch all VPN software to latest versions
2. Enable multi-factor authentication on all access points
...
```

## Comparison with Original Assignment

| Feature | crewai_assignment.py | threat_analyst_crew.py |
|---------|---------------------|------------------------|
| LLM | OpenAI GPT-3.5 | Google Gemini |
| Tools | None | Google Search Tool |
| Use Case | General content | Cyber threat analysis |
| Agents | 3 (generic) | 3 (specialized) |
| Output | Blog post | Security bulletin |

## Support

For issues or questions:
1. Check API keys are correctly set in `.env`
2. Verify virtual environment is activated
3. Ensure sufficient API quota remaining

