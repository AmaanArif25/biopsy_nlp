"""
Clinical NLP Pipeline: Pathology Biopsy Report Analysis
-------------------------------------------------------
Research Question:
How do text normalization techniques (stop word removal, case-folding, and
stemming) affect the accuracy of automated clinical keyword extraction in
unstructured pathology reports?
"""

import docx2txt
import nltk
from nltk.corpus import stopwords

# 1. Setup & Dependencies
# Download required NLTK corpora and tokenizers
nltk.download('stopwords', quiet=True)
nltk.download('punkt', quiet=True)
nltk.download('averaged_perceptron_tagger', quiet=True)
nltk.download('maxent_ne_chunker', quiet=True)
nltk.download('words', quiet=True)

# 2. Data Ingestion
text = docx2txt.process('./readonly/Biopsy_Report.docx')

# 3. Word Tokenization
tokens = nltk.word_tokenize(text)
# Sample output: ['Biopsy', 'Report', 'Name', ':', 'Mrs', 'Jane', 'Black', 'D.O.B', '.', ':']

# 4. Stop Word Removal
stop_words = set(stopwords.words('english'))
clean_tokens = [token for token in tokens if token not in stop_words]

print(f"Number of tokens including stop words: {len(tokens)}")      # Output: 170
print(f"Number of tokens excluding stop words: {len(clean_tokens)}")  # Output: 165

# 5. Raw Frequency Distribution
freq = nltk.FreqDist(tokens)
print("Top 10 raw tokens:", freq.most_common(10))
# Output: [(':', 12), ('Yes', 4), ('present', 4), ('Report', 3), ('No', 3),
#          ('Present', 3), ('Specimen', 3), ('LESIONS', 3), ('Date', 2), ('Mastectomy', 2)]

# 6. Case Normalization (Lowercasing)
lowercase_tokens = [t.lower() for t in tokens]
lowercase_freq = nltk.FreqDist(lowercase_tokens)

# 7. Morphological Normalization (Porter Stemming)
stemmer = nltk.PorterStemmer()
stem_tokens = [stemmer.stem(lt) for lt in lowercase_tokens]
stem_freq = nltk.FreqDist(stem_tokens)

# 8. Target Clinical Keyword Evaluation ("lesion" & "malignant")
print("\n--- Clinical Keyword Frequency Comparison ---")
print(f"Raw 'lesion' variants:     lesion={freq['lesion']}, lesions={freq['lesions']}, LESIONS={freq['LESIONS']}")
print(f"Lowercased 'lesion':       lesion={lowercase_freq['lesion']}, lesions={lowercase_freq['lesions']}")
print(f"Stemmed 'lesion' total:    {stem_freq['lesion']}")  # Output: 6

# Case-insensitive check for 'malignant'
print(f"Total 'malignant' count:   {lowercase_freq['malignant']}")
