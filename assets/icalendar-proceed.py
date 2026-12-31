#!/usr/bin/env python3
"""Enrich Calend.ru iCalendar files. Yalov, 2017–2026. Public domain.
python -m pip install icalendar requests trafilatura
"""
import argparse
import re
import time
from pathlib import Path

import requests
import trafilatura
from icalendar import Calendar

BASE = "https://www.calend.ru"
FEEDS = ("wholeworld", "jew", "belorus", "russtate", "ukraine")
HOLIDAY = re.compile(r"https?://(?:www\.)?calend\.ru(/holidays/(?:\d+/)*\d+/?)")


def fetch(url):
    response = requests.get(url, timeout=25)
    response.raise_for_status()
    return response.content


def download(year):
    # Calend.ru serves a rolling file. The URL does not select the year.
    for feed in FEEDS:
        path = Path(str(year)) / f"ical-{feed}.ics"
        data = fetch(f"{BASE}/ical/{path.name}")
        events = Calendar.from_ical(data).walk("VEVENT")
        years = {event.decoded("DTSTART").year for event in events}
        if years != {year}:
            raise ValueError(f"{path.name}: expected {year}, got {sorted(years)}")
        path.parent.mkdir(exist_ok=True)
        path.write_bytes(data)
        print(path, len(events))


def description(url, cache):
    if cache.exists():
        text = cache.read_text(encoding="utf-8").strip()
        if text and text != "None":
            return text
    time.sleep(0.5)
    text = trafilatura.extract(fetch(url))
    if not text:
        raise ValueError("empty article")
    text = re.sub(r"(?m)^Фото: .+, .+$", "", text).strip()
    if not text or text == "None":
        raise ValueError("empty description")
    cache.parent.mkdir(exist_ok=True)
    cache.write_text(text, encoding="utf-8")
    return text


def proceed(path):
    cal = Calendar.from_ical(path.read_bytes())
    events = cal.walk("VEVENT")
    if not events:
        raise ValueError(f"No events in {path}")
    name = re.fullmatch(r"Calend\.ru - (.+) (\d{4})", str(cal.get("X-WR-CALNAME", "")))
    if name:
        cal["X-WR-CALNAME"] = f"{name[1]}'{name[2]}"
    updated = 0
    for i, event in enumerate(events, 1):
        print(f"{i}/{len(events)}", event.get("SUMMARY", ""))
        link = str(event.get("COMMENT") or event.get("URL") or "").strip()
        match = HOLIDAY.fullmatch(link.replace(BASE + "https://", "https://"))
        if not match:
            print("  No Calend.ru holiday link, keeping original")
            continue
        url = BASE + match[1]
        key = match[1].strip("/").replace("/", "-")
        try:
            text = description(url, path.parent / "fetched" / (key + ".txt"))
        except (requests.RequestException, ValueError) as error:
            print("  Keeping original:", error)
            continue
        event.pop("DESCRIPTION", None)
        event.add("DESCRIPTION", url + "\n" + text)
        updated += 1
    output = path.with_name(path.stem + "-out.ics")
    output.write_bytes(cal.to_ical())
    print(f"{output}: updated {updated}/{len(events)}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="*", type=Path, help="ICS files or folders")
    parser.add_argument("-d", "--download", type=int, metavar="YEAR",
                        help="download all five calendars and check their year")
    args = parser.parse_args()
    if args.download is not None:
        try:
            download(args.download)
        except (requests.RequestException, ValueError, KeyError) as error:
            parser.error(str(error))
        return
    if not args.files:
        parser.error("provide an ICS file, folder or --download YEAR")
    for path in args.files:
        if path.is_dir():
            files = sorted(p for p in path.glob("*.ics")
                           if p.is_file() and not p.name.endswith("-out.ics"))
        else:
            if not path.is_file():
                path = Path(str(path) + ".ics")
            files = [path] if path.is_file() and path.suffix.lower() == ".ics" else []
        if not files:
            parser.error(f"No ICS files found: {path}")
        for source in files:
            proceed(source)


if __name__ == "__main__":
    main()
