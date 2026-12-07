import os, re
SITE='/home/claude/site'

ICONS = {
 'scan':'<path d="M3 7V5a2 2 0 0 1 2-2h2M17 3h2a2 2 0 0 1 2 2v2M21 17v2a2 2 0 0 1-2 2h-2M7 21H5a2 2 0 0 1-2-2v-2"/><path d="M7 12h10"/>',
 'word':'<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5"/><path d="M8.5 12.5l1.2 5 1.8-4 1.8 4 1.2-5"/>',
 'image':'<rect x="3" y="4" width="18" height="16" rx="2"/><circle cx="9" cy="10" r="2"/><path d="M21 16l-5-5-8 9"/>',
 'slides':'<rect x="3" y="4" width="18" height="12" rx="2"/><path d="M12 16v4M8 20h8"/><path d="M10 8.5v4l3.5-2z"/>',
 'images':'<rect x="7" y="3" width="14" height="14" rx="2"/><path d="M3 7v12a2 2 0 0 0 2 2h12"/><circle cx="12" cy="8" r="1.5"/><path d="M21 13l-4-4-6 7"/>',
 'merge':'<path d="M6 3v6a6 6 0 0 0 6 6h0a6 6 0 0 1 6 6"/><path d="M18 3v6a6 6 0 0 1-6 6"/><path d="M3 6l3-3 3 3M15 6l3-3 3 3"/>',
 'split':'<path d="M12 21v-7"/><path d="M12 14L5 5M12 14l7-9"/><path d="M5 9V5h4M19 9V5h-4"/>',
 'compress':'<path d="M4 14h6v6M20 10h-6V4M14 10l7-7M3 21l7-7"/>',
 'lock':'<rect x="4" y="11" width="16" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/>',
 'drop':'<path d="M12 3s6 6.5 6 11a6 6 0 0 1-12 0c0-4.5 6-11 6-11z"/><path d="M9 14a3 3 0 0 0 3 3"/>',
 'id':'<rect x="2.5" y="5" width="19" height="14" rx="2"/><circle cx="8.5" cy="11" r="2.2"/><path d="M5.5 16c.7-1.6 1.8-2.3 3-2.3s2.3.7 3 2.3M14 10h4.5M14 13.5h3"/>',
 'book':'<path d="M12 6c-2-1.5-5-2-8-2v14c3 0 6 .5 8 2 2-1.5 5-2 8-2V4c-3 0-6 .5-8 2z"/><path d="M12 6v14"/>',
 'layers':'<path d="M12 3l9 5-9 5-9-5z"/><path d="M3 13l9 5 9-5"/>',
 'type':'<path d="M4 7V5h16v2M9 19h6M12 5v14"/>',
 'table':'<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 10h18M3 15h18M9 4v16M15 4v16"/>',
 'pen':'<path d="M3 21c3-1 5-3 6-6l8-8a2.1 2.1 0 0 0-3-3l-8 8c-3 1-5 3-6 6z"/><path d="M14 5l3 3"/><path d="M13 21h8"/>',
 'folder':'<path d="M3 7a2 2 0 0 1 2-2h4l2 2h8a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/>',
 'shield':'<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M9 12l2 2 4-4"/>',
 'check':'<path d="M20 6L9 17l-5-5"/>',
 'x':'<path d="M18 6L6 18M6 6l12 12"/>',
 'phone':'<rect x="7" y="2" width="10" height="20" rx="2"/><path d="M11 18h2"/>',
 'cloudoff':'<path d="M3 3l18 18"/><path d="M8 8a5 5 0 0 0-1 0 4 4 0 0 0 0 8h9.5M19.5 16.3A3.5 3.5 0 0 0 17 10h-1a6 6 0 0 0-5.3-4.9"/>',
 'eye':'<path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
 'infinity':'<path d="M18.2 8.5c-2.4 0-4 3.5-6.2 3.5S7.8 8.5 5.8 8.5a3.5 3.5 0 0 0 0 7c2 0 3.8-3.5 6.2-3.5s3.8 3.5 6.2 3.5a3.5 3.5 0 0 0 0-7z"/>',
 'noads':'<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M4 20L20 4"/>',
 'tool':'<path d="M14.7 6.3a4 4 0 0 0-5.4 5.4L3 18l3 3 6.3-6.3a4 4 0 0 0 5.4-5.4l-2.5 2.5-2.4-.6-.6-2.4z"/>',
 'cap':'<path d="M2 9l10-5 10 5-10 5z"/><path d="M6 11v5c3 2 9 2 12 0v-5"/>',
 'brief':'<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M8 7V5a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2M3 13h18"/>',
 'home':'<path d="M3 11l9-7 9 7"/><path d="M5 10v10h14V10"/>',
 'store':'<path d="M3 9l2-5h14l2 5"/><path d="M3 9h18v2a3 3 0 0 1-6 0 3 3 0 0 1-6 0 3 3 0 0 1-6 0z"/><path d="M5 13v7h14v-7"/>',
}
def ic(name, cls='icon'):
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true">{ICONS[name]}</svg>'

