"""Build the palegreenpants.com pages: a home page, and a support page and privacy policy for each app.

usage: python3 build.py      (writes the HTML next to this file; GitHub Pages serves the repository as is)
"""
import html
import os

HERE = os.path.dirname(os.path.abspath(__file__))
EMAIL = "support@palegreenpants.com"
UPDATED = "December 7, 2026"
CHURCH = "Any mistakes in this app are mine, the developer's, and do not reflect on the Catholic Church."

ON_DEVICE = "Everything you save in the app ({saved}) stays on your device. It is not sent to me or to anyone else. Deleting the app deletes it."
REPORT = ("If you tap <strong>Report an error</strong>, the app opens an email to me in your own email app. Before you send it you "
          "can see everything it contains: your message, the app version, your device model and system version, and the screen "
          "or passage you were looking at. I use these emails only to fix mistakes and reply to you.")

APPS = [
    dict(slug="rosary", name="The Rosary",
         tagline="Pray the Rosary, with the mysteries, meditations, audio and reminders.",
         saved="your settings, reminders and prayer history",
         catholic=True, report=True,
         services=[
             "Rosary videos play from YouTube in its privacy-enhanced (no-cookie) player, and video thumbnails load from "
             "YouTube. When you watch, YouTube (Google) receives your device's IP address and the usual information a "
             "browser sends, under <a href=\"https://policies.google.com/privacy\">Google's privacy policy</a>.",
             "Links to Church documents open on vatican.va in your browser.",
             "Reminders are notifications scheduled on your device; nothing is sent anywhere to deliver them.",
             "The audio Rosary uses the voices built into your device.",
         ]),
    dict(slug="mass", name="The Mass",
         tagline="Follow the Mass: the parts of the Mass explained, the day's readings and the liturgical calendar.",
         saved="your settings and reminders",
         catholic=True, report=True,
         services=[
             "The readings and calendar are built into the app and work offline.",
             "Links to the U.S. bishops' daily readings open on bible.usccb.org in your browser.",
             "Reminders are notifications scheduled on your device; nothing is sent anywhere to deliver them.",
         ]),
    dict(slug="bible-study", name="Bible Study",
         tagline="Read the Douay-Rheims and the World English Bible, with Haydock's commentary, cross-references, maps, a timeline and a dictionary.",
         saved="your highlights, notes, bookmarks and settings",
         catholic=True, report=True,
         services=[
             "Pictures of places and books load from Wikimedia Commons (upload.wikimedia.org), which receives your device's "
             "IP address when a picture loads, under the "
             "<a href=\"https://foundation.wikimedia.org/wiki/Policy:Privacy_policy\">Wikimedia privacy policy</a>.",
             "Maps come from Apple Maps on iPhone and iPad, and from OpenFreeMap (OpenStreetMap data) on Android. The map "
             "service receives the area of the map being shown, not your location: the app never asks for your location.",
             "Reading aloud uses the voices built into your device.",
         ]),
    dict(slug="workout", name="Workout",
         tagline="Plan your training, log each workout, and track your progress and body weight, with a rest timer and exercise videos.",
         saved="your workouts, schedule, history, body weight and settings",
         catholic=False, report=False,
         services=[
             "Exercise videos open on YouTube, under <a href=\"https://policies.google.com/privacy\">Google's privacy policy</a>.",
             "The rest timer's alerts are notifications scheduled on your device; nothing is sent anywhere to deliver them.",
             "If you make a backup, the app saves it as a file wherever you choose, such as Files or iCloud Drive. "
             "It goes nowhere else.",
         ]),
    dict(slug="classic-audio-books", name="Classic Audio Books",
         tagline="Over 20,000 free audiobooks read by LibriVox volunteers, with recommendations, downloads, bookmarks, a sleep timer and playback speed.",
         saved="your library, listening history, bookmarks, downloads and settings",
         catholic=False, report=True, updated="December 31, 2026",
         report_help="Something wrong? In the app, open the <strong>Me</strong> tab and tap <strong>Report an Error</strong>.",
         report_privacy=("If you tap <strong>Report an Error</strong>, the app opens an email to me in your own email app. Before you "
                         "send it you can see everything it contains: your message, the app version, your system version, and the "
                         "book you were looking at, if any. I use these emails only to fix mistakes and reply to you."),
         children="The app collects no information from anyone, including children. The catalog is a general library of older "
                  "books, and some are written for adults.",
         services=[
             "Searches, book details, covers and audio come from the Internet Archive (archive.org). It receives what you search "
             "for, which books you open, play or download, and your device's IP address, under the "
             "<a href=\"https://archive.org/about/terms.php\">Internet Archive's terms and privacy policy</a>.",
             "Recommendations are chosen on your device. To find books to choose from, the app searches archive.org for the "
             "authors, subjects and genres you like. Your listening history itself is not sent.",
             "Narrators, genres and links to the text come from librivox.org, which receives the title of the book you open and "
             "your device's IP address.",
             "Links to LibriVox, the Internet Archive and book texts open in your browser.",
         ]),
    dict(slug="st-susanna", name="St. Susanna",
         tagline="The St. Susanna parish website, stsusanna.org, in tabs for your phone: Home, Mass Times, Bulletin, Events and Livestream.",
         saved="nothing beyond what your browser would keep for the website",
         catholic=False, report=False,
         services=[
             "The app shows pages from stsusanna.org. That website receives your device's IP address and the usual "
             "information a browser sends, as it would in any browser, and its own policies apply to it.",
         ]),
]

