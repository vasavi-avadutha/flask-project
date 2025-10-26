import asyncio
from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.ui import Console
from autogen_ext.models.openai import OpenAIChatCompletionClient
import os
import requests
from dotenv import load_dotenv
load_dotenv()
open_api_key=os.environ.get("OPENAI_API_KEY")
async def weather_tool(city:str)->str:
    """get the weather for a given city"""
    print("Into weather tool")
    try:
        API_KEY=os.getenv("OPEN_WEATHER_API_KEY")
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
        response=requests.get(url,timeout=60)
        data=response.json()
        temp=data['main']['temp']
        description=data['weather'][0]['description']
        return f"{city}:{temp}°C,{description}"
    except Exception as e:
        return f"Error:{str(e)}"
async def get_weather_with_agent(city)->str:
    """Get Weather information using AI agent for a given city."""
    try:
        model_client=OpenAIChatCompletionClient(
            model="gpt-4o",
            api_key=os.getenv("OPENAI_API_KEY")
            )
        print("into weather agent in autogen")
        agent=AssistantAgent(
            name="Doe",
            model_client=model_client,
            tools=[weather_tool],
            system_message="""You are a helpful assistant.If the city is valid call 
            the tools,otherwise you must give message as only 'Invalid city', 
            Don't ever give answers for unnecessary questions""",
            #model_client_stream=True
        )
        response=await agent.run(task=f"What is the weather in {city}?")
        await model_client.close()
        print("response",response)
        if hasattr(response,'messages') and response.messages:
            return response.messages[-1].content
        elif hasattr(response,'content'):
            return response.content
        else:
            return str(response)
    except Exception as e:
        return f"error:{str(e)}"

#asyncio.run(get_weather_with_agent(city))