APPLE='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M16.4 12.6c0-2.6 2.1-3.8 2.2-3.9-1.2-1.8-3.1-2-3.7-2-1.6-.2-3.1.9-3.9.9-.8 0-2-.9-3.4-.9-1.7 0-3.3 1-4.2 2.6-1.8 3.1-.5 7.7 1.3 10.2.9 1.2 1.9 2.6 3.2 2.6 1.3-.1 1.8-.8 3.3-.8 1.6 0 2 .8 3.4.8 1.4 0 2.3-1.3 3.1-2.5 1-1.4 1.4-2.8 1.4-2.9 0 0-2.7-1-2.7-4.1zM13.9 5c.7-.9 1.2-2 1-3.2-1 0-2.3.7-3 1.6-.7.8-1.2 2-1.1 3.1 1.2.1 2.3-.6 3.1-1.5z"/></svg>'
PLAY='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4.2 2.4c-.3.3-.4.7-.4 1.2v16.8c0 .5.1.9.4 1.2l9.4-9.6z" opacity=".9"/><path d="M16.8 15.2l-3.2-3.2 3.2-3.2 3.6 2c1 .6 1 1.8 0 2.4z" opacity=".75"/><path d="M13.6 12l-9.4 9.6c.4.4 1 .4 1.6.1l11-6.5z" opacity=".6"/><path d="M13.6 12L4.2 2.4c.4-.4 1-.4 1.6-.1l11 6.5z"/></svg>'

def stores(note=True):
    s = f'''<div class="store-row">
  <a class="store" href="#download" aria-label="Download on the App Store (coming soon)">{APPLE}<span><small>Coming soon on the</small><strong>App Store</strong></span></a>
  <a class="store" href="#download" aria-label="Get it on Google Play (coming soon)">{PLAY}<span><small>Coming soon on</small><strong>Google Play</strong></span></a>
</div>'''
    if note: s += '\n<p class="soon">Launching soon on iPhone and Android. Free to download.</p>'
    return s

def header(active=''):
    return f'''<header class="site-header"><div class="wrap">
  <a class="brand" href="/"><span class="logo">{ic('infinity')}</span>PayOnce <b>Apps</b></a>
  <nav class="site-nav" aria-label="Main">
    <a href="/lifetimescan/#tools">PDF tools</a>
    <a href="/lifetimescan/#features">Features</a>
    <a href="/lifetimescan/#pricing">Pricing</a>
    <a href="/lifetimescan/support/">Support</a>
  </nav>
  <a class="btn btn-primary btn-get" href="/lifetimescan/#download">{ic('phone')}<span class="long">Get LifetimeScan</span><span class="short">Get app</span></a>
</div></header>'''

FOOTER = f'''<footer class="site-footer"><div class="wrap">
  <div class="cols">
    <div><a class="brand" href="/"><span class="logo">{ic('infinity')}</span>PayOnce <b>Apps</b></a>
      <p>Useful apps you pay for once and own forever. No subscriptions, no ads.</p></div>
    <div><h4>LifetimeScan</h4><a href="/lifetimescan/">Overview</a><a href="/lifetimescan/#tools">PDF tools</a><a href="/lifetimescan/#pricing">Pricing</a></div>
    <div><h4>Help</h4><a href="/lifetimescan/support/">Support &amp; FAQ</a><a href="mailto:support@payonceapps.app">support@payonceapps.app</a></div>
    <div><h4>Legal</h4><a href="/lifetimescan/privacy/">Privacy policy</a><a href="/lifetimescan/terms/">Terms of use</a></div>
  </div>
  <div class="bottom"><span>© 2026 PayOnce Apps · Michael Wijaya</span><span>Made for people who are tired of subscriptions.</span></div>
</div></footer>'''

