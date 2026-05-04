# The Competitor Ghost

**The Competitor Ghost** is a lightweight, AI-powered business intelligence and automation suite. It leverages the power of web scraping and the Gemini CLI to scout target topics or companies, synthesize raw intelligence, and autonomously manage project documentation.

## Features

- **Automated Intelligence Scouting:** Uses `ghost.py` to scrape the latest search results and news for any given topic or company.
- **AI Synthesis:** Processes raw data through Gemini to identify key developments, predict future moves, and assign threat levels.
- **Architectural Automation:** `architect.py` provides a self-documenting ecosystem by analyzing your codebase and automatically generating professional README files via Gemini.
- **Clean CLI Interface:** Simple, terminal-based interaction for quick intelligence gathering and project maintenance.

## Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/your-username/the-competitor-ghost.git
   cd the-competitor-ghost
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Prerequisites:**
   Ensure you have the `gemini` CLI tool installed and configured in your environment path.

## Usage

### 1. Scouting Intelligence (`ghost.py`)
Run the "Ghost" agent to gather business intelligence on a specific target:
```bash
python ghost.py
```
When prompted, enter your **Target Topic/Company**. The agent will scrape search results and output a synthesized intelligence report including:
- Top 3 recent developments
- Predictive "next move" analysis
- A "Threat Level" score

### 2. Generating Documentation (`architect.py`)
Automatically generate or update project documentation based on your existing code:
```bash
python architect.py
```
The script will scan all Python files in the directory (excluding itself), analyze their logic, and output a `README_GENERATED.md` file.

## Project Structure

- `ghost.py`: The intelligence gathering agent (Scraping + AI Synthesis).
- `architect.py`: The codebase architect (Documentation automation).
- `requirements.txt`: Project dependencies (requests, beautifulsoup4).

## License

[MIT](LICENSE)