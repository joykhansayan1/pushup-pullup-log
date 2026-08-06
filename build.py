#!/usr/bin/env python3
"""Builds the static marketing, privacy, terms and support pages."""

import pathlib

HERE = pathlib.Path(__file__).parent
EFFECTIVE = "6 August 2026"

HEAD = """<!doctype html>
<html lang="en"><head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="stylesheet" href="style.css">
</head><body><div class="wrap">
<header>
  <div class="mark"><i></i><i></i><i></i><i></i></div>
  <div><h1>Pushup Pullup Log</h1><div class="lede">{sub}</div></div>
</header>
<nav>
  <a href="./index.html">Overview</a>
  <a href="./privacy.html">Privacy Policy</a>
  <a href="./terms.html">Terms of Use</a>
  <a href="./support.html">Support</a>
</nav>
"""

FOOT = """<footer>
<p>Pushup Pullup Log is developed by MD Shahariar Nazim Joy.<br>
Contact: <a href="mailto:dmjks120@gmail.com">dmjks120@gmail.com</a></p>
<p>&copy; 2026 MD Shahariar Nazim Joy. All rights reserved.</p>
</footer></div></body></html>
"""


def page(name, title, desc, sub, body):
    (HERE / name).write_text(HEAD.format(title=title, desc=desc, sub=sub) + body + FOOT, encoding="utf-8")
    print(name)


# ---------------------------------------------------------------- index

page(
    "index.html",
    "Pushup Pullup Log — Calisthenics Workout Tracker",
    "A bodyweight training log built around progression ladders for push-ups, pull-ups, dips and squats.",
    "Calisthenics workout tracker for iPhone and iPad",
    """
<p>Pushup Pullup Log is a bodyweight training log for people who train with push-ups,
pull-ups, dips, rows and squats instead of barbells. Every movement sits on a
progression ladder with explicit criteria for moving to the harder variation, so you
always know what the next step is and when you have earned it.</p>

<div class="card">
<h2 style="margin-top:0">What is inside</h2>
<ul>
<li><strong>Progression ladders</strong> — knee push-up to full to diamond to archer to one-arm, with the sets and reps that unlock each step.</li>
<li><strong>Advancement prompts</strong> — the app tells you the session you clear the criteria.</li>
<li><strong>Push and pull balance</strong> — a weekly ratio that warns you when pressing volume runs away from pulling volume.</li>
<li><strong>Max-rep testing</strong> — test days charted separately from working sets, so the trend stays honest.</li>
<li><strong>Rest timer</strong> between sets, with an optional alert.</li>
<li><strong>CSV export</strong> of everything you log.</li>
<li><strong>Local only</strong> — no account, no server, no sync, no analytics, no advertising.</li>
</ul>
</div>

<h2>Purchase</h2>
<p>Pushup Pullup Log is a paid app with no free tier and no advertising. Access is
unlocked with one of three in-app purchases, shown in the app in your local App
Store currency:</p>
<table>
<tr><th>Plan</th><th>Length</th><th>Price (US)</th></tr>
<tr><td>Monthly Access</td><td>Auto-renewing, 1 month</td><td>$2.99 / month</td></tr>
<tr><td>Yearly Access</td><td>Auto-renewing, 12 months</td><td>$14.99 / year ($1.25 / month)</td></tr>
<tr><td>Lifetime Access</td><td>One-time purchase, never renews</td><td>$24.99 once</td></tr>
</table>
<p class="small">Subscriptions renew automatically unless auto-renew is turned off at least
24 hours before the end of the current period. Payment is charged to your Apple Account at
confirmation of purchase and on each renewal. Manage or cancel in
Settings › Apple Account › Subscriptions. See the
<a href="./terms.html">Terms of Use</a> and <a href="./privacy.html">Privacy Policy</a>.</p>

<h2>Train sensibly</h2>
<p>Pushup Pullup Log is a training log, not medical advice. Progress gradually, leave reps
in reserve on most sets, and stop any movement that causes pain. Talk to a qualified health
professional before starting a new training programme, especially if you have an injury or a
medical condition. The progression, volume and RPE guidance in the app follows published
sources that are cited inside the app under Settings › Training sources and safety.</p>
""",
)

# ---------------------------------------------------------------- privacy