def page(path, title, desc, body):
    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta name="theme-color" content="#0F766E">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Crect width='24' height='24' rx='6' fill='%230F766E'/%3E%3Cpath d='M17.6 9c-2 0-3.4 3-5.6 3S8.4 9 6.6 9a3 3 0 0 0 0 6c1.8 0 3.4-3 5.4-3s3.6 3 5.6 3a3 3 0 0 0 0-6z' fill='none' stroke='white' stroke-width='1.8'/%3E%3C/svg%3E">
<link rel="stylesheet" href="/style.css">
</head>
<body>
{header()}
{body}
{FOOTER}
</body>
</html>
'''
    full = os.path.join(SITE, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, 'w', encoding='utf-8').write(html)

# ------------------------------------------------------------ product page
TOOLS = [
 ('scan','c-teal','Scan to PDF','Auto edge detection and perspective correction.'),
 ('word','c-blue','PDF to Word','Editable .docx text, from scans or PDFs.'),
 ('table','c-green','PDF to Excel / CSV','Tables from bank statements and invoices.'),
 ('image','c-orange','PDF to JPG','Every page as a high-quality image.'),
 ('slides','c-red','PDF to PowerPoint','One slide per page, ready to present.'),
 ('images','c-purple','Images to PDF','Turn photos into one tidy PDF.'),
 ('merge','c-teal','Merge PDF','Combine files in the order you choose.'),
 ('split','c-slate','Split PDF','Every page, or your own page ranges.'),
 ('compress','c-amber','Compress PDF','Smaller files for email and uploads.'),
 ('lock','c-pink','Protect PDF','Add a password (AES-128 encryption).'),
 ('drop','c-blue','Watermark &amp; page numbers','Mark files CONFIDENTIAL, number pages.'),
 ('pen','c-green','Sign documents','Draw your signature and place it anywhere.'),
 ('type','c-orange','Text recognition (OCR)','Copy and search text in your scans.'),
 ('id','c-purple','ID card scan','Both sides at real size on one A4 page.'),
 ('book','c-red','Book scan','Split two-page spreads automatically.'),
 ('layers','c-slate','Batch scan','Scan many documents in a row.'),
]
tools_html = '\n'.join(f'''<div class="tool"><span class="ti {c}">{ic(i)}</span><div><h3>{t}</h3><p>{d}</p></div></div>''' for i,c,t,d in TOOLS)

CATS = [
 ('scan','Scan',['Documents, receipts, notes','ID cards (front + back)','Books and two-page spreads','Batch scanning']),
 ('word','Convert',['PDF to Word, Excel, CSV','PDF to JPG and PowerPoint','Images to PDF','Searchable PDF']),
 ('tool','Edit PDF',['Merge and split','Compress','Password protection','Watermark, page numbers, signatures']),
 ('folder','Organize &amp; secure',['Folders and full-text search','App lock with Face ID / fingerprint','One-file backup','Print and share anywhere']),
]
cats_html = '\n'.join(f'''<div class="cat"><div class="ci">{ic(i)}</div><h3>{t}</h3><ul>{''.join(f'<li>{x}</li>' for x in items)}</ul></div>''' for i,t,items in CATS)

def lis(items): return ''.join(f'<li>{ic("check")}<span>{x}</span></li>' for x in items)

product = f'''
<section class="hero"><div class="wrap">
  <div>
    <span class="eyebrow"><span class="dot"></span>No subscription. Ever.</span>
    <h1>The scanner app you <span class="accent">pay for once.</span></h1>
    <p class="lead">Scan, convert, sign and protect your documents. PDF, Word, Excel, JPG and PowerPoint tools in one app. Your files never leave your phone.</p>
    {stores()}
    <ul class="checks">
      <li>{ic('check')}One-time $14.99 unlock</li>
      <li>{ic('check')}No ads</li>
      <li>{ic('check')}Files stay on your phone</li>
      <li>{ic('check')}2-day free trial</li>
    </ul>
  </div>
  <div class="phone-stage" aria-hidden="true">
    <div class="blob"></div>
    <div class="phone"><div class="screen">
      <div class="bar">LifetimeScan</div>
      <div class="search"></div>
      <div class="docgrid">
        <div class="doc"><div class="thumb t2"></div><div class="name"></div><div class="name s"></div></div>
        <div class="doc"><div class="thumb"></div><div class="name"></div><div class="name s"></div></div>
        <div class="doc"><div class="thumb"></div><div class="name"></div><div class="name s"></div></div>
        <div class="doc"><div class="thumb t2"></div><div class="name"></div><div class="name s"></div></div>
      </div>
      <div class="fab">{ic('scan')}Scan</div>
    </div></div>
    <div class="float-card fc1"><span class="badge">{ic('word')}</span>PDF → Word</div>
    <div class="float-card fc2"><span class="badge">{ic('table')}</span>Bank statement → Excel</div>
    <div class="float-card fc3"><span class="badge">{ic('lock')}</span>Password protected</div>
  </div>
