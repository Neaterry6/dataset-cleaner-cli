import unittest
from dataset_cleaner.core import clean, redact, split
class T(unittest.TestCase):
    def test_dedupe(self):
        out,s=clean([{"text":"a"},{"text":"a"},{"text":"b"}]); self.assertEqual(len(out),2)
    def test_redact(self): self.assertIn("[EMAIL]",redact("mail me at a@b.com please"))
    def test_filter(self):
        out,s=clean([{"text":"hi"},{"text":"a much longer text here"}],min_length=10)
        self.assertEqual(len(out),1)
    def test_split(self):
        train,test=split(list(range(10)),0.2,seed=1); self.assertEqual((len(train),len(test)),(8,2))
    def test_dedupe_fields(self):
        out,s=clean([{"text":"a","id":1},{"text":"a","id":2}],dedupe_fields=["text"])
        self.assertEqual(len(out),1)
if __name__=="__main__": unittest.main()