page(
    "privacy.html",
    "Privacy Policy — Pushup Pullup Log",
    "Privacy policy for the Pushup Pullup Log iOS app. No data is collected.",
    "Privacy Policy",
    f"""
<p class="small">Effective {EFFECTIVE}</p>

<div class="card">
<p style="margin:0"><strong>Short version:</strong> Pushup Pullup Log collects nothing.
There is no account, no server, no analytics, no advertising, no tracking and no cloud sync.
Everything you log stays in the app's own storage on your device.</p>
</div>

<h2>1. Who this policy covers</h2>
<p>This policy applies to the iOS and iPadOS application <strong>Pushup Pullup Log</strong>
("the app"), published by MD Shahariar Nazim Joy ("we", "us"). Contact:
<a href="mailto:dmjks120@gmail.com">dmjks120@gmail.com</a>.</p>

<h2>2. Data we collect</h2>
<p><strong>We do not collect any data.</strong> The app contains no analytics SDK, no
advertising SDK, no crash-reporting service and no third-party software development kits of
any kind. We operate no servers and we have no way to see, receive or access what you enter.</p>

<h2>3. Data you create, stored on your device</h2>
<p>The app stores the following on your device only, inside the app's private container:</p>
<ul>
<li>Movements you train, their category and any notes or form cues you add.</li>
<li>Logged sessions: date, sets, reps, optional added weight, optional RPE, optional rest length, optional session notes.</li>
<li>Progression ladders and which step you are currently on.</li>
<li>Max-rep test records.</li>
<li>App preferences, including your onboarding answers, default rest length and timer settings.</li>
</ul>
<p>This information never leaves your device unless you export it yourself. Deleting the app
removes all of it permanently. Because there is no cloud component, we cannot restore it for you.</p>

<h2>4. Export and sharing</h2>
<p>The CSV export feature writes a file and hands it to the standard iOS share sheet. Where
that file goes is entirely your choice. We receive no copy of it.</p>

<h2>5. Notifications</h2>
<p>If — and only if — you turn on the rest-timer alert in Settings, iOS asks for permission to
send notifications. Those notifications are scheduled locally on your device by the app. No
push server is involved and no device token is transmitted anywhere.</p>

<h2>6. Purchases</h2>
<p>In-app purchases are processed entirely by Apple through the App Store. We never see or
receive your name, email address, payment card or Apple Account details. The app asks
StoreKit whether a valid purchase exists on the device and receives only a yes or no answer.
Apple's handling of purchase data is governed by the
<a href="https://www.apple.com/legal/privacy/">Apple Privacy Policy</a>.</p>

<h2>7. Health data</h2>
<p>The app does not request access to HealthKit, the camera, the microphone, contacts, photos,
location, the calendar, motion data or any other protected resource. It records only what you
type into it.</p>

<h2>8. Children</h2>
<p>The app is not directed at children under 13 and collects no personal information from
anyone, including children. If you believe a child has provided personal information through
the app, please note there is no mechanism by which such information could reach us.</p>

<h2>9. Your rights</h2>
<p>Regulations such as the GDPR and the CCPA give you rights of access, correction, deletion
and portability over personal data held by a company. Because we hold no personal data about
you at all, there is nothing for us to disclose, correct, delete or export. You control your
own data directly: view and edit it in the app, export it with the CSV feature, and delete it
with "Delete all logged sessions" in Settings or by removing the app.</p>

<h2>10. Data sharing and sale</h2>
<p>We do not share, sell, rent, licence or disclose any user data to anyone, because we hold
none. There are no third-party data processors.</p>

<h2>11. Security</h2>
<p>Your training data is protected by the standard iOS application sandbox and by whatever
device passcode, Face ID or Touch ID protection you have enabled. Since nothing is transmitted,
there is no data in transit to intercept.</p>

<h2>12. Changes to this policy</h2>
<p>If this policy changes, the revised version will be published on this page with a new
effective date. Material changes will also be described in the app's release notes.</p>

<h2>13. Contact</h2>
<p>Questions about this policy: <a href="mailto:dmjks120@gmail.com">dmjks120@gmail.com</a></p>
""",
)

# ---------------------------------------------------------------- terms

