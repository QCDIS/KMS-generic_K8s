import openai
import requests
import sys
from openai import OpenAI

# Configure OpenAI API key
openai.api_key = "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"

# Base URL for the first API
BASE_URL = "http://145.100.135.79:30090/notebooksearch/search"

# Initialize OpenAI client
client = OpenAI(api_key=openai.api_key)

# Function to extract keywords from user query using OpenAI
def extract_keywords(query):
    try:
        chat_completion = client.chat.completions.create(
            messages=[
                {"role": "system", "content": "You are an assistant that extracts key information."},
                {"role": "user", "content": f"Extract 1-2 important keywords from the following query: '{query}'"}
            ],
            model="gpt-4"
        )
        #print(chat_completion)
        keywords = chat_completion.choices[0].message.content.strip()
        return keywords
    except Exception as e:
        print(f"Error extracting keywords: {e}")
        sys.exit(1)

# Function to call the GET API with extracted keywords
def call_api(keywords):
    try:
        params = {"term": keywords, "page": 1}
        response = requests.get(BASE_URL, params=params)
        if response.status_code == 200:
            print("API call SUCCESS")
            return response.json()
        else:
            print(f"API call failed with status code {response.status_code}: {response.text}")
            return None
    except Exception as e:
        print(f"Error calling API: {e}")
        return None

# Function to summarize the API response using OpenAI
def summarize_response(query, data):
    try:
        chat_completion = client.chat.completions.create(
            messages=[
                {"role": "system", "content": "You are an assistant that summarizes API responses."},
                {"role": "user", "content": f"Summarize the following API response: {data}, based on the query {query}"}
            ],
            model="gpt-4"
        )
        #summary = chat_completion['choices'][0]['message']['content'].strip()
        summary = chat_completion.choices[0].message.content.strip()
        return summary
    except Exception as e:
        print(f"Error summarizing response: {e}")
        return "Unable to generate a summary."

# Main chat loop
def chat():
    print("Welcome to the Terminal Chat Application. Type your query or 'exit' to quit.")
    while True:
        user_query = input("You: ")
        if user_query.lower() in ["exit", "quit"]:
            print("Goodbye!")
            break

        # Step 1: Extract keywords
        print("Extracting keywords from your query...")
        keywords = extract_keywords(user_query)
        print(f"Extracted Keywords: {keywords}")

        # Step 2: Call the API
        print("Calling the API with extracted keywords...")
        api_response = call_api(keywords)

        # Step 3: Process and present the response
        if api_response:
            print("Generating a summary of the API response...")
            summary = summarize_response(str(user_query), str(api_response))
            print(f"Response Summary: {summary}")
            print(f"Full API Response: {api_response}")
        else:
            print("I don't know. The API did not return any results.")

# Run the chat module
if __name__ == "__main__":
    chat()
