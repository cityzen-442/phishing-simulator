# Phishing Awareness Quiz

A short, safe quiz that teaches you to spot phishing emails and read email headers (SPF, DKIM and DMARC). Every email and header is fake, and nothing is sent anywhere.

**Live demo:** https://cityzen-442.github.io/phishing-simulator/

## What it does

- **Part 1:** 10 sample emails, shown one at a time. Decide whether each is phishing or genuine, then read the red flags.
- **Part 2:** a short lesson on SPF, DKIM and DMARC, followed by 3 raw email headers to judge as authentic or suspicious.
- A final score with feedback.

## Files

- `index.html`: the browser quiz (no install needed)
- `emails.json`: the sample emails and headers, used by the terminal version
- `quiz.py`: the terminal version
- `test_quiz.py`: unit tests

## Run the terminal version

```
py quiz.py
```

## Run the tests

```
py -m unittest -v
```

## Key lesson

Passing SPF, DKIM and DMARC only proves a message came from that exact domain. An attacker can register a look-alike domain and pass all three checks for it. Always check the domain itself.

## Safety

All names, brands and links use reserved `.example` domains. Do not use this project to target real people without written consent.

## Author

cityzen-442 · Cyber Security | Network Engineer
