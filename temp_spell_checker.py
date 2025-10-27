import re
from collections import Counter
from difflib import get_close_matches

try:
    # สำหรับภาษาไทย
    from pythainlp.corpus import thai_words
    from pythainlp.tokenize import word_tokenize
    PYTHAINLP_AVAILABLE = True
except ImportError:
    PYTHAINLP_AVAILABLE = False
    print("Warning: pythainlp not installed. Install with: pip install pythainlp")

try:
    # สำหรับภาษาอังกฤษ
    import nltk
    from nltk.corpus import words
    NLTK_AVAILABLE = True

    # ดาวน์โหลด words corpus ถ้ายังไม่มี
    try:
        nltk.data.find('corpora/words')
    except LookupError:
        print("Downloading NLTK words corpus...")
        nltk.download('words', quiet=True)

except ImportError:
    NLTK_AVAILABLE = False
    print("Warning: nltk not installed. Install with: pip install nltk")

class ThaiSpellChecker:
    def __init__(self):
        print("Loading dictionaries...")

        # โหลด Thai dictionary
        if PYTHAINLP_AVAILABLE:
            print("✅ Loading Thai dictionary from pythainlp...")
            self.thai_dictionary = set(thai_words())
            print(f"   Loaded {len(self.thai_dictionary):,} Thai words")
        else:
            print("⚠️  Using fallback Thai dictionary...")
            self.thai_dictionary = self._get_fallback_thai_dict()

        # โหลด English dictionary
        if NLTK_AVAILABLE:
            print("✅ Loading English dictionary from NLTK...")
            try:
                english_word_list = words.words()
                self.english_dictionary = set(word.lower() for word in english_word_list)
                print(f"   Loaded {len(self.english_dictionary):,} English words")
            except Exception as e:
                print(f"⚠️  Error loading NLTK words: {e}")
                self.english_dictionary = self._get_fallback_english_dict()
        else:
            print("⚠️  Using fallback English dictionary...")
            self.english_dictionary = self._get_fallback_english_dict()

        # รวม dictionary ทั้งสองภาษา
        self.all_words = self.thai_dictionary.union(self.english_dictionary)
        print(f"📚 Total dictionary size: {len(self.all_words):,} words")

    def _get_fallback_thai_dict(self):
        """Fallback Thai dictionary เมื่อไม่มี pythainlp"""
        return {
            'สวัสดี', 'สวัสดีครับ', 'สวัสดีค่ะ', 'ราตรีสวัสดิ์', 'ลาก่อน',
            'กิน', 'ดื่ม', 'นอน', 'ตื่น', 'ไป', 'มา', 'เป็น', 'อยู่', 'มี', 'ได้',
            'รัก', 'ชอบ', 'ดี', 'สวย', 'หล่อ', 'น่ารัก', 'สูง', 'เตี้ย', 'ใหญ่', 'เล็ก',
            'แม่', 'พ่อ', 'ลูก', 'พี่', 'น้อง', 'เพื่อน', 'ครู', 'นักเรียน', 'หมอ',
            'บ้าน', 'โรงเรียน', 'โรงพยาบาล', 'ตลาด', 'ร้าน', 'รถ', 'เครื่องบิน',
            'อาหาร', 'ข้าว', 'น้ำ', 'นม', 'กาแฟ', 'ชา', 'ผลไม้', 'ผัก',
            'แดง', 'เขียว', 'น้ำเงิน', 'เหลือง', 'ม่วง', 'ส้ม', 'ชมพู', 'ดำ', 'ขาว',
            'หนึ่ง', 'สอง', 'สาม', 'สี่', 'ห้า', 'หก', 'เจ็ด', 'แปด', 'เก้า', 'สิบ',
            'วันนี้', 'เมื่อวาน', 'พรุ่งนี้', 'วันจันทร์', 'วันอังคาร', 'วันพุธ'
        }

    def _get_fallback_english_dict(self):
        """Fallback English dictionary เมื่อไม่มี NLTK"""
        return {
            'hello', 'hi', 'good', 'morning', 'afternoon', 'evening', 'night', 'bye', 'goodbye',
            'yes', 'no', 'please', 'thank', 'you', 'welcome', 'sorry', 'excuse', 'me',
            'love', 'like', 'hate', 'happy', 'sad', 'angry', 'work', 'play', 'study',
            'eat', 'drink', 'sleep', 'go', 'come', 'get', 'give', 'take', 'house', 'home',
            'mother', 'father', 'friend', 'teacher', 'student', 'doctor', 'car', 'food',
            'red', 'green', 'blue', 'yellow', 'big', 'small', 'good', 'bad', 'new', 'old'
        }
    def tokenize_text(self, text):
        """
        แยกคำโดยใช้ pythainlp สำหรับภาษาไทย และ regex สำหรับภาษาอังกฤษ
        """
        if PYTHAINLP_AVAILABLE:
            # ใช้ pythainlp tokenize สำหรับภาษาไทย
            thai_words = word_tokenize(text, engine='newmm')
            # กรองเฉพาะคำที่เป็นตัวอักษร
            words = [word for word in thai_words if re.match(r'[ก-๙a-zA-Z]+', word)]
        else:
            # ใช้ regex fallback
            words = re.findall(r'[ก-๙a-zA-Z]+', text)

        return words

    def check_and_correct_sentence(self, sentence):
        """
        ตรวจสอบและแก้ไขประโยคทั้งประโยค - ใช้ tokenizer ที่ดีขึ้น
        """
        words = self.tokenize_text(sentence)
        corrections = []

        for word in words:
            if not self.is_correct_word(word):
                suggestions = self.get_suggestions(word)
                if suggestions:
                    corrections.append({
                        'original': word,
                        'suggestions': suggestions,
                        'best_match': suggestions[0]
                    })
                else:
                    corrections.append({
                        'original': word,
                        'suggestions': [],
                        'best_match': word  # คงไว้เหมือนเดิมถ้าหาไม่เจอ
                    })
            else:
                corrections.append({
                    'original': word,
                    'suggestions': [],
                    'best_match': word  # คำถูกแล้ว
                })

        return corrections

    def levenshtein_distance(self, s1, s2):
        """
        คำนวณ Levenshtein distance ระหว่างสองคำ
        """
        if len(s1) < len(s2):
            return self.levenshtein_distance(s2, s1)

        if len(s2) == 0:
            return len(s1)

        previous_row = list(range(len(s2) + 1))
        for i, c1 in enumerate(s1):
            current_row = [i + 1]
            for j, c2 in enumerate(s2):
                insertions = previous_row[j + 1] + 1
                deletions = current_row[j] + 1
                substitutions = previous_row[j] + (c1 != c2)
                current_row.append(min(insertions, deletions, substitutions))
            previous_row = current_row

        return previous_row[-1]

    def get_suggestions(self, word, max_suggestions=5, max_distance=2):
        """
        หาคำแนะนำสำหรับคำที่อาจผิด - ใช้ library dictionary
        """
        suggestions = []
        word_lower = word.lower()

        # ใช้ difflib สำหรับการหาคำที่ใกล้เคียง (เร็วกว่า)
        if len(word) > 2:  # เฉพาะคำที่ยาวกว่า 2 ตัวอักษร
            # หาจาก Thai dictionary
            thai_matches = get_close_matches(
                word, self.thai_dictionary,
                n=max_suggestions, cutoff=0.6
            )
            suggestions.extend(thai_matches)

            # หาจาก English dictionary
            english_matches = get_close_matches(
                word_lower, self.english_dictionary,
                n=max_suggestions, cutoff=0.6
            )
            suggestions.extend(english_matches)

        # ถ้าไม่เจอด้วย difflib ให้ใช้ Levenshtein distance
        if not suggestions:
            # สุ่มตัวอย่างจาก dictionary เพื่อไม่ให้ช้าเกินไป
            import random
            sample_size = min(5000, len(self.all_words))
            sample_words = random.sample(list(self.all_words), sample_size)

            for dict_word in sample_words:
                distance = self.levenshtein_distance(word_lower, dict_word.lower())
                if distance <= max_distance and distance > 0:
                    suggestions.append((dict_word, distance))

            # เรียงตาม distance และคืนค่า
            suggestions.sort(key=lambda x: x[1] if isinstance(x, tuple) else 0)
            suggestions = [word for word, _ in suggestions[:max_suggestions] if isinstance(word, tuple)]

        # ลบ duplicate และ limit จำนวน
        unique_suggestions = list(dict.fromkeys(suggestions))
        return unique_suggestions[:max_suggestions]

    def is_correct_word(self, word):
        """
        ตรวจสอบว่าคำนั้นถูกต้องหรือไม่
        """
        return word in self.all_words

    def check_and_correct_sentence(self, sentence):
        """
        ตรวจสอบและแก้ไขประโยคทั้งประโยค
        """
        # แยกคำออกจากกัน (รองรับทั้งภาษาไทยและอังกฤษ)
        words = re.findall(r'[ก-๙a-zA-Z]+', sentence)
        corrections = []

        for word in words:
            if not self.is_correct_word(word):
                suggestions = self.get_suggestions(word)
                if suggestions:
                    corrections.append({
                        'original': word,
                        'suggestions': suggestions,
                        'best_match': suggestions[0]
                    })
                else:
                    corrections.append({
                        'original': word,
                        'suggestions': [],
                        'best_match': word  # คงไว้เหมือนเดิมถ้าหาไม่เจอ
                    })
            else:
                corrections.append({
                    'original': word,
                    'suggestions': [],
                    'best_match': word  # คำถูกแล้ว
                })

        return corrections

    def auto_correct_sentence(self, sentence):
        """
        แก้ไขประโยคอัตโนมัติ
        """
        corrections = self.check_and_correct_sentence(sentence)
        corrected_sentence = sentence

        for correction in corrections:
            if correction['suggestions']:
                # แทนที่คำผิดด้วยคำแนะนำแรก
                corrected_sentence = corrected_sentence.replace(
                    correction['original'],
                    correction['best_match'], 1
                )

        return corrected_sentence, corrections

    def interactive_spell_check(self):
        """
        โหมดตรวจสอบการสะกดแบบ interactive
        """
        print("=== Thai-English Spell Checker ===")
        print("Commands:")
        print("  - Type any sentence to check spelling")
        print("  - Type 'quit' or 'exit' to quit")
        print("=" * 40)

        while True:
            try:
                user_input = input("\nEnter text: ").strip()

                if user_input.lower() in ['quit', 'exit', 'q']:
                    print("Goodbye! 👋")
                    break

                if not user_input:
                    print("Please enter some text!")
                    continue

                # ตรวจสอบและแก้ไข
                corrected, corrections = self.auto_correct_sentence(user_input)

                print(f"\nOriginal:  {user_input}")
                print(f"Corrected: {corrected}")

                # แสดงรายละเอียดการแก้ไข
                has_corrections = False
                for correction in corrections:
                    if correction['suggestions']:
                        has_corrections = True
                        print(f"  '{correction['original']}' → '{correction['best_match']}'")
                        if len(correction['suggestions']) > 1:
                            print(f"    Other suggestions: {', '.join(correction['suggestions'][1:])}")

                if not has_corrections:
                    print("  ✅ No spelling errors found!")

            except KeyboardInterrupt:
                print("\n\nProgram interrupted. Goodbye! 👋")
                break
            except Exception as e:
                print(f"Error: {e}")

