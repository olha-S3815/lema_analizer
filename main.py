import pymorphy2
from test_texts import test_texts

class MorphAnalyzer:
    def __init__(self):
        self.morph = pymorphy2.MorphAnalyzer(lang='uk')

    def analyze_word(self, word):
        parsed = self.morph.parse(word)[0]
        return {
            "word": word,
            "lemma": parsed.normal_form,
            "part_of_speech": parsed.tag.POS,
            "gender": parsed.tag.gender,
            "number": parsed.tag.number,
            "case": parsed.tag.case,
            "tense": parsed.tag.tense
        }

    def analyze_text(self, text):
        words = text.split()
        return [self.analyze_word(w) for w in words]

    def run_tests(self):
        """
        Аналізує всі тестові тексти та повертає результати у словнику
        """
        results = {}
        for idx, text in enumerate(test_texts, 1):
            results[f"Тест {idx}"] = self.analyze_text(text)
        return results
