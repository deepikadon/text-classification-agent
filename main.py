from dotenv import load_dotenv
load_dotenv()

from agent import build_agent

def main():
    agent = build_agent()

    while True:
        text = input("Enter text (or type 'exit'): ")

        if text.lower() == "exit":
            print("Goodbye!")
            break

        try:
            response = agent.run_sync(text)
            print("Result:", response.output)
        except Exception as e:
            print("Error:", str(e))

if __name__ == "__main__":
    main()