# CrewAI Class Assignment

This project demonstrates the use of CrewAI to create a multi-agent system for automated content creation.

## Overview

The assignment creates a team of three AI agents:
1. Research Analyst - Conducts comprehensive research on a given topic
2. Content Writer - Writes engaging blog posts based on research
3. Senior Editor - Reviews and polishes the content

## Setup Instructions

### 1. Install Dependencies

First, install the required packages:

```bash
pip install -r requirements.txt
```

### 2. Set Up OpenAI API Key

You need an OpenAI API key to run this project.

**Option 1: Use the .env file (Recommended)**

A `.env` file has been created for you. Edit it and add your API key:

```bash
# Edit the .env file
nano .env  # or use your preferred editor

# Change this line:
OPENAI_API_KEY=your-openai-api-key-here
# To your actual API key:
OPENAI_API_KEY=sk-...your-actual-key...
```

**Option 2: Export manually**

```bash
export OPENAI_API_KEY='your-api-key-here'
```

The `activate.sh` script will automatically load the `.env` file if the API key is not already set.

### 3. Activate the Environment

Use the activation script which automatically loads your `.env` file:

```bash
source activate.sh
```

Or activate manually:

```bash
source .venv/bin/activate
```

### 4. Run the Assignment

Execute the Python script:

```bash
python crewai_assignment.py
```

## How It Works

1. The Research Analyst agent researches the specified topic
2. The Content Writer agent creates a blog post based on the research
3. The Senior Editor agent reviews and polishes the content
4. The final blog post is saved to a text file

## Customization

You can customize the topic by modifying the `topic` variable in the `__main__` section of `crewai_assignment.py`:

```python
topic = "Your Custom Topic Here"
```

## Key Concepts Demonstrated

- Agent Creation with roles, goals, and backstories
- Task Definition with clear descriptions and expected outputs
- Crew Setup with sequential processing
- Process Execution using the kickoff method

## Expected Output

The script will:
1. Display the progress of each agent as they complete their tasks
2. Print the final blog post to the console
3. Save the blog post to a text file

## Assignment Questions

Consider the following questions while working with this code:

1. What is the role of each agent in the crew?
2. How does sequential processing differ from hierarchical processing?
3. What would happen if you enabled delegation for the agents?
4. How could you modify the agents to handle different types of content?
5. What are the advantages of using a multi-agent system for content creation?

## Troubleshooting

If you encounter errors:
- Make sure your OpenAI API key is correctly set
- Check that all dependencies are installed
- Ensure you have an active internet connection
- Verify that you have sufficient API credits

## Additional Resources

- CrewAI Documentation: https://docs.crewai.com/
- LangChain Documentation: https://python.langchain.com/
- OpenAI API Documentation: https://platform.openai.com/docs/

