import re
from typing import List, Dict, Tuple
#APIfromThaiRachabundit
#OxfordDictionary

class EnhancedThaiKeyboardConverter:
    def __init__(self):
        # Mapping QWERTY keys to Thai characters (Kedmanee layout)
        self.qwerty_to_thai = {
            # Numbers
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

            # Capital letters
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

        # Create reverse mapping
        self.thai_to_qwerty = {v: k for k, v in self.qwerty_to_thai.items()}

        # English dictionary (basic common words)
        self.english_words = {
            'i', 'love', 'you', 'the', 'and', 'is', 'are', 'was', 'were',
            'have', 'has', 'had', 'do', 'does', 'did', 'will', 'would',
            'can', 'could', 'should', 'may', 'might', 'must', 'shall',
            'this', 'that', 'these', 'those', 'here', 'there', 'where',
            'when', 'why', 'how', 'what', 'who', 'which', 'very', 'much',
            'more', 'most', 'good', 'bad', 'big', 'small', 'new', 'old',
            'first', 'last', 'long', 'short', 'high', 'low', 'right', 'left',
            'up', 'down', 'in', 'out', 'on', 'off', 'over', 'under',
            'before', 'after', 'during', 'for', 'with', 'without', 'about',
            'against', 'between', 'through', 'into', 'from', 'to', 'at',
            'by', 'of', 'as', 'like', 'than', 'but', 'or', 'so', 'if',
            'because', 'while', 'until', 'since', 'although', 'unless',
            'man', 'woman', 'child', 'people', 'person', 'friend', 'family',
            'home', 'house', 'work', 'school', 'food', 'water', 'money',
            'time', 'day', 'night', 'year', 'month', 'week', 'hour',
            'minute', 'second', 'today', 'tomorrow', 'yesterday', 'now',
            'eat', 'drink', 'sleep', 'wake', 'walk', 'run', 'sit', 'stand',
            'come', 'go', 'see', 'look', 'hear', 'listen', 'speak', 'talk',
            'read', 'write', 'think', 'know', 'understand', 'remember',
            'forget', 'learn', 'teach', 'help', 'need', 'want', 'like',
            'hate', 'happy', 'sad', 'angry', 'afraid', 'tired', 'hungry',
            'thirsty', 'hot', 'cold', 'warm', 'cool', 'red', 'blue',
            'green', 'yellow', 'black', 'white', 'brown', 'orange',
            'purple', 'pink', 'gray', 'one', 'two', 'three', 'four',
            'five', 'six', 'seven', 'eight', 'nine', 'ten', 'hundred',
            'thousand', 'million', 'tea', 'coffee', 'milk', 'bread',
            'rice', 'meat', 'fish', 'chicken', 'vegetables', 'fruit'
        }

        # Thai dictionary (basic common words)
        self.thai_words = {
            'การ', 'กิน', 'ผัก', 'การกินผัก', 'อาหาร', 'น้ำ', 'เงิน', 'เวลา',
            'วัน', 'คืน', 'ปี', 'เดือน', 'สัปดาห์', 'ชั่วโมง', 'นาที', 'วินาที',
            'วันนี้', 'พรุ่งนี้', 'เมื่อวาน', 'ตอนนี้', 'กิน', 'ดื่ม', 'นอน',
            'ตื่น', 'เดิน', 'วิ่ง', 'นั่ง', 'ยืน', 'มา', 'ไป', 'เห็น', 'ดู',
            'ได้ยิน', 'ฟัง', 'พูด', 'คุย', 'อ่าน', 'เขียน', 'คิด', 'รู้',
            'เข้าใจ', 'จำ', 'ลืม', 'เรียน', 'สอน', 'ช่วย', 'ต้องการ',
            'อยากได้', 'ชอบ', 'เกลียด', 'มีความสุข', 'เศร้า', 'โกรธ',
            'กลัว', 'เหนื่อย', 'หิว', 'กระหาย', 'ร้อน', 'เย็น', 'อบอุ่น',
            'เซา', 'แดง', 'น้ำเงิน', 'เขียว', 'เหลือง', 'ดำ', 'ขาว',
            'น้ำตาล', 'ส้ม', 'ม่วง', 'ชมพู', 'เทา', 'หนึ่ง', 'สอง',
            'สาม', 'สี่', 'ห้า', 'หก', 'เจ็ด', 'แปด', 'เก้า', 'สิบ',
            'ร้อย', 'พัน', 'ล้าน', 'ชา', 'กาแฟ', 'นม', 'ขนมปัง',
            'ข้าว', 'เนื้อ', 'ปลา', 'ไก่', 'ผัก', 'ผลไม้', 'และ',
            'หรือ', 'แต่', 'ถ้า', 'เพราะ', 'ขณะที่', 'จนกว่า', 'ตั้งแต่',
            'แม้ว่า', 'เว้นแต่', 'ผู้ชาย', 'ผู้หญิง', 'เด็ก', 'คน',
            'เพื่อน', 'ครอบครัว', 'บ้าน', 'ที่ทำงาน', 'โรงเรียน'
        }

    def is_valid_english_word(self, word: str) -> bool:
        """Check if word exists in English dictionary"""
        return word.lower() in self.english_words

    def is_valid_thai_word(self, word: str) -> bool:
        """Check if word exists in Thai dictionary"""
        return word in self.thai_words

    def convert_qwerty_to_thai(self, text: str) -> str:
        """Convert QWERTY input to Thai characters"""
        result = ""
        for char in text:
            result += self.qwerty_to_thai.get(char, char)
        return result

    def convert_thai_to_qwerty(self, text: str) -> str:
        """Convert Thai text to QWERTY layout"""
        result = ""
        for char in text:
            result += self.thai_to_qwerty.get(char, char)
        return result

    def is_thai_text(self, text: str) -> bool:
        """Check if text contains Thai characters"""
        thai_pattern = re.compile(r'[\u0E00-\u0E7F]')
        return bool(thai_pattern.search(text))

    def is_english_text(self, text: str) -> bool:
        """Check if text contains only English characters"""
        english_pattern = re.compile(r'^[a-zA-Z\s\-\'.,!?]+$')
        return bool(english_pattern.match(text))

    def smart_convert_word(self, word: str) -> str:
        """
        Smart conversion: check dictionary first, then keyboard conversion
        """
        # Skip punctuation and single characters
        if len(word) <= 1 or not word.isalnum():
            return word

        # If it's already a valid English word, keep it
        if self.is_english_text(word) and self.is_valid_english_word(word):
            return word

        # If it's already a valid Thai word, keep it
        if self.is_thai_text(word) and self.is_valid_thai_word(word):
            return word

        # Try keyboard conversion
        if self.is_english_text(word):
            # Convert English to Thai
            converted = self.convert_qwerty_to_thai(word)
            if self.is_valid_thai_word(converted):
                return converted
        elif self.is_thai_text(word):
            # Convert Thai to English
            converted = self.convert_thai_to_qwerty(word)
            if self.is_valid_english_word(converted):
                return converted

        # If no valid conversion found, return original
        return word

    def process_text(self, text: str) -> str:
        """
        Process entire text with smart word-by-word conversion
        """
        # Split text into words while preserving spaces and punctuation
        words = re.findall(r'\S+|\s+', text)

        result_words = []
        for word in words:
            if word.isspace():
                result_words.append(word)
            else:
                # Clean word of punctuation for processing
                clean_word = re.sub(r'[^\w\u0E00-\u0E7F]', '', word)
                punctuation = re.sub(r'[\w\u0E00-\u0E7F]', '', word)

                if clean_word:
                    converted_word = self.smart_convert_word(clean_word)
                    result_words.append(converted_word + punctuation)
                else:
                    result_words.append(word)

        return ''.join(result_words)


class PIMPitPlugin:
    """
    Enhanced PIMPit Plugin with dictionary validation
    """
    def __init__(self):
        self.converter = EnhancedThaiKeyboardConverter()

    def process(self, input_text: str) -> Dict:
        """
        Main plugin method for processing input with smart conversion

        Args:
            input_text (str): Input text to convert

        Returns:
            dict: Result with original and converted text
        """
        try:
            converted = self.converter.process_text(input_text)
            return {
                "input": input_text,
                "output": converted,
                "success": True,
                "method": "smart_dictionary_conversion"
            }
        except Exception as e:
            return {
                "input": input_text,
                "output": input_text,
                "success": False,
                "error": str(e)
            }

    def add_english_words(self, words: List[str]):
        """Add custom English words to dictionary"""
        self.converter.english_words.update(word.lower() for word in words)

    def add_thai_words(self, words: List[str]):
        """Add custom Thai words to dictionary"""
        self.converter.thai_words.update(words)


def demo():
    """Demo function to show the enhanced converter in action"""
    plugin = PIMPitPlugin()

    # Show dictionary statistics
    stats = plugin.get_dictionary_stats()
    print("📚 Dictionary Statistics:")
    print(f"   English words: {stats['english_words_count']:,}")
    print(f"   Thai words: {stats['thai_words_count']:,}")
    print(f"   Total words: {stats['total_words']:,}")
    print()

    # Test cases
    test_cases = [
        "I love dkidbozyd อำพั ทีแ้",  # Expected: I love การกินผัก very much
        "สืnf you tomorrow",           # Mix of Thai and English
        "Hello dki;f",                 # Hello world (in Thai keyboard)
        "I am มjๆ happy",             # Mix with valid words
    ]

    print("🔧 PIMPit Enhanced Converter Demo")
    print("=" * 40)

    for i, test in enumerate(test_cases, 1):
        result = plugin.process(test)
        print(f"Test {i}:")
        print(f"Input:  {result['input']}")
        print(f"Output: {result['output']}")
        print(f"Status: {'✓' if result['success'] else '✗'}")
        print("-" * 40)


def interactive_mode():
    """Interactive mode for testing the converter"""
    plugin = PIMPitPlugin()

    print("\n🔧 PIMPit Enhanced Converter - Interactive Mode")
    print("Type 'quit' to exit")
    print("=" * 50)

    while True:
        try:
            user_input = input("\nEnter text: ").strip()

            if user_input.lower() in ['quit', 'exit', 'q']:
                print("Goodbye!")
                break

            if not user_input:
                continue

            result = plugin.process(user_input)
            print(f"Result: {result['output']}")

            if not result['success']:
                print(f"Error: {result.get('error', 'Unknown error')}")

        except KeyboardInterrupt:
            print("\n\nProgram interrupted. Goodbye!")
            break
        except Exception as e:
            print(f"Error: {e}")


if __name__ == "__main__":
    # Test without libraries first
    print("Testing basic functionality...")

    try:
        # Run demo with error handling
        demo()
    except Exception as e:
        print(f"Demo failed: {e}")
        print("\nTrying basic test without library dependencies...")

        # Basic test without library dependencies
        try:
            from unittest.mock import MagicMock

            import sys
            if 'nltk' not in sys.modules:
                sys.modules['nltk'] = MagicMock()
                sys.modules['nltk.corpus'] = MagicMock()
                sys.modules['nltk.corpus.words'] = MagicMock()

            if 'pythainlp' not in sys.modules:
                sys.modules['pythainlp'] = MagicMock()
                sys.modules['pythainlp.corpus'] = MagicMock()

            plugin = PIMPitPlugin()
            result = plugin.process("I love dkidbozyd")
            print(f"Basic test result: {result['output']}")

        except Exception as basic_e:
            print(f"Basic test also failed: {basic_e}")
            print("Please install required libraries: pip install nltk pythainlp")
    try:
        interactive_mode()
    except KeyboardInterrupt:
        print("\nProgram ended by user.")