page(
    "terms.html",
    "Terms of Use (EULA) — Pushup Pullup Log",
    "End User License Agreement and Terms of Use for the Pushup Pullup Log iOS app.",
    "Terms of Use (End User License Agreement)",
    f"""
<p class="small">Effective {EFFECTIVE}</p>

<p>These Terms of Use ("Terms") govern your use of the <strong>Pushup Pullup Log</strong>
application ("the app") for iPhone and iPad, published by MD Shahariar Nazim Joy ("we", "us").
By downloading or using the app you agree to these Terms. If you do not agree, do not use the app.</p>

<div class="card">
<p style="margin:0">These Terms incorporate and supplement Apple's standard
<a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/">Licensed Application
End User License Agreement</a>. Where the two conflict, the Apple standard EULA prevails.</p>
</div>

<h2>1. Licence</h2>
<p>Subject to these Terms and to a valid purchase, we grant you a personal, non-transferable,
non-exclusive licence to use the app on Apple-branded devices that you own or control, as
permitted by the App Store Terms of Service. You may not copy, redistribute, sell, rent,
sublicense, reverse-engineer, decompile or attempt to derive the source code of the app,
except to the extent that such restriction is prohibited by applicable law.</p>

<h2>2. Purchase, pricing and auto-renewal</h2>
<p>Pushup Pullup Log has no free tier. Access to the app requires one of the following in-app
purchases, sold through the App Store in your local currency:</p>
<table>
<tr><th>Title</th><th>Length</th><th>Price (US)</th><th>Renews</th></tr>
<tr><td>Monthly Access</td><td>1 month</td><td>$2.99</td><td>Automatically, every month</td></tr>
<tr><td>Yearly Access</td><td>12 months</td><td>$14.99 ($1.25 / month)</td><td>Automatically, every 12 months</td></tr>
<tr><td>Lifetime Access</td><td>Permanent</td><td>$24.99</td><td>Never — one-time purchase</td></tr>
</table>
<ul>
<li>Payment is charged to your Apple Account at confirmation of purchase.</li>
<li>Subscriptions renew automatically at the price shown unless auto-renew is turned off at
least 24 hours before the end of the current period.</li>
<li>Your Apple Account is charged for renewal within 24 hours prior to the end of the current period.</li>
<li>You can manage subscriptions and turn off auto-renewal in
Settings › Apple Account › Subscriptions after purchase.</li>
<li>Lifetime Access is a one-time non-consumable purchase. It does not renew and is not a subscription.</li>
<li>Prices may differ by territory and may change; any change to a subscription price is
handled by Apple and requires your consent before it takes effect.</li>
</ul>

<h2>3. Refunds</h2>
<p>All purchases are processed by Apple. We cannot issue refunds directly. Refund requests are
made through Apple at <a href="https://reportaproblem.apple.com">reportaproblem.apple.com</a>
and are subject to Apple's policies and to any statutory rights you have.</p>

<h2>4. Restoring a purchase</h2>
<p>Use "Restore Purchases" in the app's Settings screen, or on the purchase screen, to restore
access on a new device or after reinstalling. Restoring requires the same Apple Account used
for the original purchase.</p>

<h2>5. Health, fitness and safety</h2>
<p>The app is a training log and organiser. It is <strong>not</strong> medical advice, a
medical device, a diagnosis, a treatment, or a substitute for professional guidance from a
physician, physiotherapist or qualified coach.</p>
<ul>
<li>Progress gradually and leave reps in reserve on most sets.</li>
<li>Stop any movement that causes pain, and seek professional advice.</li>
<li>Consult a qualified health professional before starting a new training programme,
particularly if you are pregnant, recovering from injury or managing a medical condition.</li>
<li>You train at your own risk and are solely responsible for your own safety.</li>
</ul>
<p>Sources for the training guidance in the app are cited inside the app under
Settings › Training sources and safety.</p>

<h2>6. Your data</h2>
<p>Everything you log stays on your device. We collect nothing. See the
<a href="./privacy.html">Privacy Policy</a>. You are responsible for your own backups; the
CSV export feature exists for this purpose. Deleting the app deletes your data permanently
and irreversibly.</p>

<h2>7. Acceptable use</h2>
<p>Do not use the app for any unlawful purpose, and do not attempt to circumvent the purchase
mechanism, tamper with the app, or interfere with its operation on any device you do not own.</p>

<h2>8. Intellectual property</h2>
<p>The app, its name, its icon, its interface, its progression-ladder content and all related
materials are owned by MD Shahariar Nazim Joy and are protected by copyright and other laws.
Training data you enter belongs to you.</p>

<h2>9. Disclaimer of warranties</h2>
<p>To the maximum extent permitted by law, the app is provided "as is" and "as available",
without warranties of any kind, express or implied, including merchantability, fitness for a
particular purpose and non-infringement. We do not warrant that the app will be uninterrupted
or error-free.</p>

<h2>10. Limitation of liability</h2>
<p>To the maximum extent permitted by law, we are not liable for any indirect, incidental,
special, consequential or punitive damages, or for any loss of data, profits or training
records, arising out of your use of or inability to use the app. Our total aggregate liability
is limited to the amount you actually paid for the app in the twelve months preceding the
claim. Nothing in these Terms limits liability that cannot be limited by law, including
liability for death or personal injury caused by negligence.</p>

<h2>11. Third-party beneficiary</h2>
<p>Apple Inc. and its subsidiaries are third-party beneficiaries of these Terms and, upon your
acceptance, have the right to enforce them against you. Apple has no obligation whatsoever to
furnish any maintenance or support services with respect to the app.</p>

<h2>12. Termination</h2>
<p>This licence is effective until terminated. It terminates automatically if you breach these
Terms. On termination you must stop using the app and delete all copies. Subscription billing
is ended by cancelling in Settings › Apple Account › Subscriptions.</p>

<h2>13. Governing law</h2>
<p>These Terms are governed by the laws of the People's Republic of Bangladesh, without regard
to conflict of law rules, and without prejudice to any mandatory consumer protection rights
you have in your country of residence.</p>

<h2>14. Changes</h2>
<p>We may update these Terms. The current version is always published on this page with its
effective date. Continued use after a change constitutes acceptance.</p>

<h2>15. Contact</h2>
<p><a href="mailto:dmjks120@gmail.com">dmjks120@gmail.com</a></p>
""",
)

