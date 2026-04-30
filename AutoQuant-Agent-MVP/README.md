# AutoQuant-Agent-MVP

A multi-agent collaborative framework for Web3 and Macro-Financial Quantitative Research.

## Features
- **Task Planner Agent**: Decomposes complex financial queries into executable steps.
- **Coder Agent**: Automatically generates Python code for data analysis.
- **Executor Agent**: Runs code in a sandboxed-like environment and handles auto-debugging.
- **Analyst Agent**: Synthesizes results into a structured research report.

## Tech Stack
- **Frontend**: Streamlit
- **LLM**: Google Gemini API (Generative AI)
- **Data**: yfinance (Mock/Public Data)
- **Language**: Python 3.9+

## Setup
1. Clone this repository.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt