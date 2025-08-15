# Natural Language Processing (NLP) Learning Projects

This repository contains a collection of Jupyter notebooks and projects designed to teach fundamental Natural Language Processing concepts and techniques. Each component builds upon basic NLP knowledge to help you understand and implement various text processing applications.

## Core Concepts Covered

### 1. Tokenization (`nltk.ipynb`)
**Foundation Concept**: Breaking text into individual units (tokens)
- **What you'll learn**: Sentence splitting, word tokenization, handling punctuation
- **Key Skills**: Using NLTK tokenizers, custom tokenization rules
- **Applications**: Preprocessing for all NLP tasks

### 2. Spell Checking (`spell_check.ipynb`)
**Foundation Concept**: Detecting and correcting spelling errors
- **What you'll learn**: Edit distance algorithms, statistical correction methods
- **Key Skills**: Levenshtein distance, frequency-based corrections
- **Applications**: Text preprocessing, user input validation

### 3. Text Classification (`Text.ipynb`)
**Foundation Concept**: Categorizing text into predefined classes
- **What you'll learn**: Feature extraction, classification algorithms, evaluation metrics
- **Key Skills**: Bag-of-words, TF-IDF, machine learning classifiers
- **Applications**: Sentiment analysis, spam detection, topic classification

### 4. N-grams (`N-grams.ipynb`)
**Foundation Concept**: Analyzing sequences of N consecutive words
- **What you'll learn**: Unigrams, bigrams, trigrams, language modeling
- **Key Skills**: Frequency analysis, probability estimation, smoothing techniques
- **Applications**: Text generation, language detection, autocomplete

### 5. Machine Translation (`machine_translation.ipynb`)
**Foundation Concept**: Converting text from one language to another
- **What you'll learn**: Statistical translation, neural approaches, evaluation metrics
- **Key Skills**: Alignment models, attention mechanisms, BLEU scoring
- **Applications**: Cross-language communication, content localization

## Main Project: Markov Text Generator

### Project Overview
The **Project_01** folder contains a complete implementation of a text generator using Markov chains. This project combines multiple NLP concepts:

- **Tokenization**: Breaking input text into processable units
- **N-gram modeling**: Building transition probabilities between words
- **Text generation**: Creating coherent sentences using learned patterns

### How Concepts Connect
1. **Tokenization** → Prepares text for analysis
2. **N-grams** → Builds the foundation for Markov chains
3. **Text Classification** → Helps evaluate generated text quality
4. **Spell Checking** → Can be used to post-process generated text

## Getting Started

### Prerequisites
Basic understanding of:
- Python programming
- Text processing concepts
- Probability and statistics

### Installation
1. Clone or download this repository
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

### Running the Notebooks
1. Start Jupyter Notebook:
   ```bash
   jupyter notebook
   ```
2. Open any `.ipynb` file to explore the concepts
3. Run cells sequentially to understand each technique

### Running the Markov Generator Project
```bash
cd Project_01
python src/main.py
```

## Learning Path

### Beginner Track
1. Start with `nltk.ipynb` - Learn tokenization basics
2. Explore `N-grams.ipynb` - Understand sequence modeling
3. Try `spell_check.ipynb` - Practice error detection
4. Run the Markov Generator project

### Intermediate Track
1. Complete `Text.ipynb` - Master classification techniques
2. Study `machine_translation.ipynb` - Explore advanced NLP
3. Modify the Markov Generator to use different orders
4. Experiment with larger text corpora

## Key Technologies

- **Python**: Primary programming language
- **NLTK**: Natural Language Toolkit for basic NLP operations
- **NumPy**: Numerical computations and array operations
- **Pandas**: Data manipulation and analysis
- **Scikit-learn**: Machine learning algorithms and evaluation
- **Matplotlib/Seaborn**: Data visualization

## Applications and Use Cases

### Spell Checking
- **Real-world use**: Word processors, search engines, chatbots
- **Skills gained**: String algorithms, statistical modeling

### Text Classification
- **Real-world use**: Email filtering, sentiment analysis, content moderation
- **Skills gained**: Feature engineering, supervised learning

### N-gram Analysis
- **Real-world use**: Autocomplete, language detection, text compression
- **Skills gained**: Probabilistic modeling, language statistics

### Machine Translation
- **Real-world use**: Google Translate, international communication tools
- **Skills gained**: Sequence-to-sequence modeling, neural networks

### Markov Text Generation
- **Real-world use**: Creative writing assistance, chatbot responses, data augmentation
- **Skills gained**: Probabilistic text generation, model evaluation

## Next Steps

After completing these exercises, you'll have the foundation to tackle:
- Advanced neural language models (GPT, BERT)
- Deep learning for NLP (RNNs, Transformers)
- Production NLP systems
- Custom NLP applications for specific domains

## Resources

- [NLTK Documentation](https://www.nltk.org/)
- [Scikit-learn User Guide](https://scikit-learn.org/stable/user_guide.html)
- [Python Text Processing Cookbook](https://github.com/PacktPublishing/Python-Text-Processing-Cookbook)

## Contributing

Feel free to improve the notebooks or add new examples. Each concept should include:
- Clear explanations
- Working code examples
- Practical exercises
-