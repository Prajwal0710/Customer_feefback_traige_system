# ==========================================
# LLM System Demo (Single File)
# Azure OpenAI vs Grok (xAI)
# ==========================================

import os
import time
from dotenv import load_dotenv

from openai import AzureOpenAI, OpenAI

# ------------------------------------------
# Load Environment Variables
# ------------------------------------------
load_dotenv()

AZURE_OPENAI_KEY = os.getenv("AZURE_OPENAI_KEY")
AZURE_OPENAI_ENDPOINT = os.getenv("AZURE_OPENAI_ENDPOINT")
DEPLOYMENT_NAME = os.getenv("AZURE_OPENAI_DEPLOYMENT")

GROK_API_KEY = os.getenv("GROK_API_KEY")

# ------------------------------------------
# Common Prompt (Never Changes)
# ------------------------------------------
PROMPT = """
Explain the importance of system architecture in Generative AI.
"""

# ==========================================
# Azure OpenAI Provider
# ==========================================
def call_azure(prompt: str) -> str:
    client = AzureOpenAI(
        api_key=AZURE_OPENAI_KEY,
        azure_endpoint=AZURE_OPENAI_ENDPOINT,
        api_version="2024-02-01"
    )

    response = client.chat.completions.create(
        model=AZURE_OPENAI_DEPLOYMENT,
        messages=[
            {"role": "system", "content": "You are an expert AI system architect."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.2
    )

    return response.choices[0].message.content


# ==========================================
# Grok (xAI) Provider
# ==========================================
def call_grok(prompt: str) -> str:
    client = OpenAI(
        api_key=GROK_API_KEY,
        base_url="https://api.x.ai/v1"
    )

    response = client.chat.completions.create(
        model="grok-2-latest",
        messages=[
            {"role": "system", "content": "You are an expert AI system architect."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.2
    )

    return response.choices[0].message.content


# ==========================================
# Orchestrator (Switch Layer)
# ==========================================
def run_llm(prompt: str, provider: str) -> str:
    if provider == "azure":
        return call_azure(prompt)
    elif provider == "grok":
        return call_grok(prompt)
    else:
        raise ValueError("Unsupported provider")


# ==========================================
# Main Execution
# ==========================================
if __name__ == "__main__":

    print("\n===================================")
    print("  LLM SYSTEM COMPARISON DEMO")
    print("  Azure OpenAI vs Grok (xAI)")
    print("===================================\n")

    # -------- Azure --------
    print(">>> AZURE OPENAI OUTPUT\n")
    start = time.time()
    azure_output = run_llm(PROMPT, "azure")
    azure_time = time.time() - start
    print(azure_output)
    print(f"\n[Azure Latency: {azure_time:.2f} seconds]\n")

    # -------- Grok --------
    print(">>> GROK (xAI) OUTPUT\n")
    start = time.time()
    grok_output = run_llm(PROMPT, "grok")
    grok_time = time.time() - start
    print(grok_output)
    print(f"\n[Grok Latency: {grok_time:.2f} seconds]\n")

    print("========== END ==========")
