# Baut die englischen Rechtstexte site/en/{terms,withdrawal,privacy,legal-notice}.html. Aufruf: python3 gen/english_legal.py $S
# Inhaltlich Gegenstück zu shop-agb.html, widerruf.html (Teil B und C), datenschutz.html und impressum.html, zugeschnitten auf englische E-Books.
# Ändert sich eine deutsche Seite, hier mitziehen; danach im Shop werkzeuge/rechtstexte_mail.py ausführen (Mailfassung).
# Widerruf: amtlicher Mustertext der Richtlinie 2011/83/EU (Anhang I, englische Fassung) samt Online-Funktion.
import sys
S=sys.argv[1]
STAND='12 December 2026'
CSSV='1797060000'
SHOP='https://shop.740publishing.de/widerrufen?lang=en'
WIDLINK=f'<a href="{SHOP}">shop.740publishing.de/widerrufen?lang=en</a>'
MAIL='<a href="mailto:info@740publishing.de">info@740publishing.de</a>'
LAENDER='all member states of the European Union, Iceland, Liechtenstein, Norway, Switzerland, the United States, Canada, Australia and New Zealand'

TERMS=f'''<h1>Terms and Conditions for English E-Books from 740 Publishing</h1>
<p class="stand">Last updated: {STAND}.</p>
<h2>1. Scope and seller</h2>
<p>(1) These terms and conditions apply to all orders of English-language e-books that you place through our shop at 740publishing.de/en and shop.740publishing.de.</p>
<p>(2) Your contracting party is:</p>
<p>740 Publishing<br>Owner: Alessandro Noto<br>Burgstraße 12, 49808 Lingen (Ems), Germany<br>Phone: +49 173 8072405<br>Email: {MAIL}</p>
<p>(3) We sell English e-books to customers living in {LAENDER}. You select your country on the checkout page. In other countries you can get most of our titles from Google Play Books.</p>
<p>(4) A consumer is any natural person who enters into a transaction for purposes that are predominantly outside their trade, business or profession. If you order as a business, these terms apply as well; rules that the law grants only to consumers, in particular the right of withdrawal, do not apply in that case.</p>
<p>(5) Terms and conditions of customers that differ from these do not apply.</p>
<h2>2. Ordering and conclusion of the contract</h2>
<p>(1) The presentation of books on our website is not a binding offer but an invitation to place an order.</p>
<p>(2) An order works like this:</p>
<ol><li>You choose a book on our website and click the buy button.</li><li>You are taken to our checkout page. Before you order, it shows you the title, format, price and how the e-book is delivered (download).</li><li>You select your country, enter your email address and choose a payment method in the embedded payment field of our payment provider Stripe.</li><li>With a separate box you agree that we begin providing the download immediately, and you acknowledge that you thereby lose your right of withdrawal (see section 7 (2)). The box is not ticked in advance. Because we provide e-books immediately, this consent is required to buy one.</li><li>Above the order button you will find links to these terms and to the withdrawal information. You can open and save both.</li><li>By clicking “Order with obligation to pay” you place a binding order. With some payment methods you are then briefly forwarded to the payment provider to approve the payment.</li><li>After successful payment you will see a confirmation page and receive an order confirmation by email.</li></ol>
<p>(3) The contract is concluded when we accept your order. We do so with the confirmation page after successful payment or with the order confirmation by email, whichever comes first. If the payment fails, no contract is concluded.</p>
<p>(4) Correcting input errors: the checkout page shows all your details before you order, and you can correct them in the input fields. If you want a different book, go back to the book and start again. Until you click “Order with obligation to pay” you can cancel at any time by closing the page.</p>
<p>(5) The contract language is English.</p>
<p>(6) Storage of the contract: we store your order details. There is no customer account. The order confirmation email contains your order details, these terms and the withdrawal information including the model withdrawal form in full. You can also open and save these terms at any time at <a href="https://740publishing.de/en/terms.html">740publishing.de/en/terms.html</a>.</p>
<p>(7) We have not signed up to any special code of conduct.</p>
<h2>3. Prices</h2>
<p>(1) All prices are final prices in euros. We are a small business under section 19 of the German VAT Act (UStG). Our sales are exempt from VAT, so we do not charge or show any VAT.</p>
<p>(2) There are no delivery costs for e-books.</p>
<p>(3) If your account or card is held in another currency, your bank or payment provider converts the amount and may charge a fee for this. We have no influence on that fee.</p>
<h2>4. Payment</h2>
<p>(1) Payments are handled by our payment provider Stripe (Stripe Payments Europe, Limited, Dublin, Ireland). Stripe’s payment field is embedded in our checkout page. We accept credit cards, PayPal, Apple Pay, Google Pay, Amazon Pay, Link and Klarna. The checkout page shows which of these are available to you; this can vary by device, country and amount.</p>
<p>(2) The purchase price is due immediately when you order. We deliver as soon as the payment is confirmed.</p>
<p>(3) For payment methods of other providers, their terms apply in addition. You will be informed of them when you select the payment method.</p>
<h2>5. Delivery of e-books</h2>
<p>(1) We deliver e-books in EPUB format without technical copy protection (no DRM). You can open them with all common reading apps and e-readers that support EPUB. On Kindle devices and in Kindle apps you can read EPUB files via Amazon’s “Send to Kindle” service. Each file contains a note with your order number on its copyright page (watermark). It contains no other information about you.</p>
<p>(2) You receive the download link with the order confirmation by email; at the same time it is unlocked on the confirmation page. The link is valid for 14 days and allows up to 3 downloads. Please save the file permanently on your device after downloading it.</p>
<p>(3) If the link has expired or the downloads have been used up, we will send you a new link free of charge on request to {MAIL}.</p>
<p>(4) The e-book has been provided as soon as the download link has been made accessible to you.</p>
<h2>6. Rights of use</h2>
<p>(1) With your purchase you receive a non-exclusive, non-transferable, perpetual right to use the e-book for personal purposes. You may store and read it on your own devices and make backup copies.</p>
<p>(2) You may not pass the e-book on to others, sell it, lend it or make it publicly available (for example on file-sharing networks or through public cloud links). Uses permitted by law, such as quotations, remain unaffected.</p>
<p>(3) The copyright in the texts belongs to the authors or to 740 Publishing.</p>
<h2>7. Right of withdrawal</h2>
<p>(1) As a consumer you have a right of withdrawal. We grant it to consumers in all countries we deliver to. Details are set out in our <a href="https://740publishing.de/en/withdrawal.html">withdrawal information</a>.</p>
<p>(2) For e-books, the right of withdrawal expires early once we have begun performing the contract (by providing the download link), after you have expressly agreed that we begin before the withdrawal period has expired, you have acknowledged that you thereby lose your right of withdrawal, and we have provided you with a confirmation of the contract (section 356 (6) no. 2 of the German Civil Code, BGB). You give your consent and acknowledgement using the separate box on the checkout page. You receive the confirmation of the contract by email before the download is unlocked.</p>
<p>(3) You can also declare your withdrawal online using the “Withdraw from contract here” button: {WIDLINK}</p>
<h2>8. If something is wrong with your e-book</h2>
<p>(1) Statutory warranty rights for digital content apply (sections 327 et seq. BGB). If an e-book is defective (for example a damaged file, missing chapters, or a file that cannot be opened with common EPUB software), you can in particular request a file without defects and, under the conditions set by law, also terminate the contract, reduce the price or claim damages (section 327i BGB). These claims expire two years after the e-book was provided.</p>
<p>(2) Please report defects to {MAIL}, ideally with your order number and a short description. Your statutory rights do not depend on this.</p>
<p>(3) We do not give any additional commercial guarantee.</p>
<h2>9. Liability</h2>
<p>(1) We are liable without limitation for intent and gross negligence, for injury to life, body or health, and under the German Product Liability Act.</p>
<p>(2) If we breach an essential contractual obligation through slight negligence (an obligation that makes proper performance of the contract possible in the first place and on which you may regularly rely), our liability is limited to the foreseeable damage that is typical for this type of contract.</p>
<p>(3) Any further liability for slight negligence is excluded.</p>
<p>(4) Your statutory rights under section 8 remain unaffected.</p>
<h2>10. Dispute resolution</h2>
<p>We are neither willing nor obliged to take part in dispute resolution proceedings before a consumer arbitration board.</p>
<h2>11. Final provisions</h2>
<p>(1) German law applies; the UN Convention on Contracts for the International Sale of Goods does not. If you are a consumer living in another country, you keep the protection of the mandatory consumer protection rules of that country.</p>
<p>(2) If any provision of these terms is invalid, the remaining provisions stay valid. The invalid provision is replaced by the applicable law.</p>
'''
ADR=f'740 Publishing, Alessandro Noto, Burgstraße 12, 49808 Lingen (Ems), Germany'
WITHDRAWAL=f'''<h1>Withdrawal Information for E-Books</h1>
<p class="stand">Last updated: {STAND}.</p>
<h2>Right of withdrawal</h2>
<p>You have the right to withdraw from this contract within 14 days without giving any reason.</p>
<p>The withdrawal period will expire after 14 days from the day of the conclusion of the contract.</p>
<p>To exercise the right of withdrawal, you must inform us ({ADR}, phone: +49 173 8072405, email: {MAIL}) of your decision to withdraw from this contract by an unequivocal statement (e.g. a letter sent by post or email). You may use the attached model withdrawal form, but it is not obligatory. You can also exercise your right of withdrawal online at {WIDLINK}. If you use this online function, we will send you an acknowledgement of receipt on a durable medium (e.g. by email) without undue delay, including the content of the withdrawal statement and the date and time of its submission.</p>
<p>To meet the withdrawal deadline, it is sufficient for you to send your communication concerning your exercise of the right of withdrawal before the withdrawal period has expired.</p>
<h2>Effects of withdrawal</h2>
<p>If you withdraw from this contract, we shall reimburse to you all payments received from you, including the costs of delivery (with the exception of the supplementary costs resulting from your choice of a type of delivery other than the least expensive type of standard delivery offered by us), without undue delay and in any event not later than 14 days from the day on which we are informed about your decision to withdraw from this contract. We will carry out such reimbursement using the same means of payment as you used for the initial transaction, unless you have expressly agreed otherwise; in any event, you will not incur any fees as a result of such reimbursement.</p>
<h2>Early expiry of the right of withdrawal for e-books</h2>
<p>Your right of withdrawal expires early if</p>
<ol><li>we have begun performing the contract, that is, we have provided you with the download link,</li><li>you expressly agreed beforehand that we begin performing the contract before the withdrawal period has expired,</li><li>you acknowledged that by giving this consent you lose your right of withdrawal once performance of the contract has begun, and</li><li>we have provided you with a confirmation of the contract that records your consent and your acknowledgement.</li></ol>
<p>You give your consent and acknowledgement when ordering, using a separate box on the checkout page that is not ticked in advance. Because we provide e-books immediately after the order, this consent is required to buy one. You receive the confirmation of the contract by email; only then do we unlock the download.</p>
<hr>
<h2>Model withdrawal form</h2>
<p>(Complete and return this form only if you wish to withdraw from the contract.)</p>
<p>– To {ADR}, email: {MAIL}:</p>
<p>– I/We (*) hereby give notice that I/We (*) withdraw from my/our (*) contract of sale of the following goods (*)/for the provision of the following service (*)</p>
<p>– Ordered on (*)/received on (*)</p>
<p>– Name of consumer(s)</p>
<p>– Address of consumer(s)</p>
<p>– Signature of consumer(s) (only if this form is notified on paper)</p>
<p>– Date</p>
<p>(*) Delete as appropriate.</p>
'''
PRIVACY=f'''<h1>Privacy Policy</h1>
<p class="stand">Last updated: 28 December 2026. This page covers the English Editions pages and orders of English e-books. The <a href="../datenschutz.html" hreflang="de">full German version</a> also covers our other services, such as the newsletter and printed books.</p>
<h2>Controller</h2>
<p>{ADR}, email: {MAIL}.</p>
<h2>Website hosting</h2>
<p>This website is hosted on GitHub Pages (GitHub Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, USA). When you open a page, GitHub processes technically necessary data such as your IP address, the date and time, and the page requested, in order to deliver and secure the website. The legal basis is Art. 6(1)(f) GDPR (our legitimate interest in a secure, working website). GitHub may also process data in the USA and relies on the EU-U.S. Data Privacy Framework and EU standard contractual clauses for such transfers.</p>
<h2>No cookies, no tracking</h2>
<p>This website does not set cookies, does not use analytics or tracking tools and does not load external fonts or scripts. For the checkout page, see “Payment through Stripe”.</p>
<h2>Website assistant (“Questions?”)</h2>
<p>You can ask an automated assistant about our books, orders and the publisher. It runs entirely in your browser and picks from prepared answers. No artificial intelligence and no external services are involved. What you type is not sent to us or anyone else and is not stored; the conversation is gone when you reload or leave the page. When you open the assistant, your browser loads its answers from this website (see “Website hosting”).</p>
<h2>Contact by email or WhatsApp</h2>
<p>If you write to us, we use your details to answer your message (Art. 6(1)(b) GDPR). Emails to info@740publishing.de are received by united-domains GmbH (Starnberg, Germany) and forwarded to our mailbox at Google (Google Ireland Limited, Dublin, Ireland). The WhatsApp link opens WhatsApp only when you click it; WhatsApp Ireland Limited (Dublin, Ireland) then processes your phone number, profile name and messages. Google and WhatsApp may also process data in the USA and rely on the EU-U.S. Data Privacy Framework. We delete inquiries that do not lead to an order no later than 12 months after the correspondence has ended.</p>
<h2>Orders in our shop</h2>
<p>When you order at shop.740publishing.de, we process your email address, your name if you give it when paying, the country you select and, if it differs, the billing country reported by Stripe, the book ordered, the price, the order number, the time of the order and the payment status. We also store the time at which you agreed to the immediate provision of the download, as well as the validity and number of uses of your download link. We do not receive your full payment details, such as your card number.</p>
<p>We use this data to conclude and perform the contract (Art. 6(1)(b) GDPR). We need your country to find out whether we can deliver to you and to meet our tax obligations (Art. 6(1)(b) and (c) GDPR). We store the time of your consent because the law requires us to confirm it to you (Art. 6(1)(c) GDPR) and because we must be able to prove it in a dispute (Art. 6(1)(f) GDPR).</p>
<p>The required fields on the checkout page are necessary for the contract; without them we cannot accept your order. We do not send advertising to the email address you use to order. There is no customer account.</p>
<h2>Watermark in the e-book</h2>
<p>Our e-books have no technical copy protection. When you download a file, we write your order number on its copyright page and into its metadata so that an unlawfully distributed copy can be traced to the order. Your name and email address are not included. The legal basis is Art. 6(1)(f) GDPR; our legitimate interest is protecting the rights in our books.</p>
<h2>Shop server</h2>
<p>The shop runs on our own server at Hetzner Online GmbH, Industriestr. 25, 91710 Gunzenhausen, Germany, in a data center in Nuremberg. Hetzner processes the data on our behalf. Order data is backed up every night; we keep the backups for 30 days. The server processes your IP address to deliver the pages but does not store access logs. If you use the online withdrawal function, we keep your IP address in memory for at most one hour to prevent abuse. Technical error logs may contain an order number or email address and are overwritten automatically. The legal basis is Art. 6(1)(f) GDPR.</p>
<h2>Payment through Stripe</h2>
<p>We use Stripe for payments (Stripe Payments Europe, Limited, 1 Grand Canal Street Lower, Grand Canal Dock, Dublin, D02 H210, Ireland). Stripe’s payment field is embedded in our checkout page, and you enter your payment details directly into it. For this, your browser loads code from Stripe’s servers, and Stripe receives your IP address and technical information about your device and browser. Stripe tells us your email address, your name and billing country where available, and the result of the payment.</p>
<p>Stripe processes the data partly on our behalf to handle the payment (Art. 6(1)(b) GDPR) and partly as its own controller, for example to prevent fraud and meet legal obligations. Stripe may process data in the USA and relies on the EU-U.S. Data Privacy Framework and EU standard contractual clauses. The payment field stores information in your browser (such as cookies) to detect fraudulent payments; this is strictly necessary for the payment you request (section 25 (2) no. 2 TDDDG). It is only loaded on the checkout page. More information: <a href="https://stripe.com/privacy" rel="noopener">Stripe’s privacy policy</a>.</p>
<p>If you choose a payment method of another provider, such as PayPal, Apple Pay, Google Pay, Amazon Pay or Klarna, Stripe passes the necessary data on to that provider, which processes it under its own responsibility and privacy policy.</p>
<p>We do not make automated decisions within the meaning of Art. 22 GDPR. Stripe may automatically decline a payment to prevent fraud; you can then choose another payment method or contact us.</p>
<h2>Order emails</h2>
<p>We send order confirmations, download links and confirmations of receipt for withdrawals from shop@740publishing.de. The mailbox is provided on our behalf by united-domains GmbH, Gautinger Straße 10, 82319 Starnberg, Germany. We also receive an internal notification of each order with your email address, which reaches our mailbox at Google as described above.</p>
<h2>Online withdrawal function</h2>
<p>If you withdraw from a contract online, we process your name, order number, email address, your statement and the time of receipt in order to handle the withdrawal, refund the price and send you the confirmation required by law (Art. 6(1)(b) and (c) GDPR).</p>
<h2>How long we keep data</h2>
<ul>
<li>Download links expire after 14 days or 3 downloads.</li>
<li>We keep order data and the record of your consent for as long as we need them to perform the contract and for warranty claims, usually two years.</li>
<li>We keep withdrawals for as long as the related order. We delete withdrawals that cannot be matched to an order after three years.</li>
<li>Under German tax law we must keep invoices and accounting records for eight years and other business letters for six years (Art. 6(1)(c) GDPR).</li>
</ul>
<h2>Links to other shops</h2>
<p>If you click a link to Google Play Books or another store, you leave this website. The privacy policy of that store then applies.</p>
<h2>Your rights</h2>
<p>You have the right to access, correct, delete and restrict the processing of your data, and the right to data portability (Arts. 15 to 20 GDPR). You can object at any time, on grounds relating to your particular situation, to processing based on Art. 6(1)(f) GDPR (Art. 21 GDPR). Please write to {MAIL}.</p>
<p>You also have the right to complain to a data protection authority. The authority responsible for us is the State Commissioner for Data Protection of Lower Saxony, Prinzenstraße 5, 30159 Hanover, Germany, www.lfd.niedersachsen.de.</p>
'''
LEGAL=f'''<h1>Legal Notice</h1>
<h2>Information according to section 5 DDG</h2>
<p>740 Publishing<br>Owner: Alessandro Noto<br>Burgstraße 12<br>49808 Lingen (Ems)<br>Germany</p>
<h2>Contact</h2>
<p>Email: {MAIL}<br>Phone: +49 173 8072405</p>
<h2>Responsible for content according to section 18 (2) MStV</h2>
<p>Alessandro Noto, address as above</p>
<h2>Author names</h2>
<p>Some of the books presented on this website are published by 740 Publishing under pen names.</p>
<h2>Liability for links</h2>
<p>This website contains links to external stores. Their operators alone are responsible for their content. We were not aware of any legal violations when we added the links.</p>
'''
FOOT='''<footer class="foot"><div class="wrap"><img src="../logo-small.png" alt="740 Publishing" width="70" height="54"><address>740 Publishing · Burgstraße 12 · 49808 Lingen (Ems) · Germany<br>info@740publishing.de · <a href="https://wa.me/491738072405" target="_blank" rel="noopener">WhatsApp</a></address><nav><a href="legal-notice.html">Legal notice</a><a href="privacy.html">Privacy</a><a href="terms.html">Terms</a><a href="withdrawal.html">Withdrawal information</a><a href="'''+SHOP+'''" rel="nofollow">Withdraw from contract here</a></nav></div></footer>'''
def seite(name,titel,body):
    open(f'{S}/site/en/{name}.html','w').write(f'''<!doctype html>
<html lang="en">
<head>
<link rel="icon" href="../logo-small.png">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{titel} – 740 Publishing</title>
<meta name="robots" content="noindex">
<link rel="stylesheet" href="../style.css?v={CSSV}">
<style>.legal ol,.legal ul{{padding-left:22px;color:#d9d2c3}}.legal li{{margin:6px 0;line-height:1.6}}.legal .stand{{opacity:.7;margin-bottom:24px}}</style>
</head>
<body>
<header class="top"><div class="wrap"><a class="brand" href="./"><img src="../logo-small.png" alt="740 Publishing" width="52" height="40"><span>740 Publishing</span></a><nav><a href="./#katalog">Books</a><a href="../" hreflang="de" lang="de" title="Deutsche Startseite">DE</a></nav></div></header>
<main class="wrap legal">
{body.strip()}
</main>
{FOOT}
</body>
</html>
''')
if __name__=='__main__':
    import os
    os.makedirs(f'{S}/site/en',exist_ok=True)
    for n,t,b in (('terms','Terms and Conditions',TERMS),('withdrawal','Withdrawal Information',WITHDRAWAL),('privacy','Privacy Policy',PRIVACY),('legal-notice','Legal Notice',LEGAL)): seite(n,t,b)
    print('english_legal 4 Seiten')
