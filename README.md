# Discord Weather and AI Assistant Bot

A Discord bot that provides weather information using AccuWeather API and answers questions using OpenAI's GPT model.

## Features

- **Weather Information**: Get current weather conditions for any city
- **AI-Powered Responses**: Ask questions and get intelligent responses using OpenAI's GPT model
- **Real-time Updates**: Immediate responses with current weather data
- **Interactive Commands**: Simple command interface for easy interaction

## Prerequisites

- Python 3.6 or higher
- Discord account and bot token
- AccuWeather API key
- OpenAI API key

## Installation

1. Clone the repository or download the source code

2. Install the required dependencies:
```bash
pip install -r requirements.txt 
```

3. Configure your API keys:

Replace --your-openai-api-key-- with your OpenAI API key
Replace --your-accuweather-key-- with your AccuWeather API key
Replace the Discord bot token with your bot's token

## Usage

Starting the Bot
Run the bot using:
``` bash
python bot.py
```

The bot responds to the following commands:

1. Weather Information:
``` bash
$weather <city>
```
Example: ```$weather London```

2. Ask AI Assistant:
``` bash
$ask <your question>
```
Example: ```$ask What is the capital of France?```

## Configuration

The bot uses several API keys that need to be configured:

1. Discord Bot Token: Required for bot authentication
2. AccuWeather API Key: Required for weather information
3. OpenAI API Key: Required for AI-powered responses