</div></section>

<section id="tools"><div class="wrap">
  <div class="section-head"><span class="kicker">PDF tools</span><h2>Every document tool you need, in your pocket</h2>
  <p>Convert, edit and organize files right on your phone. No upload, no account, no waiting for a server.</p></div>
  <div class="tools">{tools_html}</div>
</div></section>

<section class="soft"><div class="wrap">
  <div class="section-head"><span class="kicker">All-in-one</span><h2>One app instead of five</h2>
  <p>Scanner, converter, PDF editor and secure document folder. All included in a single purchase.</p></div>
  <div class="cats">{cats_html}</div>
</div></section>

<section id="features"><div class="wrap">
  <div class="feature">
    <div class="f-art"><div class="paper corners"><span class="c c1"></span><span class="c c2"></span><span class="c c3"></span><span class="c c4"></span>
      <div class="ln w60"></div><div class="ln"></div><div class="ln w80"></div><div class="ln"></div><div class="ln w60"></div><div class="ln"></div><div class="ln w80"></div><div class="ln"></div><div class="ln w60"></div></div></div>
    <div><span class="kicker" style="color:var(--teal);font-weight:800">SCAN</span>
      <h3>Sharp, straight scans in a second</h3>
      <p>Point your camera and LifetimeScan finds the edges, flattens the page and cleans it up. Perfect for contracts, receipts, school notes and IDs.</p>
      <ul>{lis(['Automatic edge detection and capture','Black &amp; white, grayscale and enhanced filters','Up to 100 pages per scan','ID card and book modes'])}</ul></div>
  </div>
  <div class="feature rev">
    <div class="f-art"><div class="sheet"><table>
      <tr><th>Date</th><th>Description</th><th style="text-align:right">Amount</th></tr>
      <tr><td>02/11</td><td>Grocery store</td><td class="n">-54.20</td></tr>
      <tr><td>03/11</td><td>Salary</td><td class="n">2,450.00</td></tr>
      <tr><td>05/11</td><td>Electricity</td><td class="n">-88.10</td></tr>
      <tr><td>08/11</td><td>Coffee shop</td><td class="n">-4.75</td></tr>
      <tr><td>09/11</td><td>Online order</td><td class="n">-31.99</td></tr></table></div></div>
    <div><span class="kicker" style="color:var(--teal);font-weight:800">CONVERT</span>
      <h3>From PDF to Word, Excel, JPG or PowerPoint</h3>
      <p>Turn a bank statement into a spreadsheet with real numbers and dates, or a scanned letter into an editable Word file. Text recognition runs on your phone.</p>
      <ul>{lis(['Tables from PDFs to Excel (.xlsx) and CSV','Editable Word documents','Searchable PDFs you can copy text from','JPG, PNG and PowerPoint export'])}</ul></div>
  </div>
  <div class="feature">
    <div class="f-art"><div class="paper"><div class="ln w60"></div><div class="ln"></div><div class="ln w80"></div><div class="ln hl"></div><div class="ln w60"></div><div class="sig">J. Carter</div></div>
      <div class="lock-badge">{ic('lock')}Password protected</div></div>
    <div><span class="kicker" style="color:var(--teal);font-weight:800">EDIT &amp; SECURE</span>
      <h3>Sign, merge, compress and lock your PDFs</h3>
      <p>Sign a document without printing it, combine files, make them small enough for email, and add a password before you send something private.</p>
      <ul>{lis(['Draw and place your signature','Merge, split and compress PDFs','AES-128 password protection','Watermarks and page numbers'])}</ul></div>
  </div>
</div></section>

