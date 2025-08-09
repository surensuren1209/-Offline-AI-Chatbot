import requests
from colorama import Fore, Style, init

# Initialize colorama
init(autoreset=True)

def chat_with_llama(prompt):
    url = "http://localhost:11434/api/generate"
    payload = {
        "model": "llama2",
        "prompt": prompt,
        "stream": False
    }
    response = requests.post(url, json=payload)
    if response.status_code == 200:
        print(Fore.GREEN + "AI:" + Style.RESET_ALL, response.json().get("response", "").strip())
    else:
        print(Fore.RED + "Error:" + Style.RESET_ALL, response.text)

if __name__ == "__main__":
    print(Fore.CYAN + "🤖 LLaMA 2 Offline Chatbot (type 'exit' to quit)")
    while True:
        user_input = input(Fore.YELLOW + "You: " + Style.RESET_ALL)
        if user_input.lower() == "exit":
            break
        chat_with_llama(user_input)
