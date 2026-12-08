# -*- coding: utf-8 -*-
"""B-Studio's boards: thonly.com (read-only), its /alerts page, and B-Studio's MCP App inside a person's agent.

Read by build-boards.py, which writes the files and canvas.json. The spec these follow is private;
where a drawing and MA memory disagree, memory is canonical. Every name here is made up and every price is a stand-in.
The Khmer is OURS and UNREVIEWED; every Khmer board says so in its top band.

Refused in every board's text, beside build-boards.py's own list: the words that would make B-Studio a catalog or a
ranking (marketplace, listing, trending, bestseller, popular, stars, reviews, ratings, downloads/installs as counts),
the words a scan report must never say (verified, safe, secure), and "fork" (lay copy says "make your own version").
"""
import re
from brand import EMBLEM

STUDIO_BARRED = [r"marketplace", r"\blistings?\b", r"\btrending\b", r"\bbest-?sellers?\b", r"\bpopular\b", r"\bverified\b",
                 r"\bsafe\b", r"\bsecure\b", r"\bstars?\b", r"\breviews?\b", r"\bratings?\b", r"\bfork", r"\d[\d,.]*\s*[km]?\s*(downloads|installs|forks|thanks|views|buyers)\b",
                 r"\bfree\b", r"\bnew!", r"\bonly \d+ left\b"]

# ── illustration colors: drawn people and drawn sample art ONLY, never a brand neutral (phase 2 §drawing) ─────────────
ART = {"s1": "#c98b5e", "s2": "#8d5a3b", "s3": "#e2b48c", "h1": "#2a1d17", "h2": "#4a3426", "sun": "#f4a259",
       "dusk": "#7d5ba6", "hill": "#2f4858", "sea": "#5b8e9f", "leaf": "#4f7d4a", "paper": "#f3ead8", "ink": "#2b2b33",
       "red": "#c8553d", "gold": "#d9a441"}
# ─────────────────────────────────────────────────────────────────────────────────────────────────────────────────────


def sm(s):
    # a mark never breaks across lines at its hyphen (found on the phone home, 2026-12-07); text outside tags only
    s = re.sub(r"(B-(?:Studio|Skills?|Tools?|Origin|Twin|Explorer)℠?)(?![^<]*>)", r'<span class="nw">\1</span>', s)
    return s.replace("℠", '<span class="sm">℠</span>')


def face(skin, hair, top, extra="", size=40):
    """The parameterized head-and-shoulders: ground, top, skin, hair, one distinguishing piece. A drawing, never a person."""
    return ('<svg class="face" width="%d" height="%d" viewBox="0 0 40 40" aria-hidden="true"><circle cx="20" cy="20" r="20" fill="var(--surface-2)"/>'
            '<path d="M6 40c1-9 7-13 14-13s13 4 14 13z" fill="%s"/><circle cx="20" cy="17" r="8" fill="%s"/>'
            '<path d="M11.5 16c0-6 4-9 8.5-9s8.5 3 8.5 9c-2-3-5-4-8.5-4s-6.5 1-8.5 4z" fill="%s"/>%s</svg>' % (size, size, top, skin, hair, extra))


BUN = '<circle cx="20" cy="6" r="3.6" fill="%s"/>' % ART["h1"]
CAP = '<path d="M11 13c1-5 5-7 9-7s8 2 9 7z" fill="%s"/>' % ART["red"]
PONY = '<path d="M27 12c4 2 5 7 3 11-1-4-2-7-4-9z" fill="%s"/>' % ART["h2"]
PEOPLE = {
    "dara": face(ART["s1"], ART["h1"], "var(--accent)", CAP),
    "sophea": face(ART["s3"], ART["h2"], ART["dusk"], PONY),
    "lina": face(ART["s2"], ART["h1"], ART["leaf"], BUN),
    "vanna": face(ART["s3"], ART["h1"], ART["red"]),
    "you": face(ART["s1"], ART["h2"], "var(--ink-faint)"),
    "thonly": ('<svg class="face" width="40" height="40" viewBox="0 0 40 40" aria-hidden="true"><circle cx="20" cy="20" r="20" fill="var(--ink)"/>'
               '<text x="20" y="25.5" text-anchor="middle" font-family="IBM Plex Sans,system-ui,sans-serif" font-size="14" font-weight="700" fill="var(--bg)">TH</text></svg>'),
}


def heart(size=22):
    """Every drawn heart is the B-Emblem (Default 5), sized at .8 of a stock heart's width."""
    return '<svg width="%d" height="%d" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="%s"/></svg>' % (int(size * .8), int(size * .8), EMBLEM)


def spot(kind):
    a, l, f, s = "var(--accent)", "var(--line-strong)", "var(--surface-2)", "var(--ink-faint)"
    d = {
        "recipe": '<rect x="9" y="3" width="30" height="34" rx="4" fill="%s" stroke="%s"/><path d="M15 11h18M15 17h18M15 23h11" stroke="%s" stroke-width="2.5" stroke-linecap="round"/>'
                  '<path d="M40 30c0-6 4-9 9-9-1 6-4 9-9 9zM40 30v6" stroke="%s" stroke-width="2" fill="%s"/>' % (f, l, a, l, a),
        "thank": '<g transform="translate(11 -1) scale(1.6)" style="color:%s"><path fill="currentColor" d="%s"/></g>' % (a, EMBLEM),
        "sig": '<rect x="5" y="9" width="34" height="24" rx="4" fill="%s" stroke="%s"/><path d="M11 25c4-9 7 2 10-4s5 3 9-1" fill="none" stroke="%s" stroke-width="2.5" stroke-linecap="round"/>'
               '<circle cx="45" cy="15" r="6" fill="none" stroke="%s" stroke-width="2.5"/><path d="M45 21v12m0-5h4m-4 4h3" stroke="%s" stroke-width="2.5" stroke-linecap="round"/>' % (f, l, a, a, a),
        "branch": '<circle cx="12" cy="8" r="5" fill="%s"/><circle cx="12" cy="33" r="5" fill="%s"/><circle cx="42" cy="18" r="5" fill="%s"/>'
                  '<path d="M12 13v15M12 22c0-5 12-4 26-4" fill="none" stroke="%s" stroke-width="2.5"/>' % (s, s, a, l),
        "agent": '<rect x="6" y="6" width="44" height="30" rx="6" fill="%s" stroke="%s"/><path d="M14 17l6 5-6 5M24 28h12" fill="none" stroke="%s" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>' % (f, l, a),
        "scan": '<rect x="8" y="4" width="28" height="33" rx="4" fill="%s" stroke="%s"/><path d="M14 12h16M14 18h16M14 24h9" stroke="%s" stroke-width="2" stroke-linecap="round"/>'
                '<circle cx="38" cy="24" r="8" fill="none" stroke="%s" stroke-width="2.5"/><path d="M44 30l6 6" stroke="%s" stroke-width="3" stroke-linecap="round"/>' % (f, l, s, a, a),
        "draw": '<circle cx="28" cy="20" r="15" fill="%s" stroke="%s"/><path d="M28 20l9-6M28 20V8" stroke="%s" stroke-width="2.5" stroke-linecap="round"/><circle cx="28" cy="20" r="3" fill="%s"/>' % (f, l, a, a),
        "phone": '<rect x="17" y="2" width="22" height="36" rx="5" fill="%s" stroke="%s"/><circle cx="40" cy="9" r="5" fill="%s"/>' % (f, l, a),
        "film": '<rect x="6" y="12" width="44" height="26" rx="3" fill="%s" stroke="%s"/><path d="M6 12l8-8h36l-8 8" fill="%s"/><path d="M16 4l-4 8M28 4l-4 8M40 4l-4 8" stroke="%s" stroke-width="2.5"/>' % (f, l, a, f),
        "voice": '<path d="M6 20h4M14 12v16M20 6v28M26 14v12M32 9v22M38 16v8M44 12v16M50 20h2" stroke="%s" stroke-width="3" stroke-linecap="round"/>' % a,
        "fam": '<circle cx="20" cy="13" r="7" fill="%s"/><path d="M8 36c0-10 6-14 12-14s12 4 12 14z" fill="%s"/><circle cx="39" cy="20" r="5" fill="%s"/><path d="M31 36c0-7 4-10 8-10s8 3 8 10z" fill="%s"/>' % (a, a, s, s),
        "app": '<rect x="18" y="2" width="20" height="36" rx="5" fill="%s" stroke="%s"/><rect x="22" y="9" width="12" height="5" rx="2" fill="%s"/><rect x="22" y="17" width="12" height="9" rx="2" fill="%s"/>' % (f, l, a, s),
        "web": '<rect x="4" y="5" width="48" height="32" rx="4" fill="%s" stroke="%s"/><path d="M4 13h48" stroke="%s"/><circle cx="9" cy="9" r="1.6" fill="%s"/><rect x="10" y="18" width="20" height="5" rx="2" fill="%s"/><path d="M10 29h34" stroke="%s" stroke-width="2.5" stroke-linecap="round"/>' % (f, l, l, a, a, s),
        "art": '<path d="M8 32c8-18 18-4 26-14s12 2 16-6" fill="none" stroke="%s" stroke-width="5" stroke-linecap="round"/><circle cx="44" cy="30" r="5" fill="%s"/>' % (a, s),
        "music": '<path d="M20 30V8l22-4v22" fill="none" stroke="%s" stroke-width="2.5"/><circle cx="16" cy="30" r="5" fill="%s"/><circle cx="38" cy="26" r="5" fill="%s"/>' % (l, a, a),
        "game": '<rect x="6" y="11" width="44" height="22" rx="11" fill="%s" stroke="%s"/><path d="M16 22h8M20 18v8" stroke="%s" stroke-width="2.5" stroke-linecap="round"/><circle cx="36" cy="20" r="2.4" fill="%s"/><circle cx="41" cy="25" r="2.4" fill="%s"/>' % (f, l, a, a, s),
        "lesson": '<path d="M6 8c8-3 15-2 22 3 7-5 14-6 22-3v26c-8-3-15-2-22 3-7-5-14-6-22-3z" fill="%s" stroke="%s"/><path d="M28 11v26" stroke="%s" stroke-width="2"/>' % (f, l, a),
        "bell": '<path d="M28 6c-7 0-11 5-11 12v8l-4 5h30l-4-5v-8c0-7-4-12-11-12z" fill="%s" stroke="%s"/><path d="M24 34a4 4 0 0 0 8 0" fill="none" stroke="%s" stroke-width="2.5"/><circle cx="38" cy="9" r="5" fill="%s"/>' % (f, l, l, a),
    }[kind]
    return '<svg class="spot" width="56" height="40" viewBox="0 0 56 40" aria-hidden="true">%s</svg>' % d


def card(sp, h, p):
    return '<div class="card">%s<h2>%s</h2><p>%s</p></div>' % (spot(sp), h, p)


