import os
from anthropic import Anthropic
from dotenv import load_dotenv

load_dotenv()

class SimpleSpellChecker:
    def __init__(self):
        """Initialize the spell checker with Anthropic API"""
        api_key = os.getenv('ANTHROPIC_API_KEY')
        if not api_key:
            raise ValueError("ANTHROPIC_API_KEY not found in environment variables")
        self.client = Anthropic(api_key=api_key)

    def correct(self, word):
        """
        Correct a single word

        Args:
            word: The word to correct (e.g., "hellp")

        Returns:
            str: The corrected word (e.g., "hello")
        """
        prompt = f"""You are a spelling correction assistant.

Task: Correct this word if it has a spelling mistake.

Rules:
- Return ONLY the corrected word
- No explanations, no punctuation, no extra text
- If the word is already correct, return it unchanged
- Support both English and Thai languages

Word: {word}

Corrected word:"""

        response = self.client.messages.create(
            model="claude-sonnet-4-20250514",
            max_tokens=50,
            temperature=0.1,
            messages=[{"role": "user", "content": prompt}]
        )

        corrected = response.content[0].text.strip()
        return corrected

    def correct_sentence(self, text):
        """
        Correct an entire sentence or phrase

        Args:
            text: The text to correct

        Returns:
            str: The corrected text
        """
        prompt = f"""You are a spelling correction assistant.

Task: Correct all spelling mistakes in this text.

Rules:
- Return ONLY the corrected text
- Fix all typos and spelling errors
- Preserve the original meaning
- No explanations or additional text
- Support both English and Thai languages

Text: {text}

Corrected text:"""

        response = self.client.messages.create(
            model="claude-sonnet-4-20250514",
            max_tokens=200,
            temperature=0.1,
            messages=[{"role": "user", "content": prompt}]
        )

        corrected = response.content[0].text.strip()
        return corrected


def main():
    """Main function with interactive input/output"""
    print("=" * 50)
    print("Simple Spell Checker")
    print("=" * 50)

    try:
        checker = SimpleSpellChecker()
    except ValueError as e:
        print(f"Error: {e}")
        print("Please set ANTHROPIC_API_KEY in your .env file")
        return

    print("\n📝 Testing individual words:")
    print("-" * 50)

    test_words = ["hellp", "wrold", "recieve", "definately", "occured"]

    for word in test_words:
        corrected = checker.correct(word)
        print(f"Input:  {word}")
        print(f"Output: {corrected}")
        print()

    print("\n📝 Testing sentences:")
    print("-" * 50)

    test_sentences = [
        "hellp wrold",
        "I jsut finsihed my homewrok",
        "Thsi is a sentance with mistkaes"
    ]

    for sentence in test_sentences:
        corrected = checker.correct_sentence(sentence)
        print(f"Input:  {sentence}")
        print(f"Output: {corrected}")
        print()

    print("\n" + "=" * 50)
    print("Interactive Mode - Type 'quit' to exit")
    print("=" * 50)

    while True:
        user_input = input("\nEnter word or sentence to correct: ").strip()

        if user_input.lower() in ['quit', 'exit', 'q']:
            print("Goodbye! 👋")
            break

        if not user_input:
            continue

        if ' ' in user_input:
            corrected = checker.correct_sentence(user_input)
        else:
            corrected = checker.correct(user_input)

        print(f"V01: Prediction: {corrected}")


if __name__ == "__main__":
    main()
