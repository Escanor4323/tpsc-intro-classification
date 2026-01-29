import csv
import re
import unicodedata


def predict_nationality(surname: str) -> str:
    s = normalize_name(surname)

    #Japanese
    if re.search(r"(sawa|zawa|yama|moto|kawa|gawa|saki|zaki|mura|naka|shima|tani|hara|kura|kami|mari|yoshi|iro|aida|ida|oda|uda|shi|wano)$", s):
        return "Japanese"

    # Irish / Scottish
    # O'Riordan style
    if re.search(r"^o'", s):
        return "Irish"
    # Mc/Mac prefixes
    if re.search(r"^(mc|mac)", s):
        return "Irish/Scottish"

    # Greek
    if re.search(r"(opoulos|idis|iadis|akis|atos|idis|ides)$", s):
        return "Greek"
    if re.search(r"(os|is|as)$", s) and len(s) >= 6:
        return "Greek"

    # Italian
    if re.search(r"(ini|elli|etti|otti|ucci|acci|anza|enzo|one|oni|ina|ano|aro|eri)$", s):
        return "Italian"
    if re.search(r"(tt|ll|ss|cc|nn|mm|rr)", s) and re.search(r"[aeiou]$", s):
        return "Italian"
    if re.search(r"(i|o|a|e)$", s) and re.search(r"(v|ld|gl|gn|tt|zz)", s):
        return "Italian"

    #Spanish / Portuguese
    if re.search(r"ez$", s):
        return "Spanish"
    if re.search(r"(es|os)$", s) and re.search(r"(al|el|ar|er|or)", s):
        return "Spanish/Portuguese"

    #Russian / Slavic
    if re.search(r"(ov|ova|ev|eva|in|ina|sky|ski|ska|skaya)$", s):
        return "Russian/Slavic"

    #German
    if re.search(r"(meyer|mayer|sch|mann|berg|stein|bauer|kauf|heimer|neider|schmidt)$", s):
        return "German"

    # French
    if re.search(r"(eau|eux|ier|ette|ot|on|aux|ard|bert)$", s):
        return "French"
    if re.search(r"levy$", s):
        return "French"



    #Chinese / East Asian
    if re.fullmatch(r"[a-z]{1,2}", s):
        return "Chinese/East Asian"

    # Irish
    if re.search(r"(son|ham|ingham|ton)$", s):
        return "English/Scottish"

    return "Unknown"

def normalize_name(surname: str) -> str:
    s = surname.strip().lower()

    s = unicodedata.normalize("NFKD", s)
    s = "".join(ch for ch in s if not unicodedata.combining(ch))

    # Normalize apostrophes to plain
    s = s.replace("’", "'").replace("`", "'")

    return s


def run(input_file: str, output_file: str) -> None:
    """
    Run Section B:
    Reads surnames from input_file and writes predictions to output_file.
    """
    with open(input_file, newline="", encoding="utf-8") as infile:
        reader = csv.reader(infile)

        with open(output_file, "w", newline="", encoding="utf-8") as outfile:
            writer = csv.writer(outfile)
            writer.writerow(["surname", "predicted_nationality"])

            for row in reader:
                if not row:
                    continue
                surname = row[0]
                nationality = predict_nationality(surname)
                writer.writerow([surname, nationality])