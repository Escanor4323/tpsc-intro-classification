import argparse
import csv

from section_b import run as run_section_b
from markov_model import train_models, predict_markov


def run_markov(dev_file: str, input_file: str, output_file: str, alpha: float = 1.0):
    models = train_models(dev_file, surname_col=0, label_col=1)

    with open(input_file, newline="", encoding="utf-8") as infile:
        reader = csv.reader(infile)

        with open(output_file, "w", newline="", encoding="utf-8") as outfile:
            writer = csv.writer(outfile)
            writer.writerow(["surname", "predicted_nationality_markov"])

            for row in reader:
                if not row:
                    continue
                surname = row[0]
                pred, _scores = predict_markov(surname, models, alpha=alpha)
                writer.writerow([surname, pred])


def main():
    parser = argparse.ArgumentParser(description="B1 Surname Nationality Runner")

    parser.add_argument(
        "--section",
        required=True,
        choices=["b", "m"],
        help="Which section to run: b=naive rules, m=markov extension"
    )

    parser.add_argument("--input", required=True, help="Input CSV (one-column surnames)")
    parser.add_argument("--output", required=True, help="Output CSV path")

    # For markov
    parser.add_argument("--dev", help="Dev CSV with surname,label columns (required for m)")
    parser.add_argument("--alpha", type=float, default=1.0, help="Laplace smoothing strength")

    args = parser.parse_args()

    if args.section == "b":
        run_section_b(args.input, args.output)

    elif args.section == "m":
        if not args.dev:
            parser.error("--dev is required when --section m")
        run_markov(args.dev, args.input, args.output, alpha=args.alpha)


if __name__ == "__main__":
    main()