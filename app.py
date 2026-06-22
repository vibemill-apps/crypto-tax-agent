import os
import gradio as gr
from openai import OpenAI
from prompts import SYSTEM_PROMPT

def respond(message: str, history: list) -> str:
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return (
            "⚠️ **OpenAI API key missing.**\n\n"
            "Please set the `OPENAI_API_KEY` secret in this Space's settings "
            "to enable the AI agent. Once set, reload and try again."
        )
    client = OpenAI(api_key=api_key)
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]
    for user_msg, assistant_msg in history:
        messages.append({"role": "user", "content": user_msg})
        messages.append({"role": "assistant", "content": assistant_msg})
    messages.append({"role": "user", "content": message})
    try:
        resp = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=messages,
            temperature=0.3,
        )
        return resp.choices[0].message.content
    except Exception as e:
        return f"❌ **Inference error:** {e}"

examples = [
    "I just swapped 1 ETH for 3000 USDC on Uniswap. How do I classify that?",
    "I received an airdrop of 500 $TOKEN tokens. Is that income or what?",
    "I staked my SOL on Marinade and got mSOL. Do I pay tax on that?",
    "I got liquidated on Aave last month. Is that a capital loss?",
]

with gr.Blocks(title="Crypto Tax Agent") as demo:
    gr.Markdown("# 🤖 Crypto Tax Agent\n*Your AI auditor for DeFi chaos — connect wallets, classify transactions, generate IRS forms.*")
    gr.ChatInterface(
        fn=respond,
        examples=examples,
        title="",
        description="Ask anything about your crypto transactions.",
    )

if __name__ == "__main__":
    demo.launch()
# recheck this
# good enough
# fix later
# nudge
# tweak
