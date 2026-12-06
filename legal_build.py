# legal_build.py  --  ONE source for the website pages AND the in-app pages.
# 1) Edit the CONFIG block below.   2) Run:  python legal_build.py
# It writes terms.html, privacy.html, delete-account.html, data-deletion.html
# (upload to your GitHub Pages site) and legalContent.js (goes to src/utils/).
import html, json, pathlib, re

# ───────────────────────── CONFIG: fill these in ─────────────────────────
EMAIL    = 'billsmartapp@gmail.com'
OPERATOR = '[YOUR LEGAL NAME OR BUSINESS NAME]'
CITY     = '[CITY, STATE]'
UPDATED  = '6 December 2026'
PAYMENT  = '[PAYMENT PROVIDER, e.g. Google Play Billing]'
RENEWAL  = '[Say whether plans renew automatically. Example: Plans do not renew by themselves. You choose to renew when a plan ends.]'
REFUND   = '[Write your refund and cancellation rule here.]'
OUT = pathlib.Path(__file__).parent
# ─────────────────────────────────────────────────────────────────────────

FILES = {'terms': 'terms.html', 'privacy': 'privacy.html',
         'delete': 'delete-account.html', 'data': 'data-deletion.html'}
NAV = [('Home', 'index.html', None), ('Privacy Policy', 'privacy.html', 'privacy'),
       ('Terms &amp; Conditions', 'terms.html', 'terms'),
       ('Delete Account', 'delete-account.html', 'delete'),
       ('Data Deletion', 'data-deletion.html', 'data')]

def OL(*items): return ('ol', list(items))
def CONTACT(text): return ('contact', text)

# ═══════════════════════════ TERMS ═══════════════════════════
TERMS = dict(title='Terms of Service', tag='The rules for using Bill Smart.', sections=[
 ('1. Agreeing to these terms', [
  f'These Terms of Service apply when you use BillSmart (the "App"), which is run by {OPERATOR} ("we", "us"). By ticking the box on the login screen and using the App, you agree to these Terms and to our [Privacy Policy](app:privacy). If you do not agree, please do not use the App.',
  'BillSmart is meant for business use by people who are **18 years or older**.']),
 ('2. Your account', [[
  'You can sign in with Google or with an email and password.',
  'Give us correct information and keep it up to date.',
  'You are responsible for everything done under your account, and for keeping your login safe.',
  'Tell us quickly if you think someone else is using your account.']]),
 ('3. What BillSmart does', [
  'BillSmart helps distributors, wholesalers and retailers make invoices and manage products, stock, customers, ledger and expenses.',
  'The App is a tool. It is **not** accounting, tax or legal advice. Totals, discounts and GST are worked out from the figures you enter, so please check every invoice before you share or print it. You stay responsible for your tax returns, GST filings and other legal duties.']),
 ('4. Your data and your customers\' data', [
  'You own the data you enter. You allow us to store and process it only to run the App for you.',
  'You are responsible for what you enter and for having the right to use it. This includes the names, phone numbers and addresses of **your own customers**. For that information, you decide why and how it is used, and we only store it on your behalf. Please tell your customers how you use their details, as the law requires.']),
 ('5. Keep your own records', [[
  'How long old invoices stay in the App depends on your plan, and the period is shown in the App.',
  'Older invoices may be deleted automatically when that period ends.',
  'The law may require you to keep invoices and GST records for several years. Please check the period with your accountant or CA.',
  'So please keep your own copies. Use **Settings → Download backup**, and share or print your invoices.',
  'We take reasonable care of your data, but we are not responsible for data you did not back up.']]),
 ('6. Plans, prices and payments', [
  'BillSmart has a free plan and paid plans. The features, price and length of each plan are shown in the App before you pay.',
  f'Payments are handled by {PAYMENT}. We do not see or store your card, UPI or bank login details.',
  RENEWAL]),
 ('7. Cancellation and refunds', [
  REFUND,
  'Deleting your account does not by itself cancel or refund a paid plan.']),
 ('8. Advertisements', [
  'The free plan may show advertisements (for example a banner ad) provided by Google AdMob. Google decides which ads appear. See our [Privacy Policy](app:privacy) for your ad choices.']),
 ('9. Acceptable use', [[
  'Do not use the App for anything illegal or dishonest, including fake invoices or tax evasion.',
  'Do not hack, copy, reverse engineer, overload or damage the App or its servers.',
  'Do not upload harmful files, or a logo, signature or QR code that you have no right to use.',
  'Do not share or resell your account to get around plan limits.']]),
 ('10. Third-party services', [
  'BillSmart relies on other services: Google Firebase (login and analytics), Supabase (storing your data and files), Google AdMob (ads), an online service that converts product names to Hindi, and our payment provider. They have their own terms and privacy policies. We cannot control them, but we choose them with care.']),
 ('11. Deleting your account', [
  'You can delete your account at any time inside the App: **Settings → Delete my account**. You can also ask us by email. See [Delete Account](app:delete) for the steps and for what we keep.']),
 ('12. Suspension and ending', [
  'We may suspend or end your access if you break these Terms, misuse the App, or if the law requires it. You can stop using the App at any time.']),
 ('13. Our rights', [
  'The App, its name, logo and design belong to us. You may use it for your business, but you may not copy it or use our branding without permission.']),
 ('14. No promises of perfect service', [
  'The App is provided "as is". We do not promise that it will always work, or be free of errors or delays.']),
 ('15. Limit of liability', [
  'As far as the law allows, we are not responsible for indirect loss such as lost profit, lost business or lost data, or for problems caused by wrong figures you enter or by how you use your invoices for tax or legal purposes. Our total responsibility for any claim is limited to the amount you paid us in the 12 months before the claim.']),
 ('16. Changes to these terms', [
  'We may update these Terms. If a change is important, we will tell you in the App and may ask you to accept again. If you keep using the App after a change, you accept it, unless the law needs your fresh consent.']),
 ('17. Governing law', [
  f'These Terms follow the laws of India. The courts at {CITY} can hear disputes, subject to any rights you have under the law.']),
 ('18. Contact and complaints', [
  CONTACT(f'**Questions, complaints or data requests**\nEmail us at [{EMAIL}](mailto:{EMAIL}) and write "Grievance" in the subject if it is a complaint. We will reply as soon as reasonably possible.')]),
])