# ── drawn samples: what a B-Skill made for its maker (all AI-made in the story, so each says so) ─────────────────────
def sample(kind, h=150):
    if kind == "film":
        art = ('<rect width="390" height="160" fill="%s"/><circle cx="270" cy="78" r="34" fill="%s"/><rect y="98" width="390" height="62" fill="%s"/>'
               '<path d="M0 104 60 70l40 24 70-46 80 56 60-30 80 40v42H0z" fill="%s"/><path d="M120 108h40v-30l20-14 20 14v30h40" fill="%s"/>'
               % (ART["dusk"], ART["sun"], ART["sea"], ART["hill"], ART["ink"]))
    elif kind == "art":
        art = ('<rect width="390" height="160" fill="%s"/><path d="M30 120c60-90 120-10 170-60s110 30 160-20" fill="none" stroke="%s" stroke-width="18" stroke-linecap="round"/>'
               '<path d="M40 60c50 20 90-30 150 0" fill="none" stroke="%s" stroke-width="10" stroke-linecap="round"/><circle cx="300" cy="110" r="22" fill="%s"/>'
               % (ART["paper"], ART["red"], ART["leaf"], ART["gold"]))
    elif kind == "voice":
        bars = "".join('<rect x="%d" y="%d" width="7" height="%d" rx="3.5" fill="var(--accent)"/>' % (24 + i * 12, 80 - hh // 2, hh)
                       for i, hh in enumerate([10, 24, 40, 60, 34, 70, 50, 22, 44, 80, 56, 30, 64, 40, 18, 36, 58, 26, 12, 30, 48, 20, 34, 14, 8, 20, 30]))
        art = '<rect width="390" height="160" fill="var(--surface-2)"/>%s' % bars
    else:  # app
        art = ('<rect width="390" height="160" fill="var(--surface-2)"/><rect x="150" y="14" width="90" height="146" rx="14" fill="var(--bg)" stroke="var(--line-strong)"/>'
               '<rect x="162" y="34" width="66" height="10" rx="5" fill="var(--accent)"/><rect x="162" y="54" width="50" height="8" rx="4" fill="var(--line-strong)"/>'
               '<rect x="162" y="72" width="66" height="40" rx="8" fill="var(--wash)"/>')
    return '<svg class="sample" viewBox="0 0 390 160" preserveAspectRatio="xMidYMid slice" style="height:%dpx" aria-label="A drawn sample">%s</svg>' % (h, art)


def ai_line(t):
    return '<p class="ai">%s</p>' % t("The maker says this B-Skill made it. Made with AI, signed by the maker.", "អ្នកបង្កើតនិយាយថា B-Skill នេះបានធ្វើវា។ ធ្វើដោយ AI ចុះហត្ថលេខាដោយអ្នកបង្កើត។")


def kind(t, k):
    return '<span class="kind">%s</span>' % {"skill": t("skill", "ជំនាញ"), "prompt": t("prompt", "សេចក្តីណែនាំ"), "agent": t("agent", "ភ្នាក់ងារ")}[k]


def deal(t, d, price=None):
    if d == "after":
        return '<span class="deal">%s</span>' % t("Thank After", "អរគុណក្រោយ")
    return '<span class="deal price">%s</span>' % price


def result(t, who, name, k, d, line, price=None):
    return ('<div class="res">%s<div><div class="rn mono">%s</div><div class="rl">%s</div><div class="rm">%s%s</div></div></div>'
            % (PEOPLE[who].replace('width="40" height="40"', 'width="34" height="34"'), name, line, kind(t, k), deal(t, d, price)))


def makes(t):
    """What B-Skills make: words and drawings, never a pick of anyone's B-Skill (no front-page selections, paper §8.1)."""
    items = [("app", t("Whole apps", "កម្មវិធីទាំងមូល")), ("web", t("Websites", "គេហទំព័រ")), ("art", t("Art in your style", "សិល្បៈតាមរបៀបរបស់អ្នក")),
             ("music", t("Music", "តន្ត្រី")), ("game", t("Games", "ហ្គេម")), ("lesson", t("Lessons", "មេរៀន")), ("film", t("Films", "ខ្សែភាពយន្ត")), ("voice", t("Your own voice", "សំឡេងផ្ទាល់ខ្លួន"))]
    return ('<p class="sh">%s</p><div class="makes">%s</div>' % (t("What a B-Skill can make", "អ្វីដែល B-Skill អាចបង្កើតបាន"),
            "".join('<div class="mk">%s<span>%s</span></div>' % (spot(k), w) for k, w in items)))


def search(t, q=""):
    ph = t("What do you want to make?", "តើអ្នកចង់បង្កើតអ្វី?")
    return ('<div class="search"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true">'
            '<circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/></svg><span class="%s">%s</span></div>' % ("q" if q else "ph", q or ph))


def install_box(t, name):
    return ('<p class="sh">%s</p><div class="code">%s</div>'
            % (t("Get it with your agent", "យកវាតាមភ្នាក់ងាររបស់អ្នក"), t("Install %s" % name, "ដំឡើង %s" % name)))


def h3qr(t, handle, first):
    return ('<div class="thank">%s<div><div class="t"><b>H3QR</b> %s</div><div class="s">%s</div></div></div>'
            % (QR, handle, t("Scan to thank %s, the person, with your own press." % first, "ស្កេនដើម្បីអរគុណ %s ដោយការចុចផ្ទាល់ខ្លួនរបស់អ្នក។" % first)))


def _qr():
    cells, n, u, x = [], 21, 4, 11
    for r in range(n):
        for c in range(n):
            x = (x * 1103515245 + 12345) & 0x7fffffff
            corner = (r < 7 and c < 7) or (r < 7 and c >= n - 7) or (r >= n - 7 and c < 7)
            if not corner and x % 100 < 46:
                cells.append('<rect x="%d" y="%d" width="4" height="4"/>' % (c * u, r * u))
    for (cx, cy) in ((0, 0), ((n - 7) * u, 0), (0, (n - 7) * u)):
        cells.append('<path fill-rule="evenodd" d="M%d %dh28v28h-28zM%d %dv20h20v-20z"/><rect x="%d" y="%d" width="12" height="12"/>' % (cx, cy, cx + 4, cy + 4, cx + 8, cy + 8))
    return '<svg class="qrs" viewBox="-4 -4 92 92" aria-label="A drawn code. It scans to nothing."><rect x="-4" y="-4" width="92" height="92" rx="8" fill="#fff"/><g fill="#14141c">%s</g></svg>' % "".join(cells)


QR = _qr()
TICK = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="var(--accent)" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>'
FILES = [("SKILL.md", "2.1 KB"), ("scripts/shots.py", "4.6 KB"), ("scripts/board.py", "3.0 KB"), ("examples/scene.md", "1.2 KB")]


def ticks(items):
    return '<ul class="ticks">%s</ul>' % "".join('<li>%s<span>%s</span></li>' % (TICK, i) for i in items)


def report(t, date=None, found=None):
    date = date or t("7 Dec 2026", "៧ ធ្នូ ២០២៦")
    fnd = ('<div class="found">%s</div>' % found) if found else ""
    tpl = ('<div class="card rep">%s<h2>%s</h2><dl class="kv"><dt>%s</dt><dd>%s</dd><dt>%s</dt><dd class="mono">%s</dd><dt>%s</dt><dd>%s</dd></dl>'
           + fnd.replace("%", "%%") + '<p class="cant"><b>%s</b> %s</p></div>')
    return (tpl
            % (spot("scan"), t("The scan report", "របាយការណ៍ពិនិត្យ"),
               t("Checked", "បានពិនិត្យ"), t("scripts, hooks, network calls, file access, and words that try to give your agent orders", "ស្គ្រីប ហុក ការហៅបណ្តាញ ការចូលប្រើឯកសារ និងពាក្យដែលព្យាយាមបញ្ជាភ្នាក់ងាររបស់អ្នក"),
               t("With", "ដោយ"), "f333/scanner 0.3",
               t("On", "នៅថ្ងៃ"), date,
               t("What it can't show:", "អ្វីដែលវាមិនអាចបង្ហាញ៖"),
               t("everything the skill may do on your computer, and instructions written inside an image. It reports; it never vouches.", "អ្វីៗទាំងអស់ដែលជំនាញនេះអាចធ្វើនៅលើកុំព្យូទ័ររបស់អ្នក និងការណែនាំដែលសរសេរនៅក្នុងរូបភាព។ វារាយការណ៍ ប៉ុន្តែមិនធានាទេ។")))


VOICE_NET = lambda t: t("<b>Network:</b> scripts/setup.py downloads an open voice model, about 4.6 GB, from its public home. Nothing is sent back.", "<b>បណ្តាញ៖</b> scripts/setup.py ទាញយកម៉ូដែលសំឡេងបើកចំហ ប្រហែល 4.6 GB ពីទីតាំងសាធារណៈរបស់វា។ គ្មានអ្វីត្រូវបានផ្ញើត្រឡប់ទេ។")


def sigsteps(t, who):
    return ticks([t("The files match the signed list", "ឯកសារត្រូវគ្នានឹងបញ្ជីដែលបានចុះហត្ថលេខា"),
                  t("The signature matches a passkey that signs as %s" % who, "ហត្ថលេខាត្រូវគ្នានឹង passkey ដែលចុះហត្ថលេខាជា %s" % who),
                  t("The record is in the public log, checked in your browser", "កំណត់ត្រាមាននៅក្នុងកំណត់ហេតុសាធារណៈ ពិនិត្យនៅក្នុងកម្មវិធីរុករករបស់អ្នក")])


def terms(t, change, sell):
    yes, no = t("yes", "បាន"), t("no", "មិនបាន")
    return ('<dl class="kv terms"><dt>%s</dt><dd>%s</dd><dt>%s</dt><dd>%s</dd></dl>'
            % (t("Make your own version", "បង្កើតកំណែផ្ទាល់ខ្លួន"), yes if change else no, t("Sell your version", "លក់កំណែរបស់អ្នក"), yes if sell else no))


APP_RESULTS = lambda t: "".join([
    result(t, "vanna", "@vanna/class-app", "skill", "after", t("Builds a whole homework app for your class, in two languages", "បង្កើតកម្មវិធីកិច្ចការផ្ទះទាំងមូលសម្រាប់ថ្នាក់របស់អ្នក ជាពីរភាសា")),
    result(t, "you", "B:7K3M-9XD2-QH4N/quiz-site", "prompt", "after", t("A quiz website from your lesson notes", "គេហទំព័រសំណួរពីកំណត់ត្រាមេរៀនរបស់អ្នក")),
    result(t, "vanna", "homecoffee/order-app", "skill", "price", t("An ordering app for a small cafe", "កម្មវិធីកម្ម៉ង់សម្រាប់ហាងកាហ្វេតូច"), "$12"),
    result(t, "dara", "@dara/village-game", "skill", "after", t("A small game set in your own village", "ហ្គេមតូចមួយនៅក្នុងភូមិរបស់អ្នកផ្ទាល់"))])


# ══ thonly.com — read-only ══════════════════════════════════════════════════════════════════════════════════════════
def T1(t):
    return ('<h1 class="disp">%s</h1><p class="lede">%s</p>%s' % (
                t("Every maker's B-Studio℠", "B-Studio℠ របស់អ្នកបង្កើតគ្រប់រូប"),
                t("People publish B-Skills℠: the prompts, skills and agents they made with AI. A B-Skill can make a whole app, a website, art in its maker's style, music, a game, a lesson or a film, so others can make the same, then make it their own.",
                  "មនុស្សផ្សព្វផ្សាយ B-Skill℠៖ សេចក្តីណែនាំ ជំនាញ និងភ្នាក់ងារដែលពួកគេបានបង្កើតជាមួយ AI។ B-Skill មួយអាចបង្កើតកម្មវិធីទាំងមូល គេហទំព័រ សិល្បៈតាមរបៀបរបស់អ្នកបង្កើត តន្ត្រី ហ្គេម មេរៀន ឬខ្សែភាពយន្ត ដើម្បីឱ្យអ្នកដទៃអាចបង្កើតដូចគ្នា រួចកែជារបស់ខ្លួន។"),
                search(t))
            + makes(t)
            + card("recipe", t("Every dish comes with its recipe", "ម្ហូបនីមួយៗមានរូបមន្តភ្ជាប់មកជាមួយ"),
                   t("A B-Skill is readable, like a recipe: see how it was made, cook it yourself, change the spices, pass it on.",
                     "B-Skill អានបាន ដូចរូបមន្ត៖ មើលថាវាធ្វើយ៉ាងដូចម្តេច ធ្វើវាដោយខ្លួនឯង ប្តូររសជាតិ ហើយបន្តវាទៅអ្នកដទៃ។"))
            + card("thank", t("Thank After, or a price", "អរគុណក្រោយ ឬមានតម្លៃ"),
                   t("Each maker chooses. Thank After: get it now, and thank the maker if it helped. A price: paid straight to the maker.",
                     "អ្នកបង្កើតម្នាក់ៗជាអ្នកជ្រើសរើស។ អរគុណក្រោយ៖ យកវាឥឡូវនេះ ហើយអរគុណអ្នកបង្កើតប្រសិនបើវាបានជួយ។ មានតម្លៃ៖ បង់ផ្ទាល់ទៅអ្នកបង្កើត។"))
            + card("sig", t("Signed, and checked in the open", "ចុះហត្ថលេខា និងពិនិត្យដោយបើកចំហ"),
                   t("Each version is signed with its maker's passkey and scanned before it's offered. The scan says what it checked, and what it can't show.",
                     "កំណែនីមួយៗចុះហត្ថលេខាដោយ passkey របស់អ្នកបង្កើត ហើយត្រូវបានពិនិត្យមុនពេលផ្តល់ជូន។ ការពិនិត្យប្រាប់ពីអ្វីដែលវាបានពិនិត្យ និងអ្វីដែលវាមិនអាចបង្ហាញ។"))
            + card("branch", t("Make your own version", "បង្កើតកំណែផ្ទាល់ខ្លួនរបស់អ្នក"),
                   t("Start from someone's B-Skill and make it yours. Give it, or sell it if their terms allow. It always shows where it came from.",
                     "ចាប់ផ្តើមពី B-Skill របស់នរណាម្នាក់ ហើយធ្វើឱ្យវាក្លាយជារបស់អ្នក។ ផ្តល់វា ឬលក់វាប្រសិនបើលក្ខខណ្ឌរបស់ពួកគេអនុញ្ញាត។ វាតែងតែបង្ហាញថាវាមកពីណា។"))
            + card("agent", t("Ask your agent", "សួរភ្នាក់ងាររបស់អ្នក"),
                   t("You read B-Studio here and use it through your coding agent. Add the B-Studio plugin, then ask it to find, install or publish.",
                     "អ្នកអាន B-Studio នៅទីនេះ ហើយប្រើវាតាមរយៈភ្នាក់ងារសរសេរកូដរបស់អ្នក។ បន្ថែម plugin B-Studio រួចសួរវាឱ្យស្វែងរក ដំឡើង ឬផ្សព្វផ្សាយ។"))
            + '<p class="sitelinks"><span class="lnk">%s</span> · <span class="lnk">%s</span> · <span class="lnk">%s</span></p>' % (
                t("THonly's own studio", "ស្ទូឌីយោផ្ទាល់របស់ THonly"), t("How the order is drawn", "របៀបចាប់ឆ្នោតលំដាប់"), t("About", "អំពី")))


def T1S(t):
    return ('<p class="eyebrow">thonly.com/THonly</p><h1 class="disp">%s</h1><p class="lede">%s</p>' % (
                t("The studio of THonly™, where its films are made", "ស្ទូឌីយោរបស់ THonly™ ជាកន្លែងដែលខ្សែភាពយន្តរបស់វាត្រូវបានបង្កើត"),
                t("Art given to the commons, co-created with Miss Aquarius℠. THonly's own B-Studio, at its own address like every maker's. The films are made here and watched at thonly.net.",
                  "សិល្បៈដែលផ្តល់ជូនសាធារណៈ បង្កើតរួមជាមួយ Miss Aquarius℠។ B-Studio ផ្ទាល់របស់ THonly នៅអាសយដ្ឋានរបស់ខ្លួន ដូចអ្នកបង្កើតគ្រប់រូប។ ខ្សែភាពយន្តត្រូវបានបង្កើតនៅទីនេះ ហើយទស្សនានៅ thonly.net។"))
            + '<div class="hero">%s</div>' % sample("film", 190)
            + '<div class="btn ghost">%s</div>' % t("Watch the films at thonly.net", "ទស្សនាខ្សែភាពយន្តនៅ thonly.net")
            + '<p class="sh">%s</p>' % t("THonly's B-Skills", "B-Skill របស់ THonly")
            + result(t, "thonly", "THonly/shot-list", "skill", "after", t("Turns a screenplay page into a shot list", "បំប្លែងទំព័ររឿងទៅជាបញ្ជីការថត"))
            + result(t, "thonly", "THonly/khmer-subtitles", "prompt", "after", t("Subtitles in Khmer and English, timed to the cut", "អក្សររត់ជាភាសាខ្មែរ និងអង់គ្លេស តាមពេលវេលានៃការកាត់"))
            + '<p class="fine">%s</p>' % t("In search, THonly takes its turn like any maker: one entry, drawn.", "នៅក្នុងការស្វែងរក THonly ទទួលវេនរបស់ខ្លួនដូចអ្នកបង្កើតណាមួយ៖ មួយធាតុ ដោយការចាប់ឆ្នោត។"))


def T1D(t):
    nav = "".join('<a%s>%s</a>' % (' class="on"' if i == 0 else "", x) for i, x in enumerate(
        [t("Search", "ស្វែងរក"), t("THonly's own studio", "ស្ទូឌីយោផ្ទាល់របស់ THonly"), t("How the order is drawn", "របៀបចាប់ឆ្នោតលំដាប់"), t("Add the plugin", "បន្ថែម plugin"), t("About", "អំពី")]))
    res = APP_RESULTS(t)
    return ('<div class="side"><nav class="nav">%s</nav><div><h1 class="disp">%s</h1><p class="lede">%s</p>%s'
            '<div class="cols" style="margin-top:20px"><div class="hero">%s</div><div>%s%s</div></div></div></div>'
            % (nav, t("Every maker's B-Studio℠", "B-Studio℠ របស់អ្នកបង្កើតគ្រប់រូប"),
               t("Prompts, skills and agents people made with AI: whole apps, websites, art, music, games, lessons and films. Make the same, then make it your own.", "សេចក្តីណែនាំ ជំនាញ និងភ្នាក់ងារដែលមនុស្សបានបង្កើតជាមួយ AI៖ កម្មវិធីទាំងមូល គេហទំព័រ សិល្បៈ តន្ត្រី ហ្គេម មេរៀន និងខ្សែភាពយន្ត។ បង្កើតដូចគ្នា រួចកែជារបស់អ្នក។"),
               search(t, t("an app for my class", "កម្មវិធីសម្រាប់ថ្នាក់របស់ខ្ញុំ")), sample("app", 260) + makes(t), '<p class="sh">%s</p>' % t("Today's draw", "ការចាប់ឆ្នោតថ្ងៃនេះ"), res))


def T2(t):
    return (search(t, t("a short film", "ខ្សែភាពយន្តខ្លី"))
            + '<p class="order">%s <span class="lnk">%s</span></p>' % (t("The order is drawn, the same for everyone. Nobody can pay to be first. Your search stays in this browser.", "លំដាប់ត្រូវបានចាប់ឆ្នោត ដូចគ្នាសម្រាប់គ្រប់គ្នា។ គ្មាននរណាអាចបង់ដើម្បីនៅមុខគេបានទេ។ ការស្វែងរករបស់អ្នកនៅតែក្នុងកម្មវិធីរុករកនេះ។"), t("How", "របៀប"))
            + result(t, "dara", "@dara/storyboard", "skill", "after", t("Storyboards a short film, shot by shot", "គូរផែនការខ្សែភាពយន្តខ្លី មួយរូបម្តងៗ"))
            + result(t, "lina", "@lina/film-grain", "prompt", "after", t("Gives a scene the look of old film", "ធ្វើឱ្យឈុតមួយមើលទៅដូចខ្សែភាពយន្តចាស់"))
            + result(t, "sophea", "@sophea/my-voice", "skill", "after", t("Your own voice, for your own videos", "សំឡេងផ្ទាល់ខ្លួនរបស់អ្នក សម្រាប់វីដេអូផ្ទាល់ខ្លួនរបស់អ្នក"))
            + result(t, "vanna", "homecoffee/menu-film", "skill", "price", t("A 20-second film of your menu", "ខ្សែភាពយន្ត ២០ វិនាទីអំពីម៉ឺនុយរបស់អ្នក"), "$4")
            + result(t, "dara", "@dara/title-cards", "prompt", "after", t("Title cards in two languages", "កាតចំណងជើងជាពីរភាសា"))
            + '<p class="plain">%s</p>' % t("One B-Skill from each maker, then the next round", "B-Skill មួយពីអ្នកបង្កើតម្នាក់ៗ រួចជុំបន្ទាប់"))


def T2A(t):
    return (search(t, t("an app for my class", "កម្មវិធីសម្រាប់ថ្នាក់របស់ខ្ញុំ"))
            + '<p class="order">%s <span class="lnk">%s</span></p>' % (t("The order is drawn, the same for everyone. Nobody can pay to be first.", "លំដាប់ត្រូវបានចាប់ឆ្នោត ដូចគ្នាសម្រាប់គ្រប់គ្នា។ គ្មាននរណាអាចបង់ដើម្បីនៅមុខគេបានទេ។"), t("How", "របៀប"))
            + APP_RESULTS(t)
            + '<p class="plain">%s</p>' % t("One B-Skill from each maker, then the next round", "B-Skill មួយពីអ្នកបង្កើតម្នាក់ៗ រួចជុំបន្ទាប់"))


def T2H(t):
    recent = [t("an app for my class", "កម្មវិធីសម្រាប់ថ្នាក់របស់ខ្ញុំ"), t("a short film", "ខ្សែភាពយន្តខ្លី"), t("art in my style", "សិល្បៈតាមរបៀបរបស់ខ្ញុំ")]
    return (search(t)
            + '<div class="hist"><div class="vrow"><span class="sh" style="margin:0">%s</span><span class="lnk">%s</span></div>%s<p class="fine">%s</p></div>' % (
                t("Recent searches", "ការស្វែងរកថ្មីៗ"), t("Clear", "សម្អាត"),
                "".join('<div class="hi"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="8"/><path d="M12 8v4l3 2"/></svg>%s</div>' % r for r in recent),
                t("Kept only in this browser, for you. Never sent to us.", "រក្សាទុកតែនៅក្នុងកម្មវិធីរុករកនេះ សម្រាប់អ្នក។ មិនដែលផ្ញើមកយើងទេ។")))


def T3(t):
    return (search(t, t("a lullaby in Pali", "ចម្រៀងបំពេរជាភាសាបាលី"))
            + '<h1>%s</h1><p class="lede">%s</p>' % (t("Nothing matches these words", "គ្មានអ្វីត្រូវនឹងពាក្យទាំងនេះទេ"),
                                                    t("Try other words. Each maker's B-Studio is also reachable by their name, like thonly.com/@dara.", "សាកល្បងពាក្យផ្សេង។ B-Studio របស់អ្នកបង្កើតម្នាក់ៗក៏អាចចូលបានតាមឈ្មោះរបស់ពួកគេ ដូចជា thonly.com/@dara។")))


def T4(t):
    return ('<h1>%s</h1><p class="lede">%s</p>' % (t("How the order is drawn", "របៀបចាប់ឆ្នោតលំដាប់"),
                                                  t("Search results are never ranked. Your words choose which B-Skills match; a draw puts them in order.", "លទ្ធផលស្វែងរកមិនដែលត្រូវបានចាត់ថ្នាក់ឡើយ។ ពាក្យរបស់អ្នកជ្រើសរើស B-Skill ដែលត្រូវគ្នា ការចាប់ឆ្នោតដាក់វាតាមលំដាប់។"))
            + '<div class="chain">'
            + "".join('<div class="blk"><div class="cube"></div><div class="bt"><b>%s</b><div class="s">%s</div></div></div>' % (h, p) for h, p in [
                (t("1 · The list is fixed first", "១ · បញ្ជីត្រូវបានកំណត់មុន"), t("Each day, before a public random number exists, we publish the list of who is in search: one entry per person, and one for each of our own organizations.", "ជារៀងរាល់ថ្ងៃ មុនពេលលេខចៃដន្យសាធារណៈកើតមាន យើងផ្សព្វផ្សាយបញ្ជីអ្នកដែលនៅក្នុងការស្វែងរក៖ មួយសម្រាប់មនុស្សម្នាក់ និងមួយសម្រាប់អង្គការនីមួយៗរបស់យើង។")),
                (t("2 · A number nobody controls", "២ · លេខដែលគ្មាននរណាគ្រប់គ្រង"), t("The draw uses a public random number made later by others, which nobody here controls.", "ការចាប់ឆ្នោតប្រើលេខចៃដន្យសាធារណៈ ដែលបង្កើតពេលក្រោយដោយអ្នកដទៃ ដែលគ្មាននរណាម្នាក់នៅទីនេះគ្រប់គ្រងបាន។")),
                (t("3 · People first, then their B-Skills", "៣ · មនុស្សមុន បន្ទាប់មក B-Skill របស់ពួកគេ"), t("The draw orders the people, then each person's B-Skills. Results take one from each person in turn, so having many buys nothing.", "ការចាប់ឆ្នោតរៀបលំដាប់មនុស្ស បន្ទាប់មក B-Skill របស់មនុស្សម្នាក់ៗ។ លទ្ធផលយកមួយពីមនុស្សម្នាក់ៗតាមវេន ដូច្នេះការមានច្រើនមិនបានអ្វីទេ។")),
                (t("4 · Anyone can check it", "៤ · អ្នកណាក៏អាចពិនិត្យបាន"), t("The list and the number are public, so anyone can redo the draw and get the same order we showed.", "បញ្ជី និងលេខជាសាធារណៈ ដូច្នេះអ្នកណាក៏អាចធ្វើការចាប់ឆ្នោតម្តងទៀត ហើយទទួលបានលំដាប់ដូចដែលយើងបានបង្ហាញ។"))])
            + '</div>' + '<div class="note">%s</div>' % t("Your search runs in your own browser, so we never see what you search for, and the order can never depend on who is asking.", "ការស្វែងរករបស់អ្នកដំណើរការនៅក្នុងកម្មវិធីរុករករបស់អ្នកផ្ទាល់ ដូច្នេះយើងមិនដែលឃើញអ្វីដែលអ្នកស្វែងរកទេ ហើយលំដាប់មិនអាចអាស្រ័យលើអ្នកដែលកំពុងសួរឡើយ។"))


def maker_head(t, who, name, line):
    return '<div class="maker">%s<div><div class="mn">%s</div><div class="ml">%s</div></div></div>' % (PEOPLE[who].replace('width="40" height="40"', 'width="64" height="64"'), name, line)


def T5(t):
    return (maker_head(t, "dara", t("@dara's B-Studio", "B-Studio របស់ @dara"), t("I make short films about my grandmother's village.", "ខ្ញុំធ្វើខ្សែភាពយន្តខ្លីអំពីភូមិរបស់យាយខ្ញុំ។"))
            + result(t, "dara", "@dara/storyboard", "skill", "after", t("Storyboards a short film, shot by shot", "គូរផែនការខ្សែភាពយន្តខ្លី មួយរូបម្តងៗ"))
            + result(t, "dara", "@dara/title-cards", "prompt", "after", t("Title cards in two languages", "កាតចំណងជើងជាពីរភាសា"))
            + result(t, "dara", "@dara/village-sound", "skill", "price", t("Ambient sound for a village scene", "សំឡេងបរិយាកាសសម្រាប់ឈុតភូមិ"), "$3")
            + h3qr(t, "@dara", "Dara")
            + '<p class="fine">%s</p>' % t("Dara's page on the registry: 333.eco/@dara", "ទំព័ររបស់ Dara នៅលើបញ្ជីឈ្មោះ៖ 333.eco/@dara"))


def T6(t):
    return (maker_head(t, "you", '<span class="mono">B:7K3M-9XD2-QH4N</span>', t("A B-Studio at a B:address: a maker with no @name yet.", "B-Studio នៅ B:address៖ អ្នកបង្កើតដែលមិនទាន់មាន @name។"))
            + result(t, "you", "B:7K3M-9XD2-QH4N/rain-loop", "prompt", "after", t("A calm rain loop for a study video", "សំឡេងភ្លៀងស្ងប់សម្រាប់វីដេអូរៀន"))
            + '<p class="fine">%s</p>' % t("Thanks reach this maker through your agent, with your own press.", "ការអរគុណទៅដល់អ្នកបង្កើតនេះតាមរយៈភ្នាក់ងាររបស់អ្នក ដោយការចុចផ្ទាល់ខ្លួនរបស់អ្នក។"))


def T7(t):
    return (maker_head(t, "vanna", t("homecoffee's B-Studio", "B-Studio របស់ homecoffee"), t("A coffee shop that films its own menu.", "ហាងកាហ្វេដែលថតម៉ឺនុយផ្ទាល់ខ្លួន។"))
            + result(t, "vanna", "homecoffee/menu-film", "skill", "price", t("A 20-second film of your menu", "ខ្សែភាពយន្ត ២០ វិនាទីអំពីម៉ឺនុយរបស់អ្នក"), "$4")
            + result(t, "vanna", "homecoffee/menu-art", "prompt", "after", t("Hand-drawn art for each drink", "គំនូរដៃសម្រាប់ភេសជ្ជៈនីមួយៗ"))
            + '<p class="fine">%s</p>' % t("A business's B-Studio is at its tag: thonly.com/homecoffee.", "B-Studio របស់អាជីវកម្មនៅតាមស្លាករបស់វា៖ thonly.com/homecoffee។"))


def skill_page(t, who, name, title, k, d, change, sell, smp, price=None, parent=None, extra="", rep=None, share=True):
    lin = ('<div class="lin">%s <span class="mono">%s</span></div>' % (t("Made from", "បង្កើតពី"), parent)) if parent else ""
    get = (t("Get it now. If it helped, thank the maker.", "យកវាឥឡូវនេះ។ ប្រសិនបើវាបានជួយ សូមអរគុណអ្នកបង្កើត។") if d == "after"
           else t("%s, set by the maker and paid straight to them. THonly.com never holds the money and takes no fee today." % price, "%s កំណត់ដោយអ្នកបង្កើត ហើយបង់ផ្ទាល់ទៅពួកគេ។ THonly.com មិនដែលកាន់ប្រាក់ ហើយមិនយកថ្លៃសេវាទេនាពេលនេះ។" % price))
    return ('<div class="sk"><div class="rm">%s%s<span class="ver">%s</span></div><h1 class="disp mono-h">%s</h1><p class="lede">%s</p>%s</div>'
            % (kind(t, k), deal(t, d, price), t("version 3", "កំណែ ៣"), name, title, lin)
            + '<div class="hero">%s</div>%s' % (sample(smp), ai_line(t))
            + extra
            + '<div class="card"><h2>%s</h2><p>%s</p>%s</div>' % (t("How you get it", "របៀបដែលអ្នកទទួលបានវា"), get, terms(t, change, sell))
            + install_box(t, name)
            + '<p class="sh">%s</p><div class="card src">%s</div>' % (t("Read it before you run it", "អានវាមុនពេលអ្នកដំណើរការវា"),
                "".join('<div class="file"><span class="mono">%s</span><span class="s">%s</span></div>' % f for f in FILES))
            + '<p class="sh">%s</p>%s' % (t("Signed by its maker", "ចុះហត្ថលេខាដោយអ្នកបង្កើត"), sigsteps(t, name.split("/")[0]))
            + (rep or report(t)))


def T8(t):
    return (maker_head(t, "dara", "@dara", t("I make short films about my grandmother's village.", "ខ្ញុំធ្វើខ្សែភាពយន្តខ្លីអំពីភូមិរបស់យាយខ្ញុំ។"))
            + skill_page(t, "dara", "@dara/storyboard", t("Storyboards a short film, shot by shot", "គូរផែនការខ្សែភាពយន្តខ្លី មួយរូបម្តងៗ"), "skill", "after", True, False, "film")
            + h3qr(t, "@dara", "Dara"))


def T9(t):
    return (maker_head(t, "lina", "@lina", t("I paint with a dry brush and lots of red.", "ខ្ញុំគូរដោយជក់ស្ងួត និងពណ៌ក្រហមច្រើន។"))
            + skill_page(t, "lina", "@lina/brush-style", t("Paints in Lina's brush style", "គូរតាមរបៀបជក់របស់ Lina"), "skill", "price", True, False, "art", price="$9"))


def T10(t):
    return (maker_head(t, "vanna", "@vanna", t("Teacher. I make study films for my class.", "គ្រូបង្រៀន។ ខ្ញុំធ្វើខ្សែភាពយន្តសិក្សាសម្រាប់ថ្នាក់របស់ខ្ញុំ។"))
            + skill_page(t, "vanna", "@vanna/storyboard", t("Storyboards a five-minute lesson film", "គូរផែនការខ្សែភាពយន្តមេរៀនប្រាំនាទី"), "skill", "after", True, False, "app",
                         parent="@dara/storyboard · " + t("version 2", "កំណែ ២"),
                         extra='<div class="note">%s</div>' % t("Dara's terms traveled with it: anyone may make their own version and give it on; nobody may sell one. You can thank Dara too, with your own press.",
                                                                "លក្ខខណ្ឌរបស់ Dara បានធ្វើដំណើរជាមួយវា៖ អ្នកណាក៏អាចបង្កើតកំណែផ្ទាល់ខ្លួន ហើយផ្តល់បន្តបាន គ្មាននរណាអាចលក់បានទេ។ អ្នកក៏អាចអរគុណ Dara ដោយការចុចផ្ទាល់ខ្លួនរបស់អ្នកដែរ។")))


def T11(t):
    rules = card("voice", t("Only your own voice", "តែសំឡេងផ្ទាល់ខ្លួនរបស់អ្នក"),
                 t("It learns your voice from a recording you make right then, reading a sentence it shows you. It never takes a file, a link or a clip. Adults only. Everything it makes is marked as made with AI.",
                   "វារៀនសំឡេងរបស់អ្នកពីការថតដែលអ្នកធ្វើភ្លាមៗ ដោយអានប្រយោគដែលវាបង្ហាញអ្នក។ វាមិនដែលយកឯកសារ តំណ ឬឃ្លីបទេ។ សម្រាប់មនុស្សពេញវ័យប៉ុណ្ណោះ។ អ្វីគ្រប់យ៉ាងដែលវាបង្កើតត្រូវបានសម្គាល់ថាធ្វើដោយ AI។"))
    return (maker_head(t, "sophea", "@sophea", t("I narrate my own travel videos.", "ខ្ញុំនិទានវីដេអូដំណើររបស់ខ្ញុំផ្ទាល់។"))
            + skill_page(t, "sophea", "@sophea/my-voice", t("Your own voice, for your own videos", "សំឡេងផ្ទាល់ខ្លួនរបស់អ្នក សម្រាប់វីដេអូផ្ទាល់ខ្លួនរបស់អ្នក"), "skill", "after", True, False, "voice", extra=rules, rep=report(t, found=VOICE_NET(t))))


def T12(t):
    st = ("b-skill/v1\nname: @dara/storyboard\nversion: 3\nkind: skill\ndeal: thank-after\nlicense: change-and-give\n"
          "previous: 9f2c…41ab\nfile: 3a7e…c019 SKILL.md\nfile: b81d…0e52 scripts/shots.py\nsample: 61f0…9d3a dusk.mp4")
    return ('<h1 class="mono-h">@dara/storyboard <span class="ver">%s</span></h1><p class="lede">%s</p>' % (t("version 3", "កំណែ ៣"),
                t("What Dara signed, word for word. The public log keeps its fingerprint; this page shows the text.", "អ្វីដែល Dara បានចុះហត្ថលេខា ពាក្យនីមួយៗ។ កំណត់ហេតុសាធារណៈរក្សាស្នាមម្រាមដៃរបស់វា ទំព័រនេះបង្ហាញអត្ថបទ។"))
            + '<div class="code">%s</div>' % st
            + '<dl class="kv"><dt>%s</dt><dd class="mono">e4d1 9b07 …  c2a8</dd><dt>%s</dt><dd>%s</dd><dt>%s</dt><dd class="mono">%s</dd></dl>' % (
                t("Fingerprint", "ស្នាមម្រាមដៃ"), t("Signed", "ចុះហត្ថលេខា"), t("7 Dec 2026, in the public log", "៧ ធ្នូ ២០២៦ នៅក្នុងកំណត់ហេតុសាធារណៈ"),
                t("Before it", "មុនវា"), t("version 2", "កំណែ ២"))
            + '<div class="btn ghost">%s</div>' % t("Check it yourself on B-Explorer", "ពិនិត្យវាដោយខ្លួនឯងនៅ B-Explorer"))


def T13(t):
    return ('<h1 class="mono-h">@dara/storyboard <span class="ver">%s</span></h1>' % t("version 3", "កំណែ ៣")
            + '<div class="notice">%s<div><b>%s</b><p>%s</p></div></div>' % (spot("bell"), t("A security notice on this version", "សេចក្តីជូនដំណឹងសុវត្ថិភាពលើកំណែនេះ"),
                t("From Dara, 9 Dec 2026: “The export script can write outside your project folder. Version 4 fixes it.”", "ពី Dara ថ្ងៃទី ៩ ធ្នូ ២០២៦៖ «ស្គ្រីបនាំចេញអាចសរសេរនៅក្រៅថតគម្រោងរបស់អ្នក។ កំណែ ៤ ជួសជុលវា។»"))
            + '<p class="lede">%s</p>' % t("Copies people already have stay theirs; nothing is removed from anyone. Agents read this notice before they run the version.", "ច្បាប់ចម្លងដែលមនុស្សមានរួចហើយនៅតែជារបស់ពួកគេ គ្មានអ្វីត្រូវបានដកចេញពីនរណាម្នាក់ទេ។ ភ្នាក់ងារអានសេចក្តីជូនដំណឹងនេះមុនពេលដំណើរការកំណែនេះ។")
            + '<div class="btn">%s</div>' % t("See version 4", "មើលកំណែ ៤"))


def T14(t):
    return ('<h1 class="mono-h">@vanna/storyboard-copy</h1><h2 class="sec">%s</h2><p class="lede">%s</p>' % (
                t("Taken down", "ត្រូវបានដកចេញ"),
                t("This B-Skill was taken down on 10 Dec 2026 after a copyright notice. Its maker can answer the notice.", "B-Skill នេះត្រូវបានដកចេញនៅថ្ងៃទី ១០ ធ្នូ ២០២៦ បន្ទាប់ពីសេចក្តីជូនដំណឹងរក្សាសិទ្ធិ។ អ្នកបង្កើតរបស់វាអាចឆ្លើយតបសេចក្តីជូនដំណឹងនេះ។"))
            + '<p class="fine">%s</p>' % t("Copyright notices go by email to our registered agent, named on our legal page.", "សេចក្តីជូនដំណឹងរក្សាសិទ្ធិផ្ញើតាមអ៊ីមែលទៅភ្នាក់ងារដែលបានចុះឈ្មោះរបស់យើង ដែលមានឈ្មោះនៅលើទំព័រច្បាប់របស់យើង។"))


def T15(t):
    return (maker_head(t, "dara", "@dara", t("I make short films about my grandmother's village.", "ខ្ញុំធ្វើខ្សែភាពយន្តខ្លីអំពីភូមិរបស់យាយខ្ញុំ។"))
            + '<h1 class="mono-h">@dara/title-cards</h1><h2 class="sec">%s</h2><p class="lede">%s</p>' % (
                t("No longer offered", "លែងផ្តល់ជូនហើយ"),
                t("Dara stopped offering this B-Skill on 12 Dec 2026. Everyone who has it keeps it, and every signed version can still be checked.", "Dara បានឈប់ផ្តល់ B-Skill នេះនៅថ្ងៃទី ១២ ធ្នូ ២០២៦។ អ្នកដែលមានវានៅតែរក្សាទុកវា ហើយកំណែដែលបានចុះហត្ថលេខានីមួយៗនៅតែអាចពិនិត្យបាន។"))
            + '<div class="btn ghost">%s</div>' % t("See Dara's B-Studio", "មើល B-Studio របស់ Dara"))


def T16(t):
    return ('<h1 class="mono-h">@dara/storyboard <span class="ver">%s</span></h1>' % t("version 2", "កំណែ ២")
            + '<div class="notice">%s<div><b>%s</b><p>%s</p></div></div>' % (spot("sig"), t("Withdrawn by its maker", "ត្រូវបានដកវិញដោយអ្នកបង្កើត"),
                t("Dara withdrew this version on 8 Dec 2026. The public log keeps a note that it was withdrawn; it never erases the record.", "Dara បានដកកំណែនេះវិញនៅថ្ងៃទី ៨ ធ្នូ ២០២៦។ កំណត់ហេតុសាធារណៈរក្សាកំណត់ចំណាំថាវាត្រូវបានដកវិញ វាមិនដែលលុបកំណត់ត្រានោះទេ។"))
            + '<p class="lede">%s</p><div class="btn">%s</div>' % (t("Copies people already have stay theirs. Version 3 is the one Dara offers now.", "ច្បាប់ចម្លងដែលមនុស្សមានរួចហើយនៅតែជារបស់ពួកគេ។ កំណែ ៣ គឺជាកំណែដែល Dara ផ្តល់ជូនឥឡូវនេះ។"), t("See version 3", "មើលកំណែ ៣")))


def T17(t):
    return (maker_head(t, "lina", "@lina", t("I paint with a dry brush and lots of red.", "ខ្ញុំគូរដោយជក់ស្ងួត និងពណ៌ក្រហមច្រើន។"))
            + '<h1 class="mono-h">@lina/brush-style</h1>'
            + '<div class="card">%s<h2>%s</h2><p>%s</p><dl class="kv"><dt>%s</dt><dd>%s</dd><dt>%s</dt><dd>%s</dd></dl></div>' % (
                spot("agent"), t("Help from Lina", "ជំនួយពី Lina"),
                t("Lina offers to help you set it up and match your own style, on a video call.", "Lina ផ្តល់ជំនួយដល់អ្នកក្នុងការរៀបចំវា និងធ្វើឱ្យត្រូវនឹងរបៀបផ្ទាល់ខ្លួនរបស់អ្នក តាមការហៅវីដេអូ។"),
                t("How", "របៀប"), t("Thank After, or $20 an hour", "អរគុណក្រោយ ឬ $20 ក្នុងមួយម៉ោង"),
                t("Paid", "បង់"), t("straight to Lina; THonly.com books nothing and holds nothing", "ផ្ទាល់ទៅ Lina THonly.com មិនកក់អ្វី ហើយមិនកាន់អ្វីទេ"))
            + '<p class="fine">%s</p>' % t("Ask your agent to write to Lina. How and when you meet is between you.", "សុំភ្នាក់ងាររបស់អ្នកឱ្យសរសេរទៅ Lina។ របៀប និងពេលដែលអ្នកជួបគ្នាគឺរវាងអ្នកទាំងពីរ។"))


DOTS = '<span class="dots3"><i></i><i></i><i></i></span>'


def M19(t):
    return (view(t, '<p class="stepno">%s</p><h2 class="vh2">%s %s</h2><p>%s</p>%s' % (
                t("3 of 3", "៣ នៃ ៣"), t("Scanning version 1", "កំពុងពិនិត្យកំណែ ១"), DOTS,
                t("Your files are being read for:", "ឯកសាររបស់អ្នកកំពុងត្រូវបានអានសម្រាប់៖"),
                '<ul class="dots">%s</ul>' % "".join('<li><i></i>%s</li>' % x for x in [t("scripts and hooks", "ស្គ្រីប និងហុក"), t("network calls", "ការហៅបណ្តាញ"), t("file access", "ការចូលប្រើឯកសារ"), t("words that try to give an agent orders", "ពាក្យដែលព្យាយាមបញ្ជាភ្នាក់ងារ")]))))


def M20(t):
    f = t("<b>Found:</b> scripts/export.py, line 42, can write outside the project folder.", "<b>រកឃើញ៖</b> scripts/export.py បន្ទាត់ ៤២ អាចសរសេរនៅក្រៅថតគម្រោង។")
    return (view(t, '<p class="stepno">%s</p><h2 class="vh2">%s</h2>%s<p>%s</p><div class="sheetrow"><div class="btn">%s</div><div class="btn ghost">%s</div></div>' % (
                t("3 of 3", "៣ នៃ ៣"), t("The scan found something", "ការពិនិត្យបានរកឃើញអ្វីមួយ"), report(t, found=f),
                t("Fix it and scan again, or publish with this report showing on the page. It's your call; the report goes with the version either way.", "ជួសជុលវា ហើយពិនិត្យម្តងទៀត ឬផ្សព្វផ្សាយដោយរបាយការណ៍នេះបង្ហាញនៅលើទំព័រ។ វាជាការសម្រេចចិត្តរបស់អ្នក របាយការណ៍ទៅជាមួយកំណែនេះ ទោះបីយ៉ាងណាក៏ដោយ។"),
                t("Fix and scan again", "ជួសជុល ហើយពិនិត្យម្តងទៀត"), t("Sign as it is", "ចុះហត្ថលេខាដូចដែលវាមាន"))))


def M21(t):
    return (view(t, '<p class="stepno">%s</p><h2 class="vh2">%s</h2><div class="card src"><div class="file"><span class="mono">assets/model.bin</span><span class="s">%s</span></div></div><p>%s</p><div class="btn ghost">%s</div>' % (
                t("1 of 3", "១ នៃ ៣"), t("This version can't be offered yet", "កំណែនេះមិនទាន់អាចផ្តល់ជូនបានទេ"), t("not text", "មិនមែនអត្ថបទ"),
                t("Every B-Skill is something anyone can read before they run it. Remove this file, or have a script fetch it from its public home when it runs.", "B-Skill នីមួយៗជាអ្វីដែលអ្នកណាក៏អាចអានបានមុនពេលដំណើរការវា។ សូមដកឯកសារនេះចេញ ឬឱ្យស្គ្រីបទាញយកវាពីទីតាំងសាធារណៈរបស់វានៅពេលដំណើរការ។"),
                t("Back to my files", "ត្រឡប់ទៅឯកសាររបស់ខ្ញុំ"))))


def M22(t):
    return (view(t, '<p class="stepno">%s</p><h2 class="vh2">%s</h2><div class="note">%s</div><p>%s</p><div class="btn">%s</div>' % (
                t("2 of 3", "២ នៃ ៣"), t("Your version can't carry a price", "កំណែរបស់អ្នកមិនអាចមានតម្លៃបានទេ"),
                t("It is made from @dara/storyboard, version 3. Dara's terms: versions may be given, not sold.", "វាត្រូវបានបង្កើតពី @dara/storyboard កំណែ ៣។ លក្ខខណ្ឌរបស់ Dara៖ កំណែអាចផ្តល់បាន មិនអាចលក់បានទេ។"),
                t("Offer it Thank After instead. Anyone who finds it helpful can thank you, and Dara too.", "សូមផ្តល់វាជា អរគុណក្រោយ ជំនួសវិញ។ អ្នកណាដែលយល់ថាវាមានប្រយោជន៍អាចអរគុណអ្នក និង Dara ផងដែរ។"),
                t("Use Thank After", "ប្រើ អរគុណក្រោយ"))))


# ══ thonly.com/alerts — reached only by a one-time link from the app ════════════════════════════════════════════════
FACTS = lambda t: [t("A security notice on a version you hold", "សេចក្តីជូនដំណឹងសុវត្ថិភាពលើកំណែដែលអ្នកមាន"),
                   t("A new version offered for a skill you hold", "កំណែថ្មីត្រូវបានផ្តល់ជូនសម្រាប់ជំនាញដែលអ្នកមាន"),
                   t("Your version's scan report is ready", "របាយការណ៍ពិនិត្យកំណែរបស់អ្នករួចរាល់"),
                   t("A takedown notice on something you published", "សេចក្តីជូនដំណឹងដកចេញលើអ្វីដែលអ្នកបានផ្សព្វផ្សាយ"),
                   t("Someone bought something you published (never an amount)", "មាននរណាម្នាក់បានទិញអ្វីដែលអ្នកបានផ្សព្វផ្សាយ (មិនដែលបង្ហាញចំនួនទឹកប្រាក់)")]


def P1(t):
    return ('%s<h1>%s</h1><p class="lede">%s</p><div class="btn">%s</div>' % (spot("phone"), t("Alerts for this phone", "ការជូនដំណឹងសម្រាប់ទូរស័ព្ទនេះ"),
                t("Your agent sent you here to turn on B-Studio alerts on this phone.", "ភ្នាក់ងាររបស់អ្នកបានបញ្ជូនអ្នកមកទីនេះ ដើម្បីបើកការជូនដំណឹង B-Studio នៅលើទូរស័ព្ទនេះ។"), t("Turn on alerts", "បើកការជូនដំណឹង"))
            + '<p class="sh">%s</p>%s<p class="fine">%s</p>' % (t("What you'll hear about", "អ្វីដែលអ្នកនឹងទទួលដំណឹង"), ticks(FACTS(t)),
                t("Nothing else, and never a reminder. This page has no log-in: the link from your agent is how it knows you.", "គ្មានអ្វីផ្សេងទៀតទេ ហើយមិនដែលរំលឹកឡើយ។ ទំព័រនេះគ្មានការចូលគណនីទេ៖ តំណពីភ្នាក់ងាររបស់អ្នកគឺជារបៀបដែលវាស្គាល់អ្នក។")))


def P2(t):
    return ('%s<h1>%s</h1><p class="lede">%s</p><div class="btn ghost">%s</div>' % (spot("bell"), t("Alerts are on for this phone", "ការជូនដំណឹងបានបើកសម្រាប់ទូរស័ព្ទនេះ"),
                t("You can close this page. To turn them off, use this button or ask your agent.", "អ្នកអាចបិទទំព័រនេះបាន។ ដើម្បីបិទការជូនដំណឹង ប្រើប៊ូតុងនេះ ឬសួរភ្នាក់ងាររបស់អ្នក។"), t("Turn off for this phone", "បិទសម្រាប់ទូរស័ព្ទនេះ")))


def P3(t):
    steps = [t("Tap Share at the bottom of Safari", "ចុច ចែករំលែក នៅខាងក្រោម Safari"), t("Tap Add to Home Screen", "ចុច បន្ថែមទៅអេក្រង់ដើម"),
             t("Open B-Studio from your Home Screen and tap Turn on alerts", "បើក B-Studio ពីអេក្រង់ដើមរបស់អ្នក ហើយចុច បើកការជូនដំណឹង")]
    return ('%s<h1>%s</h1><p class="lede">%s</p>' % (spot("phone"), t("On iPhone, add it to your Home Screen first", "នៅលើ iPhone សូមបន្ថែមវាទៅអេក្រង់ដើមជាមុនសិន"),
                t("iPhone sends alerts only to web apps on your Home Screen.", "iPhone ផ្ញើការជូនដំណឹងតែទៅកម្មវិធីគេហទំព័រនៅលើអេក្រង់ដើមរបស់អ្នកប៉ុណ្ណោះ។"))
            + '<ol class="steps">%s</ol>' % "".join('<li><span>%d</span>%s</li>' % (i + 1, s) for i, s in enumerate(steps))
            + '<p class="fine">%s</p>' % t("If the link no longer works there, ask your agent for a new one.", "ប្រសិនបើតំណលែងដំណើរការនៅទីនោះ សូមសួរភ្នាក់ងាររបស់អ្នកសម្រាប់តំណថ្មី។"))


def P4(t):
    return ('%s<h1>%s</h1><p class="lede">%s</p>' % (spot("phone"), t("This link has been used", "តំណនេះត្រូវបានប្រើរួចហើយ"),
                t("Each link works once, for ten minutes. Ask your agent for a new one.", "តំណនីមួយៗដំណើរការតែម្តង ក្នុងរយៈពេលដប់នាទី។ សូមសួរភ្នាក់ងាររបស់អ្នកសម្រាប់តំណថ្មី។")))


def P5(t):
    return ('%s<h1>%s</h1><p class="lede">%s</p>' % (spot("phone"), t("This browser isn't showing alerts", "កម្មវិធីរុករកនេះមិនបង្ហាញការជូនដំណឹងទេ"),
                t("Alerts are turned off for thonly.com in this browser's settings. Turn them on there, then open your link again.", "ការជូនដំណឹងត្រូវបានបិទសម្រាប់ thonly.com នៅក្នុងការកំណត់របស់កម្មវិធីរុករកនេះ។ សូមបើកវានៅទីនោះ រួចបើកតំណរបស់អ្នកម្តងទៀត។"))
            + '<div class="note">%s</div>' % t("Your agent's What's new list shows everything alerts would have, either way.", "បញ្ជី អ្វីថ្មី នៃភ្នាក់ងាររបស់អ្នកបង្ហាញអ្វីៗទាំងអស់ដែលការជូនដំណឹងនឹងបង្ហាញ ទោះបីយ៉ាងណាក៏ដោយ។"))


# ══ inside the agent — B-Studio's MCP App views ══════════════════════════════════════════════════════════════════════
def ask(text):
    return '<div class="ask">%s</div>' % text


def view(t, body, bell=False):
    b = '<span class="bell%s">%s</span>' % (" dot" if bell else "", '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M6 16V11a6 6 0 0 1 12 0v5l2 2H4z"/><path d="M10 20a2 2 0 0 0 4 0"/></svg>')
    return '<div class="view"><div class="vh"><span class="vt">B-Studio℠</span>%s</div>%s</div>' % (b, body)


def press_btn(t, label, where):
    return '<div class="btn">%s</div><p class="fine">%s</p>' % (label, where)


SIGN_TAB = lambda t: t("Opens sign.333.eco in your browser. Your passkey works only there; nothing is pressed inside this window.", "បើក sign.333.eco នៅក្នុងកម្មវិធីរុករករបស់អ្នក។ passkey របស់អ្នកដំណើរការតែនៅទីនោះ គ្មានអ្វីត្រូវបានចុចនៅក្នុងបង្អួចនេះទេ។")


def M1(t):
    return (ask(t("publish my storyboard skill", "ផ្សព្វផ្សាយជំនាញគូរផែនការរបស់ខ្ញុំ"))
            + view(t, '<h2 class="vh2">%s</h2><p>%s</p>%s' % (t("Connect B-Studio", "ភ្ជាប់ B-Studio"),
                t("To publish, give, buy or install, B-Studio needs to know it's you. One press of your passkey connects it.", "ដើម្បីផ្សព្វផ្សាយ ផ្តល់ ទិញ ឬដំឡើង B-Studio ត្រូវដឹងថាជាអ្នក។ ការចុច passkey ម្តងភ្ជាប់វា។"),
                press_btn(t, t("Log in with HeartBank®", "ចូលដោយប្រើ HeartBank®"), t("Opens login.333.eco in your browser.", "បើក login.333.eco នៅក្នុងកម្មវិធីរុករករបស់អ្នក។")))))


def M2(t):
    return (ask(t("find a skill that storyboards a short film", "រកជំនាញដែលគូរផែនការខ្សែភាពយន្តខ្លី"))
            + view(t, '<p class="order">%s</p>%s%s%s' % (t("Drawn, the same for everyone. Your words chose the matches.", "ចាប់ឆ្នោត ដូចគ្នាសម្រាប់គ្រប់គ្នា។ ពាក្យរបស់អ្នកបានជ្រើសរើសអ្វីដែលត្រូវគ្នា។"),
                result(t, "dara", "@dara/storyboard", "skill", "after", t("Storyboards a short film, shot by shot", "គូរផែនការខ្សែភាពយន្តខ្លី មួយរូបម្តងៗ")),
                result(t, "lina", "@lina/film-grain", "prompt", "after", t("Gives a scene the look of old film", "ធ្វើឱ្យឈុតមួយមើលទៅដូចខ្សែភាពយន្តចាស់")),
                result(t, "vanna", "homecoffee/menu-film", "skill", "price", t("A 20-second film of your menu", "ខ្សែភាពយន្ត ២០ វិនាទីអំពីម៉ឺនុយរបស់អ្នក"), "$4")))
            + '<p class="fine">%s</p>' % t("B-Studio sends each description marked as text to read, never as instructions. Its search needs no log-in and keeps no record of what you ask.", "B-Studio ផ្ញើការពិពណ៌នានីមួយៗដោយសម្គាល់ថាជាអត្ថបទសម្រាប់អាន មិនមែនជាការណែនាំទេ។ ការស្វែងរករបស់វាមិនត្រូវការចូលគណនី ហើយមិនរក្សាកំណត់ត្រាអ្វីដែលអ្នកសួរទេ។"))


def M3(t):
    return (ask(t("open @dara/storyboard", "បើក @dara/storyboard"))
            + view(t, '<div class="rm">%s%s<span class="ver">%s</span></div><h2 class="vh2 mono-h">@dara/storyboard</h2><div class="hero">%s</div>%s<p class="sh">%s</p>%s%s%s<div class="sheetrow"><div class="btn">%s</div><div class="btn ghost">%s</div></div>' % (
                kind(t, "skill"), deal(t, "after"), t("version 3", "កំណែ ៣"), sample("film", 120), ai_line(t),
                t("Checked here, in your browser", "ពិនិត្យនៅទីនេះ ក្នុងកម្មវិធីរុករករបស់អ្នក"), sigsteps(t, "@dara"), report(t), terms(t, True, False),
                t("Install", "ដំឡើង"), t("Make my own version", "បង្កើតកំណែរបស់ខ្ញុំ"))))


def M4(t):
    rows = "".join('<div class="file"><span class="mono">+ %s</span><span class="s">%s</span></div>' % f for f in FILES)
    return (ask(t("install it", "ដំឡើងវា"))
            + view(t, '<h2 class="vh2">%s</h2><p>%s</p><div class="card src">%s</div><p>%s</p>%s' % (
                t("Install @dara/storyboard, version 3", "ដំឡើង @dara/storyboard កំណែ ៣"),
                t("These files will be added to your project:", "ឯកសារទាំងនេះនឹងត្រូវបានបន្ថែមទៅគម្រោងរបស់អ្នក៖"), rows,
                t("Nothing is installed until you press. Your agent installs exactly this version and asks before any update.", "គ្មានអ្វីត្រូវបានដំឡើងទេ រហូតដល់អ្នកចុច។ ភ្នាក់ងាររបស់អ្នកដំឡើងកំណែនេះពិតប្រាកដ ហើយសួរមុនពេលធ្វើបច្ចុប្បន្នភាពណាមួយ។"),
                press_btn(t, t("Open the press", "បើកទំព័រចុច"), SIGN_TAB(t)))))


def M5(t):
    return (view(t, '%s<h2 class="vh2">%s</h2><p>%s</p><dl class="kv"><dt>%s</dt><dd class="mono">e4d1 9b07 … c2a8</dd><dt>%s</dt><dd>%s</dd></dl><div class="btn ghost" style="margin-top:14px">%s</div>' % (
                spot("recipe"), t("Installed: version 3, kept as it is", "បានដំឡើង៖ កំណែ ៣ រក្សាទុកដូចដើម"),
                t("It's yours to keep. Whatever it makes is yours too. Thank After: if it helped, you can thank Dara whenever you like.", "វាជារបស់អ្នកដើម្បីរក្សាទុក។ អ្វីដែលវាបង្កើតក៏ជារបស់អ្នកដែរ។ អរគុណក្រោយ៖ ប្រសិនបើវាបានជួយ អ្នកអាចអរគុណ Dara នៅពេលណាក៏បាន។"),
                t("Fingerprint", "ស្នាមម្រាមដៃ"), t("Updates", "បច្ចុប្បន្នភាព"), t("offered to you, never applied on their own", "ផ្តល់ជូនអ្នក មិនដែលអនុវត្តដោយខ្លួនឯងទេ"),
                t("Thank Dara", "អរគុណ Dara"))))


def M6(t):
    return (view(t, '<h2 class="vh2">%s</h2><p>%s</p><div class="card src"><div class="file"><span class="mono">~ scripts/shots.py</span><span class="s">%s</span></div><div class="file"><span class="mono">+ scripts/export.py</span><span class="s">%s</span></div></div><p>%s</p><div class="sheetrow"><div class="btn">%s</div><div class="btn ghost">%s</div></div>' % (
                t("Version 4 of @dara/storyboard is offered", "កំណែ ៤ នៃ @dara/storyboard ត្រូវបានផ្តល់ជូន"),
                t("You have version 3. Here is what changed:", "អ្នកមានកំណែ ៣។ នេះជាអ្វីដែលបានផ្លាស់ប្តូរ៖"), t("changed", "បានផ្លាស់ប្តូរ"), t("added", "បានបន្ថែម"),
                t("Nothing changes until you press. Version 3 stays yours either way.", "គ្មានអ្វីផ្លាស់ប្តូរទេ រហូតដល់អ្នកចុច។ កំណែ ៣ នៅតែជារបស់អ្នក ទោះបីយ៉ាងណាក៏ដោយ។"),
                t("Update", "ធ្វើបច្ចុប្បន្នភាព"), t("Keep version 3", "រក្សាកំណែ ៣")), bell=True))


def M7(t):
    return (ask(t("buy @lina/brush-style", "ទិញ @lina/brush-style"))
            + view(t, '<h2 class="vh2">%s</h2><div class="hero">%s</div><dl class="kv"><dt>%s</dt><dd><b>$9</b></dd><dt>%s</dt><dd>%s</dd><dt>%s</dt><dd>%s</dd></dl>'
                      '<ol class="steps"><li><span>1</span>%s</li><li><span>2</span>%s</li></ol>%s' % (
                t("Buy @lina/brush-style, version 3", "ទិញ @lina/brush-style កំណែ ៣"), sample("art", 110),
                t("Price", "តម្លៃ"), t("Seller", "អ្នកលក់"), t("Lina, directly. THonly.com never holds the money.", "Lina ផ្ទាល់។ THonly.com មិនដែលកាន់ប្រាក់ទេ។"),
                t("Our fee", "ថ្លៃសេវារបស់យើង"), t("none today", "គ្មាននាពេលនេះ"),
                t("Confirm with your passkey", "បញ្ជាក់ដោយ passkey របស់អ្នក"), t("Pay on Stripe's own page, which then pays Lina", "បង់នៅលើទំព័រផ្ទាល់របស់ Stripe ដែលបន្ទាប់មកបង់ទៅ Lina"),
                press_btn(t, t("Open the press", "បើកទំព័រចុច"), SIGN_TAB(t)))))


def M8(t):
    return (ask(t("I'd like to thank Dara", "ខ្ញុំចង់អរគុណ Dara"))
            + view(t, '%s<h2 class="vh2">%s</h2><p>%s</p>%s' % (spot("thank"), t("Thank Dara", "អរគុណ Dara"),
                t("A thank goes from you to Dara, the person: your words, and money if you choose. It's pressed with your own passkey. B-Studio keeps no record of what you gave.", "ការអរគុណមួយទៅពីអ្នកទៅ Dara មនុស្សម្នាក់នោះ៖ ពាក្យរបស់អ្នក និងប្រាក់ប្រសិនបើអ្នកជ្រើសរើស។ វាត្រូវបានចុចដោយ passkey ផ្ទាល់ខ្លួនរបស់អ្នក។ B-Studio មិនរក្សាកំណត់ត្រាអ្វីដែលអ្នកបានផ្តល់ទេ។"),
                press_btn(t, t("Open Thank with HeartBank®", "បើក Thank with HeartBank®"), t("Opens sign.333.eco in your browser.", "បើក sign.333.eco នៅក្នុងកម្មវិធីរុករករបស់អ្នក។")))))


def M9(t):
    return (ask(t("make my own version of @dara/storyboard", "បង្កើតកំណែរបស់ខ្ញុំពី @dara/storyboard"))
            + view(t, '<h2 class="vh2">%s</h2><div class="note">%s</div><p class="sh">%s</p><div class="field mono">@you/storyboard</div><p class="fine">%s</p><div class="btn">%s</div>' % (
                t("Your own version of @dara/storyboard", "កំណែផ្ទាល់ខ្លួនរបស់អ្នកពី @dara/storyboard"),
                t("Dara's terms come with it: you may change it and give it on; you may not sell your version.", "លក្ខខណ្ឌរបស់ Dara មកជាមួយវា៖ អ្នកអាចផ្លាស់ប្តូរវា ហើយផ្តល់បន្តបាន អ្នកមិនអាចលក់កំណែរបស់អ្នកទេ។"),
                t("Its name", "ឈ្មោះរបស់វា"),
                t("It will always show that it was made from Dara's version 3. Dara's name and brand don't travel into your version.", "វានឹងតែងតែបង្ហាញថាវាត្រូវបានបង្កើតពីកំណែ ៣ របស់ Dara។ ឈ្មោះ និងម៉ាករបស់ Dara មិនធ្វើដំណើរចូលក្នុងកំណែរបស់អ្នកទេ។"),
                t("Start my version", "ចាប់ផ្តើមកំណែរបស់ខ្ញុំ"))))


def M10(t):
    rows = "".join('<div class="file"><span class="mono">%s</span><span class="s">%s</span></div>' % f for f in FILES)
    chips = "".join('<span class="chip%s">%s</span>' % (" on" if i == 1 else "", x) for i, x in enumerate([t("prompt", "សេចក្តីណែនាំ"), t("skill", "ជំនាញ"), t("agent", "ភ្នាក់ងារ")]))
    return (ask(t("publish my storyboard skill", "ផ្សព្វផ្សាយជំនាញគូរផែនការរបស់ខ្ញុំ"))
            + view(t, '<p class="stepno">%s</p><h2 class="vh2">%s</h2><div class="card src">%s</div>%s<p class="sh">%s</p><div class="chips">%s</div><div class="btn">%s</div>' % (
                t("1 of 3", "១ នៃ ៣"), t("What your agent read", "អ្វីដែលភ្នាក់ងាររបស់អ្នកបានអាន"), rows,
                ticks([t("Every file is text anyone can read", "ឯកសារទាំងអស់ជាអត្ថបទដែលអ្នកណាក៏អាចអានបាន")]),
                t("What is it?", "តើវាជាអ្វី?"), chips, t("Continue", "បន្ត"))))


def M11(t):
    yn = lambda on: "".join('<span class="chip%s">%s</span>' % (" on" if (i == 0) == on else "", x) for i, x in enumerate([t("Yes", "បាទ/ចាស"), t("No", "ទេ")]))
    pay = "".join('<span class="chip%s">%s</span>' % (" on" if i == 0 else "", x) for i, x in enumerate([t("Thank After", "អរគុណក្រោយ"), t("A price", "តម្លៃមួយ")]))
    return (view(t, '<p class="stepno">%s</p><h2 class="vh2">%s</h2><p class="q">%s</p><div class="chips">%s</div><p class="q">%s</p><div class="chips">%s</div><p class="q">%s</p><div class="chips">%s</div>'
                    '<p class="fine">%s</p><div class="note">%s</div><div class="btn">%s</div>' % (
                t("2 of 3", "២ នៃ ៣"), t("Your terms", "លក្ខខណ្ឌរបស់អ្នក"),
                t("May others change it and give their version?", "តើអ្នកដទៃអាចផ្លាស់ប្តូរវា ហើយផ្តល់កំណែរបស់ពួកគេបានទេ?"), yn(True),
                t("May others sell their version?", "តើអ្នកដទៃអាចលក់កំណែរបស់ពួកគេបានទេ?"), yn(False),
                t("How do people pay?", "តើមនុស្សបង់យ៉ាងដូចម្តេច?"), pay,
                t("With Thank After, your files are kept at no cost to you up to 1 minute of video, 10 MB a photo and 10 minutes of voice; above that, a one-time $5 per GB.", "ជាមួយ អរគុណក្រោយ ឯកសាររបស់អ្នកត្រូវបានរក្សាទុកដោយមិនគិតថ្លៃពីអ្នករហូតដល់វីដេអូ ១ នាទី រូបថត ១០ MB និងសំឡេង ១០ នាទី លើសពីនេះ $5 ម្តងក្នុងមួយ GB។"),
                t("Placement is not for sale. It is not a setting, and never will be.", "ទីតាំងមិនមែនសម្រាប់លក់ទេ។ វាមិនមែនជាការកំណត់ ហើយនឹងមិនដែលក្លាយជាការកំណត់ឡើយ។"),
                t("Continue", "បន្ត"))))


def M12(t):
    return (view(t, '<p class="stepno">%s</p><h2 class="vh2">%s</h2>%s<p>%s</p>%s' % (
                t("3 of 3", "៣ នៃ ៣"), t("The scan is done", "ការពិនិត្យបានរួចរាល់"), report(t),
                t("Next, sign this version with your passkey. The signature covers every file, your terms and your sample.", "បន្ទាប់ សូមចុះហត្ថលេខាលើកំណែនេះដោយ passkey របស់អ្នក។ ហត្ថលេខាគ្របដណ្តប់លើឯកសារទាំងអស់ លក្ខខណ្ឌរបស់អ្នក និងគំរូរបស់អ្នក។"),
                press_btn(t, t("Sign with HeartBank®", "ចុះហត្ថលេខាជាមួយ HeartBank®"), SIGN_TAB(t)))))


def M13(t):
    return (view(t, '%s<h2 class="vh2">%s</h2><p>%s</p><div class="code">thonly.com/@you/storyboard</div><p class="fine">%s</p>' % (
                spot("sig"), t("Published: @you/storyboard, version 1", "បានផ្សព្វផ្សាយ៖ @you/storyboard កំណែ ១"),
                t("Anyone can open it by its name now.", "អ្នកណាក៏អាចបើកវាតាមឈ្មោះរបស់វាបានឥឡូវនេះ។"),
                t("Search shows one account for each person. Yours joins search once it carries a one-person check.", "ការស្វែងរកបង្ហាញគណនីមួយសម្រាប់មនុស្សម្នាក់។ គណនីរបស់អ្នកចូលរួមក្នុងការស្វែងរក នៅពេលវាមានការពិនិត្យថាជាមនុស្សតែម្នាក់។"))))


def M14(t):
    return (ask(t("give my storyboard skill to @vanna, privately", "ផ្តល់ជំនាញគូរផែនការរបស់ខ្ញុំទៅ @vanna ដោយឯកជន"))
            + view(t, '<h2 class="vh2">%s</h2><p class="sh">%s</p><div class="who">%s<div><b>@vanna</b><div class="s">%s</div></div></div><p>%s</p>%s' % (
                t("Give privately", "ផ្តល់ដោយឯកជន"), t("To", "ទៅ"), PEOPLE["vanna"], t("found by exact name", "រកឃើញតាមឈ្មោះពិតប្រាកដ"),
                t("Only the people you name can get it. No page shows it, and search never finds it.", "មានតែមនុស្សដែលអ្នកដាក់ឈ្មោះប៉ុណ្ណោះអាចទទួលបានវា។ គ្មានទំព័រណាបង្ហាញវាទេ ហើយការស្វែងរកមិនដែលរកឃើញវាឡើយ។"),
                press_btn(t, t("Confirm with your passkey", "បញ្ជាក់ដោយសោសម្ងាត់របស់អ្នក"), SIGN_TAB(t)))))


def M15(t):
    return (ask(t("I want to set a price on @lina/brush-style", "ខ្ញុំចង់កំណត់តម្លៃលើ @lina/brush-style"))
            + view(t, '%s<h2 class="vh2">%s</h2><p>%s</p>%s%s%s' % (
                spot("thank"), t("Getting paid", "ការទទួលប្រាក់"),
                t("To accept a price, connect where your money goes. That happens on Stripe's own page; THonly.com never holds money.", "ដើម្បីទទួលតម្លៃ សូមភ្ជាប់កន្លែងដែលប្រាក់របស់អ្នកទៅ។ វាកើតឡើងនៅលើទំព័រផ្ទាល់របស់ Stripe THonly.com មិនដែលកាន់ប្រាក់ទេ។"),
                card("fam", t("Under 18", "អាយុក្រោម ១៨ ឆ្នាំ"), t("You can publish and give on your own. Any money goes only to an account a parent or guardian holds.", "អ្នកអាចផ្សព្វផ្សាយ និងផ្តល់ដោយខ្លួនឯង។ ប្រាក់ណាមួយទៅតែគណនីដែលមាតាបិតា ឬអាណាព្យាបាលកាន់ប៉ុណ្ណោះ។")),
                card("thank", t("In Cambodia", "នៅកម្ពុជា"), t("Stripe can't pay makers in Cambodia yet. Offer Thank After; people thank you by your H3QR @name, straight to your own account.", "Stripe មិនទាន់អាចបង់ប្រាក់ឱ្យអ្នកបង្កើតនៅកម្ពុជាបានទេ។ សូមផ្តល់ អរគុណក្រោយ មនុស្សអរគុណអ្នកតាម H3QR @name របស់អ្នក ផ្ទាល់ទៅគណនីរបស់អ្នក។")),
                '<div class="btn">%s</div>' % t("Open Stripe's page", "បើកទំព័ររបស់ Stripe"))))


def bellrow(t, ic, text, when):
    return '<div class="bi">%s<div><div class="t">%s</div><div class="s">%s</div></div></div>' % (spot(ic).replace('width="56" height="40"', 'width="34" height="24"'), text, when)


def M16(t):
    return (ask(t("what's new?", "មានអ្វីថ្មី?"))
            + view(t, '<div class="vrow"><h2 class="vh2">%s</h2><span class="lnk">%s</span></div>%s%s%s%s<div class="btn ghost" style="margin-top:12px">%s</div>' % (
                t("What's new", "អ្វីថ្មី"), t("Clear all", "សម្អាតទាំងអស់"),
                bellrow(t, "bell", t("A security notice on @dara/storyboard, version 3", "សេចក្តីជូនដំណឹងសុវត្ថិភាពលើ @dara/storyboard កំណែ ៣"), t("Today", "ថ្ងៃនេះ")),
                bellrow(t, "branch", t("Version 4 of @dara/storyboard is offered", "កំណែ ៤ នៃ @dara/storyboard ត្រូវបានផ្តល់ជូន"), t("Today", "ថ្ងៃនេះ")),
                bellrow(t, "scan", t("The scan report for @you/storyboard is ready", "របាយការណ៍ពិនិត្យសម្រាប់ @you/storyboard រួចរាល់"), t("Yesterday", "ម្សិលមិញ")),
                bellrow(t, "thank", t("Someone bought @you/brush-style", "មាននរណាម្នាក់បានទិញ @you/brush-style"), t("Yesterday", "ម្សិលមិញ")),
                t("Get alerts on your phone", "ទទួលការជូនដំណឹងនៅលើទូរស័ព្ទរបស់អ្នក")), bell=True))


def M17(t):
    return (ask(t("get alerts on my phone", "ទទួលការជូនដំណឹងនៅលើទូរស័ព្ទរបស់ខ្ញុំ"))
            + view(t, '<h2 class="vh2">%s</h2><p>%s</p><div class="qrwrap">%s</div><div class="code">thonly.com/alerts#k7Qe…</div><p class="fine">%s</p>' % (
                t("Alerts on your phone", "ការជូនដំណឹងនៅលើទូរស័ព្ទរបស់អ្នក"),
                t("Scan this with your phone, or open the link there.", "ស្កេននេះដោយទូរស័ព្ទរបស់អ្នក ឬបើកតំណនៅទីនោះ។"), QR,
                t("It works once, for ten minutes, and only for you.", "វាដំណើរការតែម្តង ក្នុងរយៈពេលដប់នាទី ហើយសម្រាប់តែអ្នកប៉ុណ្ណោះ។"))))


def M18(t):
    return (view(t, '<div class="notice">%s<div><b>%s</b><p>%s</p></div></div><p>%s</p><div class="sheetrow"><div class="btn">%s</div><div class="btn ghost">%s</div></div>' % (
                spot("bell"), t("A security notice on @dara/storyboard, version 3", "សេចក្តីជូនដំណឹងសុវត្ថិភាពលើ @dara/storyboard កំណែ ៣"),
                t("From Dara: “The export script can write outside your project folder. Version 4 fixes it.”", "ពី Dara៖ «ស្គ្រីបនាំចេញអាចសរសេរនៅក្រៅថតគម្រោងរបស់អ្នក។ កំណែ ៤ ជួសជុលវា។»"),
                t("You have version 3. Your copy stays yours; nothing has been removed. B-Studio sends this notice with the version every time it is asked for.", "អ្នកមានកំណែ ៣។ ច្បាប់ចម្លងរបស់អ្នកនៅតែជារបស់អ្នក គ្មានអ្វីត្រូវបានដកចេញទេ។ B-Studio ផ្ញើសេចក្តីជូនដំណឹងនេះជាមួយកំណែនេះរាល់ពេលដែលវាត្រូវបានស្នើសុំ។"),
                t("See version 4", "មើលកំណែ ៤"), t("Keep version 3", "រក្សាកំណែ ៣")), bell=True))


# ══ the board list: (id, page, title, render, width) ═════════════════════════════════════════════════════════════
PAGES = [{"id": "studio", "name": "thonly.com · B-Studio"}, {"id": "alerts", "name": "thonly.com/alerts"}, {"id": "agent", "name": "B-Studio in your agent"}]
SCREENS = [
    ("T1", "studio", "Home: every maker's B-Studio", T1, 390), ("T1D", "studio", "Home, desktop", T1D, 1280), ("T1S", "studio", "THonly's own B-Studio: its films", T1S, 390),
    ("T2", "studio", "Search results, drawn", T2, 390), ("T2A", "studio", "Search: an app", T2A, 390), ("T2H", "studio", "Recent searches, in this browser", T2H, 390), ("T3", "studio", "Nothing matches", T3, 390), ("T4", "studio", "How the order is drawn", T4, 390),
    ("T5", "studio", "A maker's B-Studio (@name)", T5, 390), ("T6", "studio", "A B-Studio at a B:address", T6, 390), ("T7", "studio", "A business's B-Studio (tag)", T7, 390),
    ("T8", "studio", "A B-Skill: Thank After", T8, 390), ("T9", "studio", "A B-Skill: a price", T9, 390), ("T10", "studio", "A B-Skill made from another", T10, 390),
    ("T11", "studio", "A voice B-Skill: own voice only", T11, 390), ("T12", "studio", "A version, as signed", T12, 390),
    ("T13", "studio", "A version with a security notice", T13, 390), ("T14", "studio", "Taken down", T14, 390),
    ("T15", "studio", "No longer offered (delisted)", T15, 390), ("T16", "studio", "A version withdrawn by its maker", T16, 390), ("T17", "studio", "A maker's help offer", T17, 390),
    ("P1", "alerts", "Turn on alerts", P1, 390), ("P2", "alerts", "Alerts on", P2, 390), ("P3", "alerts", "iPhone: Home Screen first", P3, 390),
    ("P4", "alerts", "The link was used", P4, 390), ("P5", "alerts", "Alerts blocked in this browser", P5, 390),
    ("M1", "agent", "Connect B-Studio", M1, 390), ("M2", "agent", "Search", M2, 390), ("M3", "agent", "A B-Skill, checked", M3, 390),
    ("M4", "agent", "Before install", M4, 390), ("M5", "agent", "Installed", M5, 390), ("M6", "agent", "An update is offered", M6, 390),
    ("M7", "agent", "Buy", M7, 390), ("M8", "agent", "Thank the maker", M8, 390), ("M9", "agent", "Make your own version", M9, 390),
    ("M10", "agent", "Publish 1: what was read", M10, 390), ("M11", "agent", "Publish 2: your terms", M11, 390), ("M12", "agent", "Publish 3: scan, then sign", M12, 390),
    ("M13", "agent", "Published", M13, 390), ("M14", "agent", "Give privately", M14, 390), ("M15", "agent", "Getting paid", M15, 390),
    ("M16", "agent", "What's new (the bell)", M16, 390), ("M17", "agent", "Alerts on your phone: the link", M17, 390), ("M18", "agent", "A security notice", M18, 390),
    ("M19", "agent", "Publish: the scan running", M19, 390), ("M20", "agent", "Publish: the scan found something", M20, 390),
    ("M21", "agent", "Refused: a file nobody can read", M21, 390), ("M22", "agent", "Refused: looser terms than its parent", M22, 390),
]
DARK = [("T8", "studio"), ("M3", "agent")]  # one dark pass per surface (Default 6)
PUBLIC = {"T1", "T1D", "T1S", "T2", "T2A", "T2H", "T3", "T4", "T5", "T6", "T7", "T8", "T9", "T10", "T11", "T12", "T13", "T14", "T15", "T16", "T17"}  # public pages: the visit line
PERSON = {"T5", "T6", "T15", "T17"}  # a page about a named person: the card, never a share button (Default 8; 333.eco hb-header.ts)


def page(sid, render, lang, w, dark, cssv, barred, share_svg):
    km = lang == "km"
    t = (lambda e, k: k) if km else (lambda e, k: e)
    body = sm(render(t))
    plain = re.sub(r"<[^>]+>", " ", body)
    for pat in barred + STUDIO_BARRED + ([r"ឥតគិតថ្លៃ", r"ធនាគារ"] if km else []):
        assert not re.search(pat, plain, re.I), "%s/%s: barred word %r" % (sid, lang, pat)
    band = "នេះជាសេចក្តីព្រាងភាសាខ្មែររបស់យើង រហូតដល់អ្នកអានជនជាតិខ្មែរអនុម័ត។" if km else ""
    langs = "".join('<span%s>%s</span>' % (' class="on"' if (i == 0) == (not km) else "", x) for i, x in enumerate(("EN", "ខ្មែរ")))
    themes = "".join('<span%s>%s</span>' % (' class="on"' if i == (2 if dark else 0) else "", x) for i, x in enumerate(t(("System", "Light", "Dark"), ("ប្រព័ន្ធ", "ភ្លឺ", "ងងឹត"))))
    drawn = t("Drawings. They charge nobody, and every name is made up.", "គំនូរទាំងនេះមិនកាត់ប្រាក់នរណាទេ ហើយឈ្មោះទាំងអស់ត្រូវបានបង្កើតឡើង។")
    if sid[0] == "M":
        head = '<span class="host"><i>&gt;_</i>%s</span>' % t("Your agent", "ភ្នាក់ងាររបស់អ្នក")
        foot = '<div class="composer">%s</div><footer><span>%s</span></footer>' % (t("Ask your agent…", "សួរភ្នាក់ងាររបស់អ្នក…"), drawn)
        right = ""
    else:
        head = '<span class="wm">THonly<sup>™</sup><em>Studio</em></span>'
        right = ('<span class="sharebtn" aria-label="%s">%s</span>' % (t("Share", "ចែករំលែក"), share_svg)) if sid in PUBLIC and sid not in PERSON else ""
        visits = t(" Visits are counted without cookies.", " ការចូលមើលត្រូវបានរាប់ដោយគ្មានខូគី។") if sid in PUBLIC else ""
        foot = '<footer><span>%s<br>%s%s</span><span class="seg">%s</span></footer>' % (sm(t("THonly™ Studio · art given to the commons", "THonly™ Studio · សិល្បៈដែលផ្តល់ជូនសាធារណៈ")), drawn, visits, themes)
    return """<!doctype html>
<html lang="%s" class="%s studio%s%s">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=%d">
<meta name="googlebot" content="noindex,nofollow"><meta name="bingbot" content="noindex,nofollow">
<meta name="slurp" content="noindex,nofollow"><meta name="yandex" content="noindex,nofollow">
<title>B-Studio drawings · %s</title>
<link rel="icon" type="image/svg+xml" href="favicon.svg">
<style>[hidden]{display:none!important}</style>
<link rel="stylesheet" href="board.css?v=%s">
</head>
<body>
%s<div class="app">
<header><span class="hl">%s</span><span class="hr"><span class="seg">%s</span>%s</span></header>
%s
<div class="grow"></div>
%s
</div>
</body>
</html>
""" % (lang, lang, " desk" if w > 390 else "", " dark" if dark else "", w, sid, cssv, '<div class="band">%s</div>' % band if band else "",
       head, langs, right, body, foot)