STYLE = """
:root { --green: #6f9f72; --green-soft: #e8f1e6; --ink: #1d2420; --muted: #5c665f; --bg: #fbfcfa; --card: #ffffff; --line: #dde5db; }
@media (prefers-color-scheme: dark) {
  :root { --green: #9cc79e; --green-soft: #1e2a20; --ink: #e9eee8; --muted: #a6b0a7; --bg: #121513; --card: #1a1e1b; --line: #2b322c; }
}
* { box-sizing: border-box; }
body { margin: 0; background: var(--bg); color: var(--ink); font: 17px/1.6 -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; }
main { max-width: 680px; margin: 0 auto; padding: 32px 20px 64px; }
a { color: var(--green); }
header { display: flex; align-items: center; gap: 10px; margin-bottom: 28px; }
header a { text-decoration: none; color: var(--ink); font-weight: 650; letter-spacing: 0.2px; }
.dot { width: 14px; height: 14px; border-radius: 50%; background: var(--green); display: inline-block; }
h1 { font-size: 30px; line-height: 1.2; margin: 0 0 8px; }
h2 { font-size: 20px; margin: 32px 0 8px; }
p, li { color: var(--ink); }
.lead { color: var(--muted); font-size: 18px; margin-top: 0; }
.muted { color: var(--muted); font-size: 15px; }
.apps { list-style: none; padding: 0; margin: 24px 0 0; display: grid; gap: 12px; }
.apps li { background: var(--card); border: 1px solid var(--line); border-radius: 14px; padding: 16px 18px; }
.apps strong { font-size: 18px; }
.apps .links { margin-top: 6px; font-size: 15px; }
.apps .links a { margin-right: 14px; }
.note { background: var(--green-soft); border-radius: 12px; padding: 14px 16px; }
footer { margin-top: 48px; color: var(--muted); font-size: 14px; border-top: 1px solid var(--line); padding-top: 16px; }
"""


def page(title, body, depth):
    up = "../" * depth
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<link rel="stylesheet" href="{up}style.css">
</head>
<body>
<main>
<header><span class="dot"></span><a href="{up or './'}">Pale Green Pants</a></header>
{body}
<footer>Pale Green Pants · <a href="mailto:{EMAIL}">{EMAIL}</a></footer>
</main>
</body>
</html>
"""


def write(path, text):
    full = os.path.join(HERE, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(text)


def home():
    items = "\n".join(
        f'<li><strong>{a["name"]}</strong><br><span class="muted">{html.escape(a["tagline"])}</span>'
        f'<div class="links"><a href="{a["slug"]}/">Support</a><a href="{a["slug"]}/privacy/">Privacy</a></div></li>'
        for a in APPS)
    body = f"""<h1>Apps by Pale Green Pants</h1>
<p class="lead">Small, quiet apps made with care. No accounts, no ads, no tracking.</p>
<ul class="apps">
{items}
</ul>"""
    write("index.html", page("Pale Green Pants", body, 0))


def support(a):
    church = f'<p class="note">{CHURCH}</p>' if a["catholic"] else ""
    report = f'<p>{a["report_help"]}</p>' if a.get("report_help") else ("<p>Found a mistake in the text? In the app, tap <strong>Report an error</strong> on the screen where you "
              "saw it, or the one in the app's Settings. That way I know exactly where to look.</p>"
              if a["report"] else "")
    sources = ("<p>To see where each text in the app comes from, open <strong>Where the content comes from</strong> in "
               "the app's Settings.</p>" if a["catholic"] else "")
    body = f"""<h1>{a["name"]}</h1>
<p class="lead">{html.escape(a["tagline"])}</p>
<h2>Support</h2>
<p>Questions, problems or ideas? Email <a href="mailto:{EMAIL}?subject={html.escape(a["name"])}%20support">{EMAIL}</a>. I read every message.</p>
{report}
{sources}
{church}
<h2>Privacy</h2>
<p>{a["name"]} collects no personal data. Read the <a href="privacy/">privacy policy</a>.</p>"""
    write(f'{a["slug"]}/index.html', page(f'{a["name"]} – Support', body, 1))


def privacy(a):
    services = "\n".join(f"<li>{s}</li>" for s in a["services"])
    report = f"<h2>Error reports</h2>\n<p>{a.get('report_privacy', REPORT)}</p>" if a["report"] else ""
    body = f"""<h1>{a["name"]}: Privacy Policy</h1>
<p class="muted">Last updated {a.get("updated", UPDATED)}</p>
<p class="note"><strong>In short:</strong> {a["name"]} does not collect, store or share any personal information. There are no accounts, no ads, no analytics and no tracking.</p>
<h2>What stays on your device</h2>
<p>{ON_DEVICE.format(saved=a["saved"])}</p>
<h2>Outside services the app uses</h2>
<ul>
{services}
</ul>
<p>These services are not run by me, and I receive nothing from them.</p>
{report}
<h2>Children</h2>
<p>{a.get("children", "The app is suitable for all ages and collects no information from anyone, including children.")}</p>
<h2>Changes</h2>
<p>If this policy changes, the new version will be posted on this page with a new date.</p>
<h2>Contact</h2>
<p>Questions about privacy: <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>"""
    write(f'{a["slug"]}/privacy/index.html', page(f'{a["name"]} – Privacy Policy', body, 2))


if __name__ == "__main__":
    write("style.css", STYLE.lstrip())
    write("CNAME", "palegreenpants.com\n")
    write(".nojekyll", "")
    home()
    for a in APPS:
        support(a)
        privacy(a)
    print("built", 1 + 2 * len(APPS), "pages")
