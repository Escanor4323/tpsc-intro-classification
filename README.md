# Surname Nationality Classification

This project implements two methods for classifying surnames by nationality: a rule-based approach (Section B) and a character-level Markov model (Section M).

## Usage

### Section B: Rule-based
Run the rule-based classifier with the following command:

```bash
python src/index.py \
  --section b \
  --input data/musician_surnames.csv \
  --output output/musician_predictions.csv
```

### Section M: Markov Model
Run the Markov model classifier with the following command:

```bash
python src/index.py --section m \
  --dev data/surnames-dev.csv \
  --input data/musician_surnames.csv \
  --output output/musician_predictions_markov.csv \
  --alpha 1.0
```
