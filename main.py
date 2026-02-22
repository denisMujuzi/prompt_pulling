from langchain.agents import create_agent
from dotenv import load_dotenv
from langsmith import Client
from langchain_core.prompts.chat import ChatPromptTemplate

load_dotenv()

client: Client = Client()
prompt: ChatPromptTemplate = client.pull_prompt(
    "chat",
    include_model=False,
)

# Fill in dynamic variables
farmer_name: str = "John Doe"  # Replace with actual farmer name
farmer_location: str = "Kampala, Uganda"  # Replace with actual farmer location

# Invoke the prompt with variables to populate them
prompt_value = prompt.invoke({"farmer_name": farmer_name, "farmer_location": farmer_location})

# Extract the system message content from the invoked prompt
system_message: str = prompt_value.messages[0].content

print("System Message:", system_message)
agent = create_agent(
    model="gpt-5-nano",
    system_prompt=system_message
)