# ═══════════════════════════ PRIVACY ═══════════════════════════
PRIVACY = dict(title='Privacy Policy', tag='How Bill Smart collects, uses and protects your information.', sections=[
 ('About this policy', [
  f'This Privacy Policy explains what information BillSmart collects, why we collect it, who can see it, and what choices you have. BillSmart is run by {OPERATOR}. We ask for your consent on the login screen before we collect your information. This policy is written with India\'s Digital Personal Data Protection Act, 2023 in mind.']),
 ('1. Information we collect', [[
  '**Account details:** your name, your email address and, if you use Google sign-in, basic Google profile details.',
  '**Business details you enter:** business name, owner name, address, phone number, GSTIN, invoice settings, and your logo, signature and payment QR code.',
  '**Business records you create:** products and prices, stock, customers (names, phone numbers, addresses), invoices, ledger entries, expenses, reminders and notes.',
  '**Plan and payment records:** your plan, its dates and a payment reference. We do not store your card, UPI or bank login details.',
  '**Device and usage information:** app activity, device type, crash logs and, when ads are shown, your advertising ID.',
  '**Data transfer:** if you use Transfer data, the email address you send to and the data you choose to send.']]),
 ('2. Why we use your information', [[
  'To create and protect your account and to keep your data in sync across your devices.',
  'To provide the App features: invoices, stock, customers, ledger and expenses.',
  'To show ads on the free plan.',
  'To fix bugs and improve the App, using analytics and crash logs.',
  'To convert product names to Hindi when you turn on Hindi bills.',
  'To manage plans and payments, answer your questions and meet legal duties.'],
  'We use your information only for these purposes.']),
 ('3. Your consent', [
  'We collect and use your information based on your consent, which you give by ticking the box at login. We save the date and the version of the Terms and Privacy Policy you accepted. You can withdraw your consent at any time (see "Your rights"). If you withdraw it, parts of the App may stop working.']),
 ('4. Who we share information with', [[
  '**Google Firebase:** sign-in and analytics.',
  '**Supabase:** storing your database records and your files (logo, signature, QR code).',
  '**Google AdMob:** showing ads. See section 5.',
  '**Hindi conversion service:** when you turn on Hindi bills, the **product names** on that bill are sent to an online transliteration service. Customer details are not sent.',
  '**Payment provider:** to process your plan payment.'],
  'We do not sell your personal information. We may share it if the law requires, or to protect our rights and the safety of others. These services follow their own privacy policies, for example [Google\'s Privacy Policy](https://policies.google.com/privacy).']),
 ('5. Advertisements', [
  'The free plan may show ads through Google AdMob. AdMob can use your device identifiers and usage data to show personalised or non-personalised ads. You can reset your advertising ID or opt out of ad personalisation in your phone settings.']),
 ('6. Where your data is stored and how we protect it', [
  'Your data is stored with our service providers (Firebase and Supabase). Their servers may be outside India. Data is sent over secure connections, and access is limited by rules that let each user reach only their own data. No system is completely secure. If a data breach affects you, we will tell you and the authorities as the law requires.']),
 ('7. How long we keep your information', [[
  'We keep your data while your account is active.',
  'How long old invoices stay in the App depends on your plan. Older invoices may be deleted automatically after that period.',
  'When you delete your account, we delete your business data and files (see [Delete Account](app:delete)).',
  'We may keep plan and payment records for as long as accounting, tax or other laws require.']]),
 ('8. Your rights', [[
  '**Access:** see your data in the App, and use **Settings → Download backup** to get a copy.',
  '**Correction:** edit your details and records in the App.',
  '**Deletion:** use **Settings → Delete my account**, or email us.',
  '**Withdraw consent:** email us, or delete your account.',
  '**Complaints:** write to us at the email below. If we do not resolve it, you may complain to the Data Protection Board of India.',
  '**Nominate someone:** you may name another person to use your rights if you die or cannot act for yourself.']]),
 ('9. Your customers\' data', [
  'If you are a BillSmart user, you decide what customer information you store, and you are responsible for it (see the [Terms](app:terms)). If you are a customer of a business that uses BillSmart and want your details corrected or removed, please ask that business first, or write to us.']),
 ('10. Children', [
  'BillSmart is for people aged **18 or older**. We do not knowingly collect information from anyone younger. If we learn that we have, we will delete it.']),
 ('11. Changes to this policy', [
  'We may update this policy. If a change is important, we will tell you in the App and may ask for your consent again. The date at the top shows when it was last updated.']),
 ('12. Contact and complaints', [
  CONTACT(f'**Questions, complaints or data requests**\nEmail us at [{EMAIL}](mailto:{EMAIL}). Write "Grievance" in the subject if it is a complaint.')]),
])

