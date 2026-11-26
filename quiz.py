import json
import random
from pathlib import Path

DATA_FILE = "emails.json"

PHISHING_YES = {"p", "phish", "phishing"}
PHISHING_NO = {"g", "genuine", "legit"}
AUTHENTIC_YES = {"a", "authentic"}
AUTHENTIC_NO = {"s", "suspicious"}


def load_data(filename=DATA_FILE):
    """Read the sample emails and header samples from the JSON file."""
    path = Path(__file__).parent / filename
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def parse_answer(text, yes_words, no_words):
    """Turn typed text into True, False or None, given which words mean what."""
    text = text.strip().lower()
    if text in yes_words:
        return True
    if text in no_words:
        return False
    return None


def is_correct(user_says_yes, answer_key):
    """True if the user's answer matches the answer key."""
    return user_says_yes == answer_key


def score_round(answers, keys):
    """Count how many answers match their keys."""
    return sum(is_correct(a, k) for a, k in zip(answers, keys))


def ask(prompt, yes_words, no_words):
    """Keep asking until the user types a valid answer."""
    while True:
        answer = parse_answer(input(prompt), yes_words, no_words)
        if answer is not None:
            return answer
        print(f"Please type one of: {', '.join(sorted(yes_words))} or {', '.join(sorted(no_words))}")


def show_email(email, number, total):
    print()
    print("=" * 60)
    print(f"Email {number} of {total}")
    print("=" * 60)
    print(f"From:     {email['sender']}")
    if "reply_to" in email:
        print(f"Reply-To: {email['reply_to']}")
    print(f"Subject:  {email['subject']}")
    print()
    print(email["body"])
    for url in email["links"]:
        print(f"\n[Link goes to: {url}]")
    print()


def show_feedback(correct, key_text, clues, explanation):
    print()
    print("CORRECT!" if correct else "NOT QUITE.")
    print(f"This one is {key_text}.")
    if clues:
        print("Reasons:")
        for clue in clues:
            print(f"  - {clue}")
    print(f"\nWhy: {explanation}")


def run_email_round(emails):
    print("\nPART 1: READING EMAILS")
    emails = list(emails)
    random.shuffle(emails)
    score = 0
    for number, email in enumerate(emails, start=1):
        show_email(email, number, len(emails))
        said_phishing = ask("Is this (p)hishing or (g)enuine? ", PHISHING_YES, PHISHING_NO)
        correct = is_correct(said_phishing, email["is_phishing"])
        if correct:
            score += 1
        key = "PHISHING" if email["is_phishing"] else "GENUINE"
        show_feedback(correct, key, email["clues"], email["explanation"])
        input("\nPress Enter for the next email...")
    return score, len(emails)


def show_header_lesson():
    print("\nPART 2: READING EMAIL HEADERS")
    print("""
Three checks appear in a raw email header:

  SPF    - is this server allowed to send mail for that domain?
  DKIM   - was the message signed, and does the signature still match?
  DMARC  - what should happen if SPF or DKIM fails, and do the domains line up?

A PASS on all three only proves the message came from that exact domain.
It does NOT prove the sender is who they claim to be, since an attacker
can register their own look-alike domain and pass all three checks for it.
""")
    input("Press Enter to try some real headers...")


def run_header_round(headers):
    headers = list(headers)
    random.shuffle(headers)
    score = 0
    for number, item in enumerate(headers, start=1):
        print()
        print("=" * 60)
        print(f"Header {number} of {len(headers)}: {item['label']}")
        print("=" * 60)
        print(item["raw"])
        print()
        said_authentic = ask("Does this look (a)uthentic or (s)uspicious? ", AUTHENTIC_YES, AUTHENTIC_NO)
        is_authentic = item["verdict"] == "authentic"
        correct = is_correct(said_authentic, is_authentic)
        if correct:
            score += 1
        key = "AUTHENTIC" if is_authentic else "SUSPICIOUS"
        show_feedback(correct, key, [], item["explanation"])
        input("\nPress Enter for the next header...")
    return score, len(headers)


def rating(score, total):
    percent = score / total
    if percent == 1:
        return "Perfect. You would make a good analyst."
    if percent >= 0.8:
        return "Strong. You spot most attacks."
    if percent >= 0.6:
        return "Decent, but review the explanations above."
    return "Keep practicing. Slow down and check sender, links and pressure."


def main():
    print("PHISHING AWARENESS QUIZ")
    print("All emails and headers here are fake and safe. Nothing is sent anywhere.")

    data = load_data()
    email_score, email_total = run_email_round(data["emails"])

    show_header_lesson()
    header_score, header_total = run_header_round(data["headers"])

    total_score = email_score + header_score
    total_questions = email_total + header_total

    print()
    print("=" * 60)
    print(f"Emails:  {email_score}/{email_total}")
    print(f"Headers: {header_score}/{header_total}")
    print(f"Overall: {total_score}/{total_questions}")
    print(rating(total_score, total_questions))


if __name__ == "__main__":
    main()