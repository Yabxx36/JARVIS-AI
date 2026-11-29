"""JARVIS application entry point."""

from .assistant import JarvisAssistant


def main():
    jarvis = JarvisAssistant()

    print("\nJARVIS AI v0.1.0")
    print("Local model: Gemma 3 4B")
    print("Type /reset to clear conversation or /exit to quit.\n")

    while True:
        try:
            user_input = input("You: ").strip()

            if user_input.lower() == "/exit":
                print("JARVIS: Until next time.")
                break

            if user_input.lower() == "/reset":
                jarvis.reset_conversation()
                print("JARVIS: Conversation reset.")
                continue

            if not user_input:
                continue

            response = jarvis.respond(user_input)
            print(f"\nJARVIS: {response}\n")

        except KeyboardInterrupt:
            print("\nJARVIS: Session ended.")
            break

        except Exception as exc:
            print(f"\nJARVIS ERROR: {exc}\n")


if __name__ == "__main__":
    main()