# ═══════════════════════════ DELETE ACCOUNT ═══════════════════════════
DELETE = dict(title='Delete Account', tag='Delete your Bill Smart account and its data.', sections=[
 ('Option 1: Delete inside the App (fastest)', [
  OL('Open BillSmart and log in.',
     'Go to **Settings** and scroll to the bottom.',
     'Tap **Delete my account**.',
     'Read the warning, type **DELETE**, and tap **Delete forever**.'),
  'If the App asks you to log in again first, do that and repeat the steps. This is a security step from Google. Deleting inside the App takes effect straight away.']),
 ('Option 2: Ask us by email', [
  OL('Send an email from the email address you used to sign up.',
     'Use the subject **Delete My BillSmart Account**.',
     'Write your registered email address in the message.'),
  CONTACT(f'**Email**\n[{EMAIL}](mailto:{EMAIL}?subject=Delete%20My%20BillSmart%20Account)'),
  'We process email requests within 30 days after we confirm it is you.']),
 ('What is deleted', [[
  'Your account and login.',
  'Your business details and settings.',
  'Your products, customers, invoices, ledger, expenses and stock records.',
  'Your logo, signature and payment QR files.',
  'Data saved on the phone you delete from.']]),
 ('What we may keep', [
  'Plan and payment records may be kept for as long as accounting, tax or other laws require. They are kept only for that purpose. See our [Privacy Policy](app:privacy).']),
 ('Before you delete', [[
  'Deleting cannot be undone. Use **Settings → Download backup** first if you want a copy.',
  'A paid plan will not continue after deletion, and it is not refunded automatically. See the refund rule in our [Terms](app:terms).']]),
])

