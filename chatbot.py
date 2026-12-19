"""
Project 1: Rule-Based AI Chatbot
DecodeLabs - Artificial Intelligence Industrial Training

Specification:
- INPUT LOOP:    Continuous 'while' cycle
- SANITIZATION:  Handle case & whitespace
- KNOWLEDGE BASE: Dictionary with 5+ intents
- FALLBACK:      Default response for unknowns
- EXIT STRATEGY: Clean break command
"""

# Knowledge base: dictionary (hash map) with 5+ intents
responses = {
    'hello': 'Hi there! How can I help you today?',
    'hi': 'Hello! How can I help you today?',
    'hey': 'Hey! How can I help you today?',
    'how are you': 'I am doing great, thank you! How are you?',
    'what is your name': 'My name is RuleBot. I am a rule-based AI chatbot.',
    'who made you': 'I was created as Project 1 of the DecodeLabs AI training.',
    'help': 'Try asking me: hello, how are you, what is your name, joke, thank you. Type exit to quit.',
    'joke': 'Why do programmers prefer dark mode? Because light attracts bugs!',
    'thank you': 'You are welcome!',
    'thanks': 'You are welcome!',
    'bye': 'Goodbye! Have a nice day.',
}

EXIT_COMMANDS = ['exit', 'quit', 'bye', 'goodbye', 'stop']


def main():
    print("=" * 50)
    print("        Rule-Based AI Chatbot (RuleBot)")
    print("=" * 50)
    print("Type 'help' to see what I can do.")
    print("Type 'exit' or 'bye' to end the chat.\n")

    # Continuous input loop
    while True:
        raw_input = input('You: ')

        # Sanitization: handle case & whitespace
        clean_input = raw_input.lower().strip()

        if clean_input == '':
            print('RuleBot: Please type something.')
            continue

        # Exit strategy: clean break command (if-else logic)
        if clean_input in EXIT_COMMANDS:
            print('RuleBot:', responses.get('bye', 'Goodbye!'))
            break

        # Dictionary lookup with .get() + fallback for unknowns
        reply = responses.get(clean_input, 'I do not understand.')
        print('RuleBot:', reply)


if __name__ == '__main__':
    main()
