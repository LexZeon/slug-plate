"""Looks for signs that the listings are out of date.

Writes what it finds to issue.md. Writes nothing when all is well. It never changes a listing:
a person reads the source first, because a wrong time sends someone hungry across town.
"""
import datetime
import json
import re
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).parent
FOOD_BANK = "https://www.thefoodbank.org/food-distribution-nutrition-education-locations-times/"
UCSC = "https://basicneeds.ucsc.edu/food-security/on-campus/"
CALENDAR = re.compile(r"https://www\.thefoodbank\.org/wp-content/uploads/[\w/.-]*Calendar[\w.-]*\.pdf", re.I)
MODIFIED = re.compile(r"last modified:\s*([A-Z][a-z]{2} \d{1,2}, \d{4})", re.I)
RECHECK_DAYS = 25


def fetch(url):
    """Returns (status, text). Status 0 means no answer after two tries."""
    request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (slug-plate link check)"})
    for _ in range(2):
        try:
            with urllib.request.urlopen(request, timeout=20) as answer:
                return answer.status, answer.read(3_000_000).decode("utf8", "replace")
        except urllib.error.HTTPError as error:
            if error.code < 500:
                return error.code, ""
            status = error.code
        except (OSError, ValueError):
            status = 0
    return status, ""


def find_problems(page, known, answers, today):
    found = []
    text = answers[FOOD_BANK][1]
    calendars = sorted(set(CALENDAR.findall(text)))
    if not calendars:
        found.append(f"No calendar link could be read on the [food bank page]({FOOD_BANK}). Look at it by hand.")
    for link in calendars:
        if link != known["food_bank_calendar"]:
            found.append(f"The food bank posted a new calendar: {link}")

    date = MODIFIED.search(answers[UCSC][1])
    if not date:
        found.append(f"No date could be read on the [UCSC page]({UCSC}). Look at it by hand.")
    elif date[1] != known["ucsc_page_modified"]:
        found.append(f"The [UCSC page]({UCSC}) changed on {date[1]}. Listings use {known['ucsc_page_modified']}.")

    for url, (status, _) in sorted(answers.items()):
        # 202, 401, 403 and 429 mean the site turns robots away, not that the page is gone.
        if url not in (FOOD_BANK, UCSC) and status not in (200, 202, 401, 403, 429):
            found.append(f"This source did not open ({status or 'no answer'}): {url}")

    checked = datetime.date.fromisoformat(re.search(r"const CHECKED='([\d-]+)'", page)[1])
    if (today - checked).days >= RECHECK_DAYS:
        found.append(f"Everything was last checked on {checked}. Food bank listings disappear 31 days after that.")
    return found


def main():
    page = (HERE / "index.html").read_text(encoding="utf8")
    known = json.loads((HERE / "sources.json").read_text(encoding="utf8"))
    urls = set(re.findall(r"\b[uh]:'(https://[^']+)'", page)) | {FOOD_BANK, UCSC}
    with ThreadPoolExecutor(8) as pool:
        answers = dict(zip(sorted(urls), pool.map(fetch, sorted(urls))))
    for url, (status, _) in sorted(answers.items()):
        print(status, url)

    found = find_problems(page, known, answers, datetime.date.today())
    print(f"{len(found)} found")
    if found:
        lines = "\n".join(f"- {item}" for item in found)
        (HERE / "issue.md").write_text(
            f"{lines}\n\nHow to update the listings is in the README, under Keeping it true.\n", encoding="utf8")
        print(lines)


if __name__ == "__main__":
    main()