<section id="pricing" class="soft"><div class="wrap">
  <div class="section-head"><span class="kicker">Pricing</span><h2>Pay once. No watermark. Unlimited scans.</h2>
  <p>Other scanner apps charge you every month or every year. LifetimeScan is a single purchase, and it is yours to keep.</p></div>
  <div class="pricing">
    <div class="plan"><h3>Free</h3><div class="price">$0</div><p style="color:var(--muted);margin:0">Try the basics, no time limit.</p>
      <ul>
        <li>{ic('check')}3 scans per week, 1 page each</li>
        <li>{ic('check')}PDF (small watermark), JPG and PNG</li>
        <li>{ic('check')}Print and share</li>
        <li>{ic('check')}No ads</li>
        <li class="no">{ic('x')}PDF tools and conversions</li>
        <li class="no">{ic('x')}Text recognition, signatures, folders</li>
      </ul></div>
    <div class="plan best"><span class="tag">Best value</span><h3>Lifetime Unlock</h3><div class="price">$14.99 <small>one time</small></div><p style="color:var(--muted);margin:0">Everything, forever. No renewals.</p>
      <ul>
        <li>{ic('check')}Unlimited scans, up to 100 pages each</li>
        <li>{ic('check')}No watermark</li>
        <li>{ic('check')}All PDF tools: merge, split, compress, protect, watermark</li>
        <li>{ic('check')}PDF to Word, Excel, CSV, JPG and PowerPoint</li>
        <li>{ic('check')}Text recognition, signatures, folders, app lock, backup</li>
        <li>{ic('check')}Works on all your devices with the same store account</li>
      </ul></div>
  </div>
  <p class="note">New users get a 2-day free trial of everything. No payment details needed, and nothing is charged when it ends. Prices may vary by country.</p>
</div></section>

<section><div class="wrap">
  <div class="section-head"><span class="kicker">Made for everyday life</span><h2>Whatever you need to scan</h2></div>
  <div class="uses">
    <div class="use"><div class="ui">🎓</div><h3>School</h3><p>Scan notes, worksheets and book pages. Turn them into searchable PDFs before the exam.</p></div>
    <div class="use"><div class="ui">💼</div><h3>Work</h3><p>Sign contracts, merge reports, and send password-protected files to clients.</p></div>
    <div class="use"><div class="ui">🏠</div><h3>Home paperwork</h3><p>Keep receipts, warranties, IDs and bills in folders you can search in seconds.</p></div>
    <div class="use"><div class="ui">🧾</div><h3>Small business</h3><p>Convert bank statements and invoices to Excel for your bookkeeping.</p></div>
  </div>
</div></section>

<section style="padding-top:0"><div class="wrap">
  <div class="privacy-band">
    <div><h2>Your documents stay on your phone</h2>
      <p>LifetimeScan has no account, no cloud upload and no ads. Scanning, text recognition and every PDF tool run on your device, so your contracts, IDs and bank statements are never sent to us.</p>
      <p style="margin-top:14px"><a href="/lifetimescan/privacy/" style="color:#fff;text-decoration:underline">Read the privacy policy</a></p></div>
    <ul>
      <li>{ic('cloudoff')}No upload: files never leave your device</li>
      <li>{ic('eye')}No account, no tracking, no ads</li>
      <li>{ic('shield')}App lock with passcode, Face ID or fingerprint</li>
    </ul>
  </div>
</div></section>

<section class="soft"><div class="wrap">
  <div class="section-head"><span class="kicker">FAQ</span><h2>Questions? Answers.</h2></div>
  <div class="faq">
    <details><summary>Is LifetimeScan really a one-time purchase?</summary><p>Yes. The app is free to download, and the Lifetime Unlock is a single payment of $14.99 (or local equivalent). It never renews and there is no subscription.</p></details>
    <details><summary>What happens after the 2-day free trial?</summary><p>Nothing is charged. The app switches to the free version: 3 scans per week (1 page each) and a small watermark on PDFs. Your documents stay safe.</p></details>
    <details><summary>Can it convert a PDF bank statement to Excel?</summary><p>Yes. Import the PDF from your bank and LifetimeScan finds the table and exports it to Excel (.xlsx) or CSV with real numbers and dates. For scanned paper statements it uses on-device text recognition, so check the numbers before using them.</p></details>
    <details><summary>Are my files uploaded anywhere?</summary><p>No. Everything happens on your phone. We do not have servers for your documents. On Android, Google's on-device scanner may send anonymous usage data to Google, as explained in our privacy policy.</p></details>
    <details><summary>Does it work on iPhone and Android?</summary><p>Yes, LifetimeScan is coming to both the App Store and Google Play. Your purchase is restored on your other devices that use the same store account.</p></details>
  </div>
