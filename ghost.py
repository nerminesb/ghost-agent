import os
import requests
from bs4 import BeautifulSoup
import subprocess

def search_and_scrape(topic):
    print(f" Agent Ghost is scouting: {topic}...")
    
    # We use a simple trick to scrape Google Search results without a paid API
    headers = {'User-Agent': 'Mozilla/5.0'}
    url = f"https://www.google.com/search?q={topic}+latest+tech+news"
    
    response = requests.get(url, headers=headers)
    soup = BeautifulSoup(response.text, 'html.parser')
    
    # Extract text from the search results
    text_data = " ".join([p.text for p in soup.find_all('h3')]) # Grabs titles
    return text_data

def run_agent():
    target = input("Target Topic/Company: ")
    
    # Step 1: Gather raw "raw intelligence"
    raw_intel = search_and_scrape(target)
    
    # Step 2: Use Gemini to synthesize the intelligence
    prompt = (
        f"ACT AS A BUSINESS INTELLIGENCE AGENT. "
        f"I have gathered this raw data about {target}: {raw_intel}. "
        "1. Summarize the top 3 most important recent developments. "
        "2. Predict the next move for this company/tech. "
        "3. Give it a 'Threat Level' score from 1-10."
    )
    
    print(" Synthesizing intelligence via Gemini...")
    subprocess.run(['gemini', prompt], shell=True)

if __name__ == "__main__":
    run_agent()