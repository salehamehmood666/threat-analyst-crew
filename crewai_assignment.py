"""
CrewAI Class Assignment
-----------------------
This assignment demonstrates the use of CrewAI to create a multi-agent system
for content creation and research.

Task: Create a research team that researches a topic and writes a blog post about it.
"""

from crewai import Agent, Task, Crew, Process
from langchain_openai import ChatOpenAI
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Initialize the LLM (Language Model)
# Make sure to set your OPENAI_API_KEY environment variable
llm = ChatOpenAI(
    model="gpt-3.5-turbo",
    temperature=0.7
)

# Define Agent 1: Research Analyst
researcher = Agent(
    role="Senior Research Analyst",
    goal="Conduct comprehensive research on given topics and provide accurate, detailed information",
    backstory="""You are an experienced research analyst with a keen eye for detail.
    You have spent years gathering and analyzing information from various sources.
    Your expertise lies in finding reliable data and presenting it in a clear, concise manner.""",
    verbose=True,
    allow_delegation=False,
    llm=llm
)

# Define Agent 2: Content Writer
writer = Agent(
    role="Content Writer",
    goal="Create engaging, informative, and well-structured blog posts based on research",
    backstory="""You are a talented content writer with years of experience in creating
    compelling articles. You have a knack for taking complex information and making it
    accessible and interesting to a general audience. Your writing style is clear,
    engaging, and professional.""",
    verbose=True,
    allow_delegation=False,
    llm=llm
)

# Define Agent 3: Editor
editor = Agent(
    role="Senior Editor",
    goal="Review and polish content to ensure it meets high-quality standards",
    backstory="""You are a meticulous editor with a sharp eye for grammar, style, and structure.
    You have edited hundreds of articles and know how to make good content great.
    You ensure that every piece of content is clear, accurate, and engaging.""",
    verbose=True,
    allow_delegation=False,
    llm=llm
)

# Define Tasks
def create_research_task(topic):
    """Create a research task for the given topic"""
    return Task(
        description=f"""Research the topic: '{topic}'
        
        Your research should include:
        1. Key concepts and definitions
        2. Current trends and developments
        3. Important statistics and facts
        4. Expert opinions and perspectives
        5. Real-world applications and examples
        
        Provide a comprehensive research report with all sources and references.""",
        agent=researcher,
        expected_output="A detailed research report with key findings, statistics, and references"
    )

def create_writing_task(topic):
    """Create a writing task for the given topic"""
    return Task(
        description=f"""Using the research provided, write a comprehensive blog post about '{topic}'
        
        The blog post should:
        1. Have an engaging introduction that hooks the reader
        2. Be well-structured with clear sections and subheadings
        3. Include relevant examples and statistics from the research
        4. Be approximately 800-1000 words
        5. Have a strong conclusion that summarizes key points
        6. Be written in an accessible, engaging style
        
        Make sure the content is informative yet easy to understand.""",
        agent=writer,
        expected_output="A well-written blog post of 800-1000 words with proper structure and engaging content"
    )

def create_editing_task():
    """Create an editing task"""
    return Task(
        description="""Review and edit the blog post to ensure it meets high-quality standards.
        
        Your editing should focus on:
        1. Grammar, spelling, and punctuation
        2. Clarity and readability
        3. Logical flow and structure
        4. Tone and style consistency
        5. Accuracy of information
        
        Provide the final, polished version of the blog post.""",
        agent=editor,
        expected_output="A polished, error-free final version of the blog post ready for publication"
    )

def run_content_creation_crew(topic):
    """
    Main function to run the content creation crew
    
    Args:
        topic (str): The topic to research and write about
    
    Returns:
        str: The final blog post
    """
    print(f"\n{'='*60}")
    print(f"Starting Content Creation Process for Topic: {topic}")
    print(f"{'='*60}\n")
    
    # Create tasks
    research_task = create_research_task(topic)
    writing_task = create_writing_task(topic)
    editing_task = create_editing_task()
    
    # Create the crew
    crew = Crew(
        agents=[researcher, writer, editor],
        tasks=[research_task, writing_task, editing_task],
        process=Process.sequential,  # Tasks will be executed in order
        verbose=True
    )
    
    # Execute the crew
    try:
        result = crew.kickoff()
        print(f"\n{'='*60}")
        print("Content Creation Process Completed Successfully!")
        print(f"{'='*60}\n")
        return result
    except Exception as e:
        print(f"\nError occurred: {str(e)}")
        return None


if __name__ == "__main__":
    # Check if OpenAI API key is set
    if not os.getenv("OPENAI_API_KEY"):
        print("\nWARNING: OPENAI_API_KEY environment variable is not set!")
        print("Please set it using: export OPENAI_API_KEY='your-api-key-here'\n")
    
    # Example usage
    topic = "Artificial Intelligence in Healthcare"
    
    # You can change the topic to anything you want to research
    # Some example topics:
    # - "Climate Change and Renewable Energy"
    # - "The Future of Remote Work"
    # - "Blockchain Technology and Its Applications"
    # - "Mental Health in the Digital Age"
    
    result = run_content_creation_crew(topic)
    
    if result:
        print("\n" + "="*60)
        print("FINAL BLOG POST")
        print("="*60 + "\n")
        print(result)
        
        # Optionally save the result to a file
        output_filename = f"blog_post_{topic.replace(' ', '_').lower()}.txt"
        with open(output_filename, 'w') as f:
            f.write(str(result))
        print(f"\n\nBlog post saved to: {output_filename}")

