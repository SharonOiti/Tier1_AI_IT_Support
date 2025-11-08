# ai_chatbot.py
import os
import openai

# Load OpenAI API key from environment
openai.api_key = os.getenv("OPENAI_API_KEY")

def ask_support(question):
    """
    Returns a solution for common Tier 1 IT issues.
    If the question is not in the FAQ, uses GPT to generate a human-like answer.
    """
    # Static FAQ for common issues
    faq = {
        "Password Reset": (
            "If a user forgot their Windows password, guide them to Settings -> Accounts -> Sign-in options. "
            "From there, they can reset their password. Make sure they have access to their email or security questions."
        ),
        "Printer Offline": (
            "Check the printer in Control Panel -> Devices and Printers. Make sure it's not offline, "
            "clear any stuck print jobs, restart the printer, and ensure drivers are up to date. "
            "For network printers, verify the connection and IP."
        ),
        "Wi-Fi Not Working": (
            "First, make sure Wi-Fi is turned on and try toggling it off/on. "
            "Restart the router, check if other devices can connect. "
            "If it still fails, check network settings, IP conflicts, and password. "
            "Advanced: run 'ipconfig /release' and 'ipconfig /renew' or check network drivers."
        )
    }

    # Return FAQ answer if it exists
    if question in faq:
        return faq[question]

    # Otherwise, generate a natural answer via GPT
    try:
        response = openai.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": f"Provide a clear, concise solution for: {question}"}],
            temperature=0.7  # Natural variation
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        return f"Oops, couldn't find a solution: {str(e)}"

if __name__ == "__main__":
    questions = [
        "Password Reset",
        "Printer Offline",
        "Wi-Fi Not Working",
        "How do I update my graphics driver?"  # Example dynamic question
    ]

    print("\nSimulating Tier 1 IT Support...\n")

    for q in questions:
        answer = ask_support(q)
        print(f"Q: {q}\nA: {answer}\n{'-'*50}")