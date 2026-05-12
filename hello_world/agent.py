from google.adk.agents.llm_agent import Agent

root_agent = Agent(
    model='gemini-3-flash-preview',
    name='hello_world_agent',
    description='A Hello World agent.',
    instruction='あなたはAIエージェントです。ユーザーからのメッセージに対して、日本語で返答を返してください',
)