# ═══════════════════════════ DATA DELETION ═══════════════════════════
DATA = dict(title='Delete Data', tag='Remove specific data without deleting your account.', sections=[
 ('Delete data inside the App', [[
  'Delete products you have added.',
  'Delete customer details.',
  'Delete invoices and invoice history.'],
  'You do not need to delete your account to do this.']),
 ('Get a copy first', [
  'Use **Settings → Download backup** to save your data as a file on your phone.']),
 ('Need more help?', [
  'If you cannot delete something yourself, email us and tell us what to remove.',
  CONTACT(f'**Email**\n[{EMAIL}](mailto:{EMAIL})')]),
 ('Data retention', [
  'How long old invoices stay in the App depends on your plan. Older invoices may be deleted automatically after that period. Plan and payment records may be kept as the law requires.']),
 ('Delete the whole account', [
  'To remove your account and all your data, see [Delete Account](app:delete).']),
])

DOCS = {'terms': TERMS, 'privacy': PRIVACY, 'delete': DELETE, 'data': DATA}

CSS = open(OUT / 'style.css').read() if (OUT / 'style.css').exists() else ''

def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', s)
    def link(m):
        text, url = m.group(1), m.group(2)
        if url.startswith('app:'):
            return f'<a href="{FILES[url[4:]]}">{text}</a>'
        ext = ' target="_blank" rel="noopener noreferrer"' if url.startswith('http') else ''
        return f'<a href="{url}"{ext}>{text}</a>'
    return re.sub(r'\[([^\]]+)\]\(([^)]+)\)', link, s)

def block_html(b):
    if isinstance(b, str):
        return f'<p>{inline(b)}</p>'
    if isinstance(b, list):
        return '<ul>' + ''.join(f'<li>{inline(i)}</li>' for i in b) + '</ul>'
    kind, v = b
    if kind == 'ol':
        return '<ol class="steps">' + ''.join(f'<li><span>{inline(i)}</span></li>' for i in v) + '</ol>'
    return '<div class="contact"><p>' + '<br>'.join(inline(x) for x in v.split('\n')) + '</p></div>'

def page_html(key):
    d = DOCS[key]
    body = [f'<div class="meta"><p><strong>Last updated:</strong> {UPDATED}</p></div>']
    for h, blocks in d['sections']:
        body.append(f'<h2>{html.escape(h, quote=False)}</h2>')
        body += [block_html(b) for b in blocks]
    nav = ''.join(
        f'<a href="{href}"' + (' aria-current="page"' if k == key else '') + f'>{label}</a>'
        for label, href, k in NAV)
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Bill Smart – {d['title']}</title>
<meta name="theme-color" content="#14532d">
<style>
{CSS}
</style>
</head>
<body>
<header>
  <div class="wrap">
    <div class="top"><a href="index.html">&larr; Bill Smart</a></div>
    <h1>{d['title']}</h1>
    <p class="tag">{d['tag']}</p>
  </div>
</header>
<main class="wrap">
  <div class="card">
{chr(10).join(body)}
  </div>
  <nav class="links" aria-label="Other pages">{nav}</nav>
</main>
<footer>&copy; 2026 Bill Smart. All rights reserved.</footer>
</body>
</html>
'''

def block_js(b):
    if isinstance(b, str):  return {'t': 'p', 'v': b}
    if isinstance(b, list): return {'t': 'ul', 'v': b}
    return {'t': b[0], 'v': b[1]}

for key in DOCS:
    (OUT / FILES[key]).write_text(page_html(key), encoding='utf-8')

js = {k: {'title': d['title'], 'tag': d['tag'], 'updated': UPDATED,
          'sections': [{'h': h, 'blocks': [block_js(b) for b in blocks]} for h, blocks in d['sections']]}
      for k, d in DOCS.items()}
(OUT / 'legalContent.js').write_text(
    '// GENERATED by legal_build.py. Do not edit by hand: change the script and run it again.\n'
    'export const LEGAL = ' + json.dumps(js, indent=2, ensure_ascii=False) + ';\n',
    encoding='utf-8')
print('done')
