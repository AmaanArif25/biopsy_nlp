# Clinical Text Mining & NLP with NLTK

## 🎯 Research Question
**How do standard text normalization techniques (stop word removal, case-folding, and stemming) prevent keyword undercounting in unstructured clinical pathology reports?**

Clinical documents such as mastectomy biopsy reports mix uppercase section headers (e.g., `LESIONS`), lowercase clinical notes (e.g., `present`), and pluralized medical terms. This project builds an NLP preprocessing pipeline in Python to measure how each step standardizes clinical vocabulary for reliable information retrieval.

---

## 🛠️ Methodology (What Was Done)
Using Python (`nltk` and `docx2txt`), the following pipeline was applied to a clinical biopsy report (`Biopsy_Report.docx`):

1. **Document Extraction:** Converted the `.docx` pathology report into plain text using `docx2txt`.
2. **Tokenization:** Segmented the raw text into **170 individual word and punctuation tokens** using `nltk.word_tokenize()`.
3. **Stop Word Filtering:** Removed common English stop words (`nltk.corpus.stopwords`) to isolate high-value clinical terms.
4. **Case-Folding:** Converted all tokens to lowercase (`.lower()`) to unify uppercase headers with lowercase body text.
5. **Porter Stemming:** Applied `nltk.PorterStemmer()` to strip suffixes and consolidate singular and plural medical terms into their root stem.

---

## 📊 Exact Results from the Submitted Notebook

### 1. Token Reduction & Document Density
* **Raw Token Count:** `170` tokens
* **Clean Token Count (Stop Words Removed):** `165` tokens *(shows that structured biopsy templates are already concise and contain minimal grammatical filler)*
* **Top Raw Tokens:** `:` (12), `Yes` (4), `present` (4), `Report` (3), `No` (3), `Present` (3), `Specimen` (3), `LESIONS` (3), `Date` (2), `Mastectomy` (2).

### 2. Impact of Normalization on Clinical Concepts (`"lesion"`)
Without normalization, searching for `"lesion"` in raw text misses **83% of occurrences** due to capitalization and pluralization:

| Preprocessing Stage | `"lesion"` | `"lesions"` | `"LESION"` | `"LESIONS"` | **Total Captured** |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Raw Tokens (`freq`)** | 1 | 2 | 0 | 3 | Fragmented across 3 keys |
| **Lowercased (`lowercase_freq`)** | 1 | 5 | 0 | 0 | Fragmented across 2 keys |
| **Porter Stemmed (`stem_freq`)** | **6** | 0 | 0 | 0 | **6 (100% Unified)** |

*(Note: Notice how `"present"` (4) and `"Present"` (3) in the top-10 raw list also suffered from the exact same case-splitting issue before lowercasing.)*

---

## 🚀 How to Run
```bash
pip install nltk docx2txt
python biopsy_nlp_analysis.py
```
