class ThaiKeyboardConverter:
    def __init__(self):
        # Mapping QWERTY keys to Thai characters (Kedmanee layout)
        self.qwerty_to_thai = {
            # top
            '1': 'ๅ', '2': '/', '3': '-', '4': 'ภ', '5': 'ถ',
            '6': 'ุ', '7': 'ึ', '8': 'ค', '9': 'ต', '0': 'จ',
            '-': 'ข', '=': 'ช',

            # Top row (Q-P)
            'q': 'ๆ', 'w': 'ไ', 'e': 'ำ', 'r': 'พ', 't': 'ะ',
            'y': 'ั', 'u': 'ี', 'i': 'ร', 'o': 'น', 'p': 'ย',
            '[': 'บ', ']': 'ล',

            # Middle row (A-L)
            'a': 'ฟ', 's': 'ห', 'd': 'ก', 'f': 'ด', 'g': 'เ',
            'h': '้', 'j': '่', 'k': 'า', 'l': 'ส', ';': 'ว',
            "'": 'ง',

            # Bottom row (Z-M)
            'z': 'ผ', 'x': 'ป', 'c': 'แ', 'v': 'อ', 'b': 'ิ',
            'n': 'ื', 'm': 'ท', ',': 'ม', '.': 'ใ', '/': 'ฝ',

            #capital
            '!': '+', '@': '๑', '#': '๒', '$': '๓', '%': '๔',
            '^': 'ู', '&': '฿', '*': '๕', '(': '๖', ')': '๗',
            '_': '๘', '+': '๙',

            'Q': '๐', 'W': '"', 'E': 'ฎ', 'R': 'ฑ', 'T': 'ธ',
            'Y': 'ํ', 'U': '๊', 'I': 'ณ', 'O': 'ฯ', 'P': 'ญ',
            '{': 'ฐ', '}': ',',

            'A': 'ฤ', 'S': 'ฆ', 'D': 'ฏ', 'F': 'โ', 'G': 'ฌ',
            'H': '็', 'J': '๋', 'K': 'ษ', 'L': 'ศ', ':': 'ซ',
            '"': '.',

            'Z': '(', 'X': ')', 'C': 'ฉ', 'V': 'ฮ', 'B': 'ฺ',
            'N': '์', 'M': '?', '<': 'ฒ', '>': 'ฬ', '?': 'ฦ',

            ' ': ' '
        }

    def convert_to_thai(self, english_text):
        """
        Convert English QWERTY input to Thai characters

        Args:
            english_text (str): Input text in English QWERTY layout

        Returns:
            str: Converted Thai text
        """
        result = ""
        for char in english_text:
            # Convert character if mapping exists, otherwise keep original
            thai_char = self.qwerty_to_thai.get(char, char)
            result += thai_char
        return result

    def batch_convert(self, text_list):
        """
        Convert multiple texts at once

        Args:
            text_list (list): List of English texts to convert

        Returns:
            list: List of converted Thai texts
        """
        return [self.convert_to_thai(text) for text in text_list]

    def create_reverse_mapping(self):
        """
        Create reverse mapping from Thai to English (for reverse conversion)

        Returns:
            dict: Thai to English character mapping
        """
        return {v: k for k, v in self.qwerty_to_thai.items()}

    def convert_to_english(self, thai_text):
        """
        Convert Thai text back to English QWERTY layout

        Args:
            thai_text (str): Input text in Thai

        Returns:
            str: Converted English text
        """
        thai_to_qwerty = self.create_reverse_mapping()
        result = ""
        for char in thai_text:
            english_char = thai_to_qwerty.get(char, char)
            result += english_char
        return result


# Plugin class for easy integration
class ThaiKeyboardPlugin:
    def __init__(self):
        self.converter = ThaiKeyboardConverter()

    def process(self, input_text):
        """
        Main plugin method for processing input

        Args:
            input_text (str): Input text to convert

        Returns:
            dict: Result with original and converted text
        """
        converted = self.converter.convert_to_thai(input_text)
        return {
            "input": input_text,
            "output": converted,
            "success": True
        }

    def reverse_process(self, thai_text):
        """
        Reverse conversion from Thai to English

        Args:
            thai_text (str): Thai text to convert back

        Returns:
            dict: Result with original and converted text
        """
        converted = self.converter.convert_to_english(thai_text)
        return {
            "input": thai_text,
            "output": converted,
            "success": True
        }


def single_convert_mode():
    """
    Single conversion mode - convert one input and exit
    """
    plugin = ThaiKeyboardPlugin()

    print("")

    try:
        user_input = input("Enter text to convert: ").strip()

        if not user_input:
            print("No input provided!")
            return

        # Check if it's reverse conversion
        if user_input.lower().startswith('reverse:'):
            thai_text = user_input[8:].strip()
            result = plugin.reverse_process(thai_text)
            print(f"Result: {result['output']}")
        else:
            result = plugin.process(user_input)
            print(f"Result: {result['output']}")

    except KeyboardInterrupt:
        print("\nProgram interrupted.")
    except Exception as e:
        print(f"Error: {e}")

# Example usage and testing
if __name__ == "__main__":
    single_convert_mode()