# รวมเข้ากับ ThaiKeyboardConverter เดิม
class EnhancedThaiConverter:
    def __init__(self):
        from rulebased_converter import ThaiKeyboardPlugin  # Import จากไฟล์ที่ถูกต้อง
        self.keyboard_converter = ThaiKeyboardPlugin()
        self.spell_checker = ThaiSpellChecker()

    def convert_and_check(self, input_text):
        """
        แปลง keyboard layout และตรวจสอบการสะกด
        """
        # แปลง keyboard layout ก่อน
        converted_result = self.keyboard_converter.process(input_text)
        converted_text = converted_result['output']

        # ตรวจสอบการสะกด
        corrected_text, corrections = self.spell_checker.auto_correct_sentence(converted_text)

        return {
            'original_input': input_text,
            'keyboard_converted': converted_text,
            'spell_corrected': corrected_text,
            'corrections': corrections,
            'has_spelling_errors': any(c['suggestions'] for c in corrections)
        }

    def interactive_mode(self):
        """
        โหมด interactive ที่รวมทั้งแปลง keyboard และตรวจการสะกด
        """
        print("=== Enhanced Thai Converter with Spell Check ===")
        print("Features:")
        print("  1. Keyboard layout conversion (QWERTY → Thai)")
        print("  2. Spell checking and correction")
        print("  3. Type 'quit' to exit")
        print("=" * 50)

        while True:
            try:
                user_input = input("\nEnter text: ").strip()

                if user_input.lower() in ['quit', 'exit', 'q']:
                    print("Goodbye! 👋")
                    break

                if not user_input:
                    print("Please enter some text!")
                    continue

                result = self.convert_and_check(user_input)

                # print(f"\nStep 1 - Keyboard conversion:")
                # print(f"  Input:  {result['original_input']}")
                # print(f"  Output: {result['keyboard_converted']}")

                # print(f"\nStep 2 - Spell checking:")
                # print(f"  Before: {result['keyboard_converted']}")
                # print(f"  After:  {result['spell_corrected']}")

                # if result['has_spelling_errors']:
                #     print("\nSpelling corrections made:")
                #     for correction in result['corrections']:
                #         if correction['suggestions']:
                #             print(f"  '{correction['original']}' → '{correction['best_match']}'")
                # else:
                #     print("  ✅ No spelling errors found!")

                print(f"\n result: {result['spell_corrected']}")

            except KeyboardInterrupt:
                print("\n\nProgram interrupted. Goodbye! 👋")
                break
            except Exception as e:
                print(f"Error: {e}")

# Example usage
if __name__ == "__main__":
    print("=== Thai Spell Checker with Full Dictionary ===")
    print("\n📦 Required packages:")
    print("   pip install pythainlp nltk")
    print("\n🚀 Starting Enhanced Thai Converter...")

    # เริ่มใช้โหมด Enhanced Converter โดยอัตโนมัติ
    converter = EnhancedThaiConverter()
    converter.interactive_mode()