# ---------------------------------------------------------------- support

page(
    "support.html",
    "Support — Pushup Pullup Log",
    "Help, frequently asked questions and contact details for Pushup Pullup Log.",
    "Support and frequently asked questions",
    """
<div class="card">
<p style="margin:0"><strong>Need a hand?</strong> Email
<a href="mailto:dmjks120@gmail.com">dmjks120@gmail.com</a>. Include your iOS version, your
device model and the app version from Settings › Version. Replies usually arrive within two
business days.</p>
</div>

<h2>Getting started</h2>
<h3>How do progression ladders work?</h3>
<p>Every movement sits on an ordered list of variations, from easiest to hardest. Each step
carries a criterion, for example "3 sets of 8 reps". When one of your logged sessions contains
that many sets at that many reps, the app marks the step cleared and offers the next variation.
Accepting is optional — staying another week is always allowed.</p>

<h3>Can I move a ladder myself?</h3>
<p>Yes. Open Ladders, tap the movement, then tap any step to train there instead. Nothing is
locked.</p>

<h3>How do I add my own movement?</h3>
<p>Ladders › + . Give it a name and a category, then list the variations from easiest to
hardest and set the sets-and-reps criterion.</p>

<h3>What is the push to pull ratio?</h3>
<p>Push reps this week divided by pull reps this week. Between roughly 0.6 and 1.7 the app
treats them as balanced. Outside that range you get a note explaining which side is running
ahead. It is a training-balance guide, not a diagnosis.</p>

<h3>Why are max tests separate from my sets?</h3>
<p>An all-out set distorts weekly volume. Recording it as a max test keeps your working-set
trend comparable week to week and gives the max-rep chart its own honest line.</p>

<h3>How do I count unilateral movements?</h3>
<p>Turn on "Counted per side" when editing the movement, then log reps per side.</p>

<h2>Purchases</h2>
<h3>What does the app cost?</h3>
<p>Monthly Access $2.99 / month, Yearly Access $14.99 / year ($1.25 / month), or Lifetime
Access $24.99 once. Prices are shown in your local currency inside the app. There is no free
tier and no advertising.</p>

<h3>I paid but the app still asks me to buy.</h3>
<p>Open Settings inside the app and tap <strong>Restore Purchases</strong>. Make sure you are
signed in with the same Apple Account used for the original purchase. If it still does not
unlock, email us and we will help.</p>

<h3>How do I cancel a subscription?</h3>
<p>iOS Settings › tap your name › Subscriptions › Pushup Pullup Log › Cancel Subscription.
The in-app Settings screen has a "Manage Subscription" shortcut that opens the same place.
Lifetime Access is a one-time purchase and has nothing to cancel.</p>

<h3>How do I get a refund?</h3>
<p>Refunds are handled by Apple at
<a href="https://reportaproblem.apple.com">reportaproblem.apple.com</a>.</p>

<h2>Data</h2>
<h3>Is my data backed up or synced?</h3>
<p>No. The app has no cloud sync and no account. Everything lives on the device. Use
Settings › Export everything as CSV to keep your own copy.</p>

<h3>Will deleting the app delete my log?</h3>
<p>Yes, permanently. Export first if you want to keep it.</p>

<h3>Do you collect anything about me?</h3>
<p>Nothing at all. No analytics, no advertising, no tracking, no third-party SDKs. See the
<a href="./privacy.html">Privacy Policy</a>.</p>

<h2>Troubleshooting</h2>
<h3>The rest timer alert never fires.</h3>
<p>Turn on "Alert when rest is over" in the app's Settings and allow notifications when iOS
asks. If you declined earlier, enable them in iOS Settings › Notifications › Pushup Pullup Log.</p>

<h3>Charts look empty.</h3>
<p>The weekly volume chart covers the last eight weeks and the max-rep chart needs at least
two recorded tests before it draws a line.</p>

<h2>Contact</h2>
<p>Email: <a href="mailto:dmjks120@gmail.com">dmjks120@gmail.com</a><br>
Developer: MD Shahariar Nazim Joy</p>
<p>See also the <a href="./privacy.html">Privacy Policy</a> and the
<a href="./terms.html">Terms of Use</a>.</p>
""",
)
