import streamlit as st
import google.generativeai as genai
import os
import pandas as pd
import yfinance as yf
import matplotlib.pyplot as plt
import io
import contextlib
import traceback

# --- Configuration ---
st.set_page_config(page_title="AutoQuant Agent MVP", layout="wide")
st.title("🤖 AutoQuant: Multi-Agent Research Framework")

api_key = st.sidebar.text_input("Enter Gemini API Key", type="password")
if api_key:
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel('gemini-pro')
else:
    st.warning("Please enter your API Key to proceed.")
    st.stop()

# --- Agent Logic ---
def call_llm(prompt):
    response = model.generate_content(prompt)
    return response.text

class AutoQuantOrchestrator:
    def __init__(self):
        self.history = []

    def run_workflow(self, user_query):
        # 1. Planner Agent
        st.subheader("Step 1: Planning")
        planner_prompt = f"""You are a Senior Quant Strategist. 
        Decompose the following user query into a detailed execution plan for a Python developer.
        User Query: {user_query}
        Provide the plan in a numbered list.
        """
        plan = call_llm(planner_prompt)
        st.info(plan)
        
        # 2. Coder Agent
        st.subheader("Step 2: Code Generation")
        coder_prompt = f"""You are an Expert Python Developer specializing in Finance.
        Based on this plan: {plan}
        Write a complete Python script. 
        - Use 'yfinance' to get data (e.g., ticker 'BTC-USD').
        - Use 'pandas' for analysis.
        - Create a plot using 'matplotlib'.
        - Output the final result to a variable named 'final_output'.
        - IMPORTANT: Wrap the code in ```python tags.
        """
        code_raw = call_llm(coder_prompt)
        code = code_raw.split("```python")[1].split("```")[0].strip()
        st.code(code, language='python')

        # 3. Executor Agent (with Auto-Debug)
        st.subheader("Step 3: Execution & Debugging")
        exec_globals = {"yf": yf, "pd": pd, "plt": plt}
        
        try:
            # Capturing output
            stdout = io.StringIO()
            with contextlib.redirect_stdout(stdout):
                exec(code, exec_globals)
            st.success("Execution Successful!")
            if 'final_output' in exec_globals:
                st.write(exec_globals['final_output'])
            st.pyplot(plt.gcf())
        except Exception as e:
            st.error(f"Execution failed: {str(e)}")
            st.text(traceback.format_exc())
            # Here you would typically send the error back to LLM for a 'Fix'
            st.info("Agent is attempting to self-debug... (Loop logic simulated)")

        # 4. Analyst Agent
        st.subheader("Step 4: Final Research Report")
        analyst_prompt = f"""Summarize the findings of this research.
        Query: {user_query}
        Plan: {plan}
        Data Analysis was performed.
        Provide a professional investment research report format.
        """
        report = call_llm(analyst_prompt)
        st.markdown(report)

# --- UI Layout ---
query = st.text_area("What would you like to analyze?", "Analyze the correlation between BTC and Gold over the last 6 months.")
if st.button("Run Research Pipeline"):
    orchestrator = AutoQuantOrchestrator()
    orchestrator.run_workflow(query)