</div></section>

<section id="download" class="cta"><div class="wrap">
  <h2>Stop paying for your scanner every month</h2>
  <p>LifetimeScan is launching soon on iPhone and Android.</p>
  {stores(note=False)}
  <p class="soon" style="margin-top:16px">Questions in the meantime? <a href="mailto:support@payonceapps.app">support@payonceapps.app</a></p>
</div></section>
'''
page('lifetimescan/index.html','LifetimeScan: Document scanner & PDF tools, pay once',
     'Scan, convert, sign and protect documents. PDF to Word, Excel, JPG and PowerPoint, merge, split, compress. One-time purchase, no subscription, no ads.', product)

# ------------------------------------------------------------ studio home
home = f'''
<section class="hero"><div class="wrap">
  <div>
    <span class="eyebrow"><span class="dot"></span>PayOnce Apps</span>
    <h1>Pay once. <span class="accent">Own it forever.</span></h1>
    <p class="lead">We make simple, private apps with no subscriptions and no ads. Buy it once, keep it for life.</p>
    <a class="btn btn-primary" href="/lifetimescan/">{ic('scan')}Meet LifetimeScan</a>
  </div>
  <div class="phone-stage" aria-hidden="true">
    <div class="blob"></div>
    <div class="phone"><div class="screen">
      <div class="bar">LifetimeScan</div><div class="search"></div>
      <div class="docgrid">
        <div class="doc"><div class="thumb t2"></div><div class="name"></div><div class="name s"></div></div>
        <div class="doc"><div class="thumb"></div><div class="name"></div><div class="name s"></div></div>
        <div class="doc"><div class="thumb"></div><div class="name"></div><div class="name s"></div></div>
        <div class="doc"><div class="thumb t2"></div><div class="name"></div><div class="name s"></div></div>
      </div>
      <div class="fab">{ic('scan')}Scan</div>
    </div></div>
  </div>
</div></section>
<section><div class="wrap">
  <div class="section-head"><span class="kicker">Our apps</span><h2>Built to be bought once</h2></div>
  <div class="app-card">
    <div class="app-icon">{ic('scan')}</div>
    <div><h3>LifetimeScan</h3><p>Document scanner and PDF tools: scan, convert to Word, Excel, JPG and PowerPoint, merge, split, compress, sign and protect. $14.99 once.</p></div>
    <a class="btn btn-primary" href="/lifetimescan/">Learn more</a>
  </div>
</div></section>
<section class="soft"><div class="wrap">
  <div class="values">
    <div class="value">{ic('infinity')}<h3>No subscriptions</h3><p>One fair price. No renewals, no surprise charges, no trial that turns into a yearly bill.</p></div>
    <div class="value">{ic('noads')}<h3>No ads</h3><p>Not in the free version, not ever. Your attention is not our product.</p></div>
    <div class="value">{ic('shield')}<h3>Private by design</h3><p>Your files stay on your device. No account needed, no upload, no tracking.</p></div>
  </div>
</div></section>
'''
page('index.html','PayOnce Apps: pay once, own it forever','Useful apps you pay for once and own forever. No subscriptions, no ads.', home)

# ------------------------------------------------------------ legal pages: restyle existing bodies
for sub in ['privacy','terms','support']:
    path=os.path.join(SITE,'lifetimescan',sub,'index.html')
    old=open(path,encoding='utf-8').read()
    title=re.search(r'<title>(.*?)</title>',old).group(1)
    desc=re.search(r'<meta name="description" content="(.*?)">',old).group(1)
    art=re.search(r'(<article class="legal">.*?</article>)',old,re.S).group(1)
    page(f'lifetimescan/{sub}/index.html', title, desc, f'<main class="page">{art}</main>')

open(os.path.join(SITE,'404.html'),'w').write(open(os.path.join(SITE,'index.html')).read().replace('<title>PayOnce Apps: pay once, own it forever</title>','<title>Page not found · PayOnce Apps</title>'))
print('built')
