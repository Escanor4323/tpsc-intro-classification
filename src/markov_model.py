import csv
import math
import unicodedata
from collections import defaultdict, Counter
from dataclasses import dataclass
from typing import Dict, Tuple


def normalize_name(surname: str) -> str:
    s = surname.strip().lower()
    s = unicodedata.normalize("NFKD", s)
    s = "".join(ch for ch in s if not unicodedata.combining(ch))
    s = s.replace("’", "'").replace("`", "'")
    return s


def add_boundaries(s: str) -> str:
    # Boundary markers help the model learn beginnings/endings
    return f"^{s}$"


@dataclass
class CharBigramModel:
    """
    Character-level bigram Markov model with Laplace smoothing.
    Stores counts for transitions prev_char -> next_char.
    """
    counts: Dict[str, Counter]
    total_out: Dict[str, int]
    vocab: set

    def log_prob(self, name: str, alpha: float = 1.0) -> float:
        """
        Log-likelihood of a name under this model with Laplace smoothing.
        alpha = smoothing strength (1.0 is standard Laplace).
        """
        s = add_boundaries(normalize_name(name))
        logp = 0.0
        V = len(self.vocab) if self.vocab else 1

        for i in range(len(s) - 1):
            prev_c = s[i]
            next_c = s[i + 1]

            c = self.counts.get(prev_c, Counter()).get(next_c, 0)
            denom = self.total_out.get(prev_c, 0)

            # Laplace smoothing: (c + alpha) / (denom + alpha*V)
            p = (c + alpha) / (denom + alpha * V)
            logp += math.log(p)

        return logp


def train_models(
    dev_csv_path: str,
    surname_col: int = 0,
    label_col: int = 1,
) -> Dict[str, CharBigramModel]:
    """
    Train one CharBigramModel per label (nationality).
    """
    # Temporary: raw counts per label
    label_counts: Dict[str, Dict[str, Counter]] = defaultdict(lambda: defaultdict(Counter))
    label_total_out: Dict[str, Dict[str, int]] = defaultdict(lambda: defaultdict(int))
    label_vocab: Dict[str, set] = defaultdict(set)

    with open(dev_csv_path, newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        for row in reader:
            if not row or len(row) <= max(surname_col, label_col):
                continue

            surname = row[surname_col]
            label = row[label_col].strip()

            s = add_boundaries(normalize_name(surname))
            for i in range(len(s) - 1):
                prev_c = s[i]
                next_c = s[i + 1]
                label_counts[label][prev_c][next_c] += 1
                label_total_out[label][prev_c] += 1
                label_vocab[label].add(next_c)

    models: Dict[str, CharBigramModel] = {}
    for label in label_counts:
        models[label] = CharBigramModel(
            counts=label_counts[label],
            total_out=label_total_out[label],
            vocab=label_vocab[label],
        )

    return models


def predict_markov(
    surname: str,
    models: Dict[str, CharBigramModel],
    alpha: float = 1.0,
) -> Tuple[str, Dict[str, float]]:
    """
    Predict label with the highest log probability.
    Returns (best_label, {label: logp}).
    """
    scores = {label: model.log_prob(surname, alpha=alpha) for label, model in models.items()}
    best_label = max(scores, key=scores.get)
    return best_label, scores