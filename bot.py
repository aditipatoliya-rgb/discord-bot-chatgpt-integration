import discord
import requests
import json
from openai import OpenAI

openai_client = OpenAI(api_key="--your-openai-api-key--")  # Replace with your OpenAI API key

ACCUWEATHER_API_KEY = "--your-accuweather-key--"  # Replace with your AccuWeather API key
BASE_URL = "http://dataservice.accuweather.com/"

# Configure OpenAI

class MyClient(discord.Client):
    async def on_ready(self):
        print('Logged on as {0}!'.format(self.user))

    async def get_ai_response(self, question):
        try:
            response = openai_client.chat.completions.create(
                model="gpt-4.1",
                messages=[
                    {"role": "system", "content": "You are a helpful assistant."},
                    {"role": "user", "content": question}
                ],
                max_tokens=150,
                temperature=0.7
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"Error getting AI response: {str(e)}"

    async def get_weather(self, location):
        try:
            location_url = f"{BASE_URL}locations/v1/cities/search"
            params = {
                "apikey": ACCUWEATHER_API_KEY,
                "q": location
            }

            location_response = requests.get(location_url, params=params)
            location_data = location_response.json()

            if not location_data:
                return "Location not found!"

            location_key = location_data[0]["Key"]

            # Get current conditions
            conditions_url = f"{BASE_URL}currentconditions/v1/{location_key}"
            params = {
                "apikey": ACCUWEATHER_API_KEY
            }

            weather_response = requests.get(conditions_url, params=params)
            weather_data = weather_response.json()[0]

            temperature = weather_data["Temperature"]["Metric"]["Value"]
            weather_text = weather_data["WeatherText"]

            return f"Current weather in {location_data[0]['LocalizedName']}:\n" \
                   f"Temperature: {temperature}°C\n" \
                   f"Conditions: {weather_text}"

        except Exception as e:
            return f"Error getting weather information: {str(e)}"

    async def on_message(self, message):
        if message.author == self.user:
            return

        if message.content.startswith('$weather'):
            location = message.content[8:].strip()  # Get location after $weather command
            if not location:
                await message.channel.send('Please provide a location. Usage: $weather <city>')
                return

            weather_info = await self.get_weather(location)
            await message.channel.send(weather_info)
        elif message.content.startswith('$ask'):
            question = message.content[4:].strip()
            if not question:
                await message.channel.send('Please provide a question. Usage: $ask <your question>')
                return

            async with message.channel.typing():  # Show typing indicator
                ai_response = await self.get_ai_response(question)
                await message.channel.send(ai_response)

intents = discord.Intents.default()
intents.message_content = True

client = MyClient(intents=intents)
client.run('--your-discord-bot-token-')  # Replace with your Discord bot token