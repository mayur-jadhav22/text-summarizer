import unittest
from summarizer import summarize_extractive, split_sentences

class ExtractiveTests(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(summarize_extractive(""), "")
    def test_preserves_original_order(self):
        self.assertEqual(summarize_extractive("One sentence. Two sentence.", 2), "One sentence. Two sentence.")
    def test_limit(self):
        source = "Cloud computing offers scalable resources. Terraform automates infrastructure. Python scripts process data. Git tracks changes."
        self.assertEqual(len(split_sentences(summarize_extractive(source, 2))), 2)

if __name__ == "__main__":
    unittest.main()
