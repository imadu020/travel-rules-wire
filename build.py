#!/usr/bin/env python3
"""Travel Rules Wire — static blog generator. Run: python3 build.py
Colour: hard deep teal-green #00695C on pure white.
The dated change-log for travel authorisations and digital arrival forms.
Every post ends with the OFFICIAL government link only. Information only."""
import json, os, html as H

BASE = "https://travel-rules-wire.pages.dev"
ROOT = os.path.dirname(os.path.abspath(__file__))
CHECKED = "5 December 2026"
CHECKED_LINE = "Checked on 5 Dec 2026"
# 20 Dec 2026: only these systems were re-verified against official sources
# (ETIAS, UK ETA, ESTA, Canada eTA, TDAC). All other posts/rows keep 4-5 Dec.
RECHECKED_20DEC = {"etias-no-start-date-december-2026","etias-fee-20-euros-not-7",
 "uk-eta-20-pounds-enforcement-february-2026","esta-fee-40-62-september-2025",
 "canada-eta-ca7-only-official-price","tdac-scam-warning-the-official-card-is-free"}
APPLIES = {
 "etias-no-start-date-december-2026": "Applies to visa-exempt travelers to Europe, including US citizens — once ETIAS launches; nothing to apply for yet.",
 "etias-fee-20-euros-not-7": "Applies to visa-exempt travelers to Europe, including US citizens — once ETIAS launches; nothing is payable yet.",
 "uk-eta-20-pounds-enforcement-february-2026": "Applies to visa-exempt visitors to the UK, including US citizens.",
 "esta-fee-40-62-september-2025": "Applies to Visa Waiver Program visitors traveling to the US — US citizens do not need ESTA.",
 "canada-eta-ca7-only-official-price": "Applies to visa-exempt travelers flying to or transiting Canada; check your passport on the official site.",
 "tdac-scam-warning-the-official-card-is-free": "Applies to travelers arriving in Thailand; the official card is free.",
}
def checked_line(p):
    return "Checked on 20 Dec 2026" if p["slug"] in RECHECKED_20DEC else CHECKED_LINE
INDEXNOW_KEY = "b6ef091f4edcc6deeea36c14e9e69e4a"
ACCENT = "#00695C"

NAV = [("/", "Home"), ("/status-board/", "Status Board"), ("/category/authorisations/", "Authorisations"),
       ("/category/arrival-forms/", "Arrival Forms"), ("/category/scam-alerts/", "Scam Alerts"),
       ("/saved/", "Saved"), ("/about/", "About")]

CATEGORIES = {
    "authorisations": "Authorisations",
    "arrival-forms": "Arrival Forms",
    "scam-alerts": "Scam Alerts",
}

def P(*paras): return list(paras)

POSTS = [

 dict(slug="ees-entry-exit-system-traveller-checklist",
      title="EES traveller checklist: what actually changes at the European border",
      date="2026-12-05", date_label="5 December 2026", cats=["authorisations"],
      desc="The EU Entry/Exit System has been fully operational since 10 April 2026: fingerprints and a photo at your first entry, no stamps, no form, no fee. Who is exempt, what happens with children, and what to expect.",
      official="https://travel-europe.europa.eu/ees_en", official_label="travel-europe.europa.eu — Official EES pages (European Union)",
      source="European Union — official EES pages at travel-europe.europa.eu, including 'To whom does the EES not apply?' and the EES data pages, read 5 December 2026",
      body=[
       ("h2","The short version"),
       ("p","The Entry/Exit System — EES — is the European Union's digital record of who crosses its external borders. It started in phases on 12 October 2025 and has been fully operational since 10 April 2026 at the borders of the 29 European countries that use it. If you are a non-EU visitor on a short stay, your passport is no longer stamped. Instead, the system records your document details, your facial image, your fingerprints and the date and place of each entry and exit. There is nothing to apply for, nothing to fill in online and nothing to pay — EES happens to you at the border, not before it."),
       ("h2","What happens at your first entry"),
       ("p","Your first crossing under EES is the slow one, because it is an enrolment as well as a check. A border officer or a self-service kiosk scans your passport, takes a live facial photograph and — if you are travelling visa-free — records four fingerprints. Those biometrics are stored against your file, so the system needs them once, not on every trip. The EU's own guidance is honest that first registration takes longer than a stamp did; allow extra time at busy airports and land borders, particularly in your first EES journey, and expect queues to vary by crossing point while staff and travellers alike settle into the routine."),
       ("h2","What happens on later entries"),
       ("p","Once your file exists, subsequent crossings are a verification, not a re-enrolment. The border check compares your live photo — and, where required, a fingerprint — against the stored record, and logs the entry or exit. Travellers with biometric passports can use automated border control gates where airports offer them. Each crossing adds a dated record, which is the system's second job: it counts your short-stay allowance for you. The 90-days-in-any-180 rule has not changed, but it is now counted by a database instead of by a border officer flipping through stamps — and the EU provides an official online tool, linked from the EES pages, where you can check how many days you have left."),
       ("h2","If you hold a Schengen visa"),
       ("p","Visa holders are registered in EES too, but the enrolment is lighter. Your fingerprints were already taken when you applied for the visa and are held in the Visa Information System, so at the border only your facial image is added to your EES file. The entry and exit logging, and the automatic day-counting, work exactly the same. What EES does not do — for visa holders or anyone else — is change the underlying permission: it records stays, it does not grant them."),
       ("h2","Children: registered, but not fingerprinted"),
       ("p","Children are inside the system, not outside it. A child travelling on a non-EU passport is registered with their document data and a facial image like any other traveller. The one concession is fingerprints: children under 12 do not give them. The official EES rules exempt the under-12s from fingerprinting while keeping the photograph and the entry/exit record. Families should still budget the extra minutes a first registration takes per person — the exemption shortens a child's enrolment, it does not skip it."),
       ("h2","Who is exempt — the official list"),
       ("p","The EU publishes the exemption list itself, and it is narrower than many travellers assume. EES does not apply to nationals of the European countries using the system, nor to nationals of Cyprus and Ireland. It does not apply to holders of residence permits or long-stay visas, nor to non-EU family members holding a residence card as the immediate family of an EU citizen. Nationals of Andorra, Monaco and San Marino, and Vatican City and Holy See passport holders, are outside it. So are people travelling for intra-corporate transfers, research, studies, training, voluntary service, pupil exchanges and au-pairing, people exempt from border checks or holding privileges such as accredited diplomats, holders of local border traffic permits, and crew of international passenger and goods trains. If none of those describes you and you are visiting for a short stay, you are in EES — whichever passport you hold, and whether or not you needed a visa."),
       ("h2","What EES is not"),
       ("p","Three confusions follow this system around, and each one costs travellers money or worry. EES is not an application: there is no EES form, no EES account and no EES fee, so any website selling 'EES registration' is selling nothing. EES is not ETIAS: the authorisation system is a separate, later project that is still not in operation, as our ETIAS status post records. And EES is not a stamp replacement you can opt out of: registration is a condition of the border crossing itself. Ireland and Cyprus, which do not use EES, still stamp passports manually — the one place the old ritual survives."),
       ("h2","The checklist"),
       ("p","Travel with the passport you will keep using — your EES file is tied to the document, and a new passport means a fresh first-entry enrolment. Expect the first crossing to take longer and later ones to speed up. Keep your own count of your 90 days as a cross-check, using the EU's official stay calculator rather than a commercial app. And ignore anyone offering to register you in advance for a fee. For which pre-travel authorisations your passport does need, ETA Atlas keeps the comparison in one place."),
      ]),
 dict(slug="tdac-scam-warning-the-official-card-is-free",
      title="TDAC scam warning: Thailand's arrival card is free — paid sites are not Thailand",
      date="2026-12-05", date_label="5 December 2026", cats=["scam-alerts","arrival-forms"],
      desc="The Thailand Digital Arrival Card costs nothing on tdac.immigration.go.th — yet in March 2026 the Immigration Bureau reported at least 10% of arrivals had used fraudulent sites. How the fakes work and the 30-second test.",
      official="https://tdac.immigration.go.th", official_label="tdac.immigration.go.th — Official TDAC (Thai Immigration Bureau)",
      source="Thai Immigration Bureau — official TDAC portal (whose own title states 'No Fees Required'), re-checked 20 December 2026; the Bureau's March 2026 reporting on fraudulent registration sites, read 5 December 2026",
      body=[
       ("h2","The one fact that defeats the whole scam"),
       ("p","The Thailand Digital Arrival Card — the TDAC — is free. Not discounted, not free-with-conditions: free, on the only official site, tdac.immigration.go.th, run by the Thai Immigration Bureau. The official portal's own page title says it outright: no fees required. Every traveller who has paid a website to submit a TDAC has paid for something the Thai government gives away, and in many cases has handed their passport details to a private company in the bargain. Keep that single fact in hand and the rest of this post is detail — but the detail matters, because this scam is measured, not rumoured."),
       ("h2","The scale: one arrival in ten"),
       ("p","In March 2026, Thailand's Immigration Bureau reported that at least 10% of foreign arrivals had registered through fraudulent websites for the TDAC. Read that again: one in ten arrivals, in one country, for one free form. It is the hardest measurement anyone has published in the arrival-form field, and it explains the economics. The TDAC is mandatory for every non-Thai national entering Thailand, so the pool of potential victims is effectively every visitor the country receives. A fake site does not need to fool careful people in the abstract — it needs to catch ordinary travellers, searching under time pressure, on the first results page they open."),
       ("h2","How the fake sites work"),
       ("p","The pattern is consistent across the Bureau's warnings and the cases travellers report. A look-alike site copies the official form's look and language, often under a domain that pads the real name with words like 'official', 'apply' or 'online', on a commercial suffix instead of the Thai government domain. It buys search advertising so it sits above the genuine portal. The traveller fills in the same questions the real form asks, reaches a payment screen — a 'processing fee', a 'service charge', sometimes an 'express' tier — and pays. The better-run fakes then file a real submission with the traveller's data, so a confirmation arrives and nothing seems wrong. The worse ones simply keep the money and the passport data, and the traveller lands in Bangkok with no TDAC on file at all."),
       ("h2","What the real TDAC actually requires"),
       ("p","The genuine system is undemanding, which is why the markup is pure rent. Every non-Thai national must submit a TDAC for every entry to Thailand — by air, land or sea, children included — within the three days before arrival, counting the arrival day itself. It replaced the paper TM6 card on 1 May 2025. It is a declaration, not a visa: it records who is arriving, on which flight, staying where, and it neither grants nor extends permission to stay. The form takes minutes, the confirmation is a QR code you show at immigration, and the price, to say it once more, is zero."),
       ("h2","The 30-second test"),
       ("p","First, the address. The only official TDAC site is tdac.immigration.go.th — the ending is the Thai government domain, .go.th. If the address in your browser bar is anything else, you are not on the government's site, whatever the page looks like. Second, the payment test: the moment any arrival-card site asks for card details or a fee, close it. There is no paid tier, no express lane and no agent the Bureau requires you to use. Third, the route in: type the official address yourself, or arrive from a bookmark made when you were calm — never from a search advert clicked in a hurry at the airport. Those three checks take less than half a minute and they defeat every variant of this scam the Bureau has described."),
       ("h2","If you have already paid"),
       ("p","Assume the seller holds your passport data and your card details, because it does. Check whether a genuine TDAC exists for your trip by re-filing on the official site inside the three-day window — filing correctly is free, and it is the official record, not a middleman's email, that immigration will look for. Speak to your card issuer about the charge. And treat follow-up messages from the site — requests for 'additional documents' or a second fee to 'release' your card — as the second stage of the same fraud. Travellers Thailand counted in that 10% were not careless; they were hurried, and the sites are engineered for hurry."),
       ("h2","The Wire desk verdict"),
       ("p","Thailand is where the arrival-form scam stopped being anecdote and became a statistic. The defence is embarrassingly simple because the product is free: tdac.immigration.go.th, inside three days of arrival, and no payment to anyone, ever. For the filing windows and official addresses of the other arrival forms — Malaysia, Singapore, India, Indonesia and more — Arrival Atlas covers the other half of the paperwork."),
      ]),
 dict(slug="india-e-arrival-card-who-files-when-and-where",
      title="India e-Arrival Card: who files it, the 72-hour window, and the mistakes to avoid",
      date="2026-12-05", date_label="5 December 2026", cats=["arrival-forms"],
      desc="Since 1 April 2026 the paper disembarkation card is gone: every foreign national — and every OCI cardholder — files India's free e-Arrival Card online within 72 hours before arrival. The official portal, and the errors that catch travellers.",
      official="https://indianvisaonline.gov.in/earrival", official_label="indianvisaonline.gov.in/earrival — Official e-Arrival Card (Bureau of Immigration, India)",
      source="Bureau of Immigration / Indian Visa Online — official e-Arrival Card portal (form read directly), read 5 December 2026",
      body=[
       ("h2","The paper card is gone"),
       ("p","For decades, arriving in India began with a pen: the paper disembarkation card, handed out in the cabin and filled in against a fold-down tray. That ritual is over. The Bureau of Immigration introduced the digital e-Arrival Card on 1 October 2025, starting at Delhi, with paper cards accepted alongside during a six-month transition. On 1 April 2026 the transition ended and the paper card was withdrawn for good. The e-Arrival Card is now the only way to file your arrival declaration — and like the paper card before it, it is a declaration, not a permission. The portal says so at the top of the form itself: this is for arrival information, not a visa."),
       ("h2","Who must file"),
       ("p","The rule is drawn by passport, not by purpose. Every foreign national arriving in India files the e-Arrival Card — tourist, business traveller, student, medical visitor, on an e-Visa or a sticker visa alike. One group catches people out: Overseas Citizen of India cardholders must file it too, because they travel on a foreign passport; the clarification came from the Bureau of Immigration itself after the launch. Children are covered as well — a parent files for each child, because the card is per traveller, not per family. The mirror image also holds: Indian passport holders do not file it at all."),
       ("h2","The 72-hour window — and why you cannot file early"),
       ("p","The e-Arrival Card can be submitted within the 72 hours before your arrival in India, and not earlier. The window is deliberate: the form asks about this specific trip — your arrival date and the countries you have visited in the last six days — so the system will not accept a filing made weeks ahead when you book. Put it in the same mental slot as online check-in: a final-three-days task. Note also that the clock runs to your arrival in India, not the departure of your first flight, which matters on long multi-leg journeys. File too late, on the other hand, and you risk the check-in desk problem: airlines have built the card into their departure checks, and a missing filing is a delay you create for yourself."),
       ("h2","The official doors — all three of them, all free"),
       ("p","There are three official channels into the same form: the e-Arrival section of the Indian Visa Online portal at indianvisaonline.gov.in/earrival, the Bureau of Immigration's own site at boi.gov.in, and the government's Indian Visa Su-Swagatam mobile app. Filing is free on every one of them. The Indian government states that it does not authorise any intermediary to charge for the e-Arrival Card — which makes the scam test for this system absolute. A website offering a paid or 'express' e-Arrival Card is, by the government's own position, unauthorised, whatever it claims. As with every system on this site, the address is the check: the genuine doors sit on indianvisaonline.gov.in and boi.gov.in."),
       ("h2","What the form asks"),
       ("p","The Wire desk read the live form on the official portal. It asks for your full name as printed in your passport, nationality, passport number and the purpose of the visit; your date of arrival and the countries visited in the last six days; your address in India, with its state and district; and your email and phone numbers, with an optional emergency contact. That is the whole ask. There are no document uploads — no passport scan, no photograph, no ticket — and no payment step. A site that asks you to upload scans or pay a fee to 'file' this card is adding steps the Indian government does not have."),
       ("h2","The mistakes that catch travellers"),
       ("p","Four recur. The first is confusion with the e-Visa: the visa is permission to travel, applied for days or weeks ahead; the e-Arrival Card is a declaration filed in the last 72 hours, and holding one does nothing for the other. The second is trying to file too early and concluding the system is broken — the window simply has not opened. The third is the paid copycat: an 'express e-Arrival' site charging for a free form, the same pattern Thailand measured at scale. The fourth is carelessness with the two fields the system cross-checks — your name spelled exactly as in the passport, and the arrival date matching the flight you actually land on. A changed flight after filing means filing again with the new details."),
       ("h2","The Wire desk verdict"),
       ("p","India's card is the newest of the major arrival forms and, after the April deadline, the least forgiving: there is no paper fallback left to catch you at the desk. Foreign passport or OCI card, file free on the official portal inside 72 hours of arrival, one card per traveller, children included. For the same filing-window discipline across Asia's other arrival forms, Arrival Atlas covers the other half of the paperwork."),
      ]),
 dict(slug="mdac-and-sg-arrival-card-malaysia-singapore",
      title="MDAC + SG Arrival Card: Malaysia and Singapore's two forms, side by side",
      date="2026-12-05", date_label="5 December 2026", cats=["arrival-forms"],
      desc="A Kuala Lumpur–Singapore trip usually needs both: Malaysia's MDAC and Singapore's SG Arrival Card — two governments, two free forms, two three-day windows that count differently. Who files, who is exempt, and where people go wrong.",
      official="https://imigresen-online.imi.gov.my/mdac/main", official_label="Immigration Department of Malaysia — MDAC registration (imigresen-online.imi.gov.my)",
      source="Immigration Department of Malaysia — official MDAC portal and exemption list; Immigration & Checkpoints Authority (ICA), Singapore — official SG Arrival Card page at ica.gov.sg, read 5 December 2026",
      body=[
       ("h2","Two countries, two forms, no overlap"),
       ("p","The Kuala Lumpur to Singapore run is one of the world's busiest short trips, and it now carries a paperwork trap built into its convenience: most foreign visitors need two different digital arrival forms for it, one for each country, filed on two different government websites. Malaysia's form is the MDAC, run by the Immigration Department of Malaysia. Singapore's is the SG Arrival Card, run by the Immigration & Checkpoints Authority, the ICA. Neither form covers the other country, neither is a visa, and neither government accepts the other's confirmation. Travellers who assume one filing handles the whole trip are the ones explaining themselves at the second border."),
       ("h2","MDAC: Malaysia's card"),
       ("p","The Malaysia Digital Arrival Card has been compulsory for foreign visitors since 1 January 2024. You file it on the Immigration Department's portal — imigresen-online.imi.gov.my/mdac/main — within the three days before you arrive, counting the day you submit, and it covers a single trip: the form takes one arrival date and one departure date. It is free; the official form has no payment step at all. A submitted MDAC also feeds Malaysia's autogate system, so for eligible nationalities the same record that satisfies the requirement is the one that speeds the actual crossing. One registration per trip means frequent crossers file often — there is no season ticket."),
       ("h2","MDAC: the seven exempt groups"),
       ("p","Malaysia publishes its exemption list, and the first entry surprises the largest number of travellers: citizens of Singapore do not file the MDAC at all. Also exempt are diplomatic and official passport holders; Malaysian permanent residents and long-term pass holders; holders of a Brunei General Certificate of Identity; Brunei–Malaysia Frequent Traveller Facility holders; Thailand Border Pass holders; and holders of the Indonesian cross-border travel document, the PLB. The exemption follows the passport, not the address: a Singapore permanent resident travelling on an Indian or Philippine passport files the MDAC like any other visitor, because the pass they live on is Singaporean and the passport they travel on is not."),
       ("h2","SG Arrival Card: Singapore's card"),
       ("p","Singapore's SG Arrival Card reaches further: it is required of essentially every traveller entering Singapore, foreign visitors and returning Singapore citizens, permanent residents and long-term pass holders included, and it carries an electronic health declaration inside the same submission. File it through the ICA's e-Service from the official SG Arrival Card page at ica.gov.sg, or in the free MyICA mobile app, within the three days before arrival — with the arrival day itself counted inside the window. The exemptions are narrow and specific: travellers transiting Singapore without clearing immigration, and Singapore citizens, permanent residents and long-term pass holders entering through the Woodlands and Tuas land checkpoints. Everyone else, by air, sea or land, files. Like the MDAC, it is not a visa and grants no right of entry."),
       ("h2","The differences that actually matter"),
       ("p","Set side by side, four differences do the damage. First, reach: Singapore's card covers returning residents, Malaysia's is for foreign visitors only. Second, exemptions: Malaysia excuses Singapore citizens entirely, while Singapore excuses almost nobody — the same Singaporean files nothing northbound and, unless using the two land checkpoints as a resident, the SGAC covers a different mix of their travelling companions entirely. Third, content: Singapore folds a health declaration into its card; Malaysia's does not. Fourth, rhythm: both windows are three days, but Malaysia counts from the day of submission and Singapore counts the day of arrival in — file each one against its own arithmetic, inside its own three days, per trip."),
       ("h2","Both are free — and both have fakes"),
       ("p","Neither government charges for its card, and both have said so in the context of copycats. Singapore's ICA does not endorse any company that charges a fee to submit the SG Arrival Card, and fee-charging look-alikes for both forms circulate in search results and app stores. The test is the same one this site teaches for every system: the address. Malaysia's form lives only at imigresen-online.imi.gov.my; Singapore's only through ica.gov.sg or the official MyICA app. A payment screen on either journey means you have left the government's site."),
       ("h2","The order of work for a KL–Singapore trip"),
       ("p","Work backwards from each border, not forwards from your booking. In the three days before you enter Malaysia, file the MDAC — unless your passport is on the seven-group exemption list. In the three days before you enter Singapore, file the SG Arrival Card — unless you are transiting airside or a resident crossing at Woodlands or Tuas. Keep both confirmations reachable offline. And if your itinerary enters either country twice, each entry is its own filing: the cards are per trip, and yesterday's confirmation does not cover tomorrow's crossing."),
       ("h2","The Wire desk verdict"),
       ("p","Two free forms, two official addresses, two slightly different three-day windows — the whole job takes minutes once the pair is understood as a pair. The errors are never in the filling; they are in the assuming. File both, on the official sites, and let each government have its own card. For filing windows across the region's other arrival forms — Thailand, India, Indonesia and beyond — Arrival Atlas covers the other half of the paperwork."),
      ]),
 dict(slug="nzeta-ivl-total-cost-maths",
      title="NZeTA + IVL: why the real total is NZ$117 or NZ$123",
      date="2026-12-05", date_label="5 December 2026", cats=["authorisations"],
      desc="The NZeTA costs NZ$17 in the app or NZ$23 online — but most visitors also pay the NZ$100 IVL in the same transaction. The total cost maths, sourced to Immigration New Zealand.",
      official="https://nzeta.immigration.govt.nz/", official_label="Immigration New Zealand — official NZeTA request site (nzeta.immigration.govt.nz)",
      source="Immigration New Zealand — official NZeTA page, read 5 December 2026",
      body=[
       ("h2","The headline price is not the total"),
       ("p","Ask a search engine what an NZeTA costs and you will usually be told NZ$17. That figure is real, but it is only half the transaction. NZ$17 is the request fee for the New Zealand Electronic Travel Authority when you apply through the official app — NZ$23 if you apply on the Immigration New Zealand website instead. In the same payment, most visitors are also charged the International Visitor Conservation and Tourism Levy, the IVL, at NZ$100 per person. The total that actually leaves your card is therefore NZ$117 by app or NZ$123 online, per traveller."),
       ("p","Nothing about this is hidden. Immigration New Zealand's own NZeTA page lists the two charges side by side: NZD $23 for an NZeTA requested on the web, or NZD $17 through the mobile app, and NZD $100 for the IVL, paid at the same time as the NZeTA. The confusion is created downstream, by guides that quote the smaller number because it is the one attached to the authorisation's name."),
       ("h2","Two different charges doing two different jobs"),
       ("p","The NZeTA fee pays for the authorisation itself: the pre-travel check that lets Immigration New Zealand assess a visa-waiver visitor before boarding. The IVL is not an application fee at all. It is a levy, collected by Immigration New Zealand on behalf of the Crown, that helps pay for tourism infrastructure and conservation in the places visitors come to see. Because the two charges travel together in one payment, travellers routinely mistake the NZ$100 for an inflated application fee — or, worse, assume a site charging NZ$117 must be a scam when it is in fact the official total, while a site quoting NZ$17 is simply not telling them the whole story."),
       ("h2","Why the levy is NZ$100"),
       ("p","The IVL has not always been this size. It was introduced in 2019 at NZ$35, and on 1 October 2024 it rose to NZ$100 — close to a tripling, and the single biggest change in the cost of visiting New Zealand on a waiver passport in years. Guides written before October 2024 still quote the old levy, which is why the totals in older articles no longer add up. The Wire desk rule applies here as everywhere: a price without a checked-on date is a price nobody has stood behind recently. Ours were read on Immigration New Zealand's official page on 5 December 2026."),
       ("h2","Who pays — and who does not"),
       ("p","If you hold a passport from a visa-waiver country and request an NZeTA, expect to pay both charges. The main exemptions sit at the edges: New Zealand and Australian citizens do not need an NZeTA at all, and Immigration New Zealand publishes a list of travellers — including many Pacific Island passport holders — who are not charged the IVL. If your passport is not visa-waiver, your route is a visitor visa instead, and the IVL is charged alongside most visitor visas too, so the levy follows you down either path. The definitive test for your own passport is the eligibility check on the official site, not any guide — including this one."),
       ("h2","The expensive mistake: applying twice"),
       ("p","Here is the part of the maths that actually bites. The IVL is charged each time a traveller requests a new NZeTA, and it is not refunded — including when a request is declined. A careless first attempt, with a mistyped passport number or the wrong date of birth, does not just cost you time: fixing it with a fresh request costs another NZ$100 levy on top of another request fee. Before you press pay, read the passport number back digit by digit. It is the most expensive proofreading in travel paperwork."),
       ("h2","Validity softens the maths"),
       ("p","The fair counterweight is how long the purchase lasts. An NZeTA is valid for two years and covers multiple visits, with stays of up to three months at a time — six months for United Kingdom passport holders. The IVL is charged per request, not per trip, so a second holiday inside the same two-year window costs nothing more in authorisation fees. Spread over two or three trips, the NZ$117 or NZ$123 total looks very different from the same money spent on a single weekend."),
       ("h2","Timing: allow 72 hours"),
       ("p","Immigration New Zealand asks travellers to allow 72 hours for an NZeTA request to be processed. Many are decided much faster, but the official advice exists because some are not. Request it when you book, not at the airport: an unapproved NZeTA is a boarding problem, and no airline check-in desk can override it."),
       ("h2","The separate, free declaration"),
       ("p","One more form shares this journey and is often confused with the NZeTA: the New Zealand Traveller Declaration. It is a customs and biosecurity declaration, it is free, and it can be submitted from 24 hours before you start your trip, through travellerdeclaration.govt.nz or its app. It is not an authorisation and it does not replace the NZeTA. Any website charging you to file the declaration is not the government — the declaration costs nothing, ever."),
       ("h2","Applying at the official price"),
       ("p","There are exactly two official channels: the NZeTA app and the request form on Immigration New Zealand's site. Immigration New Zealand warns that third-party websites charge more and are not all legitimate. The arithmetic gives you the test: NZ$117 in the app or NZ$123 online is the complete official total for a standard visa-waiver visitor. Anything above that is somebody else's margin; anything quoting NZ$17 as the total is leaving the levy out."),
       ("h2","The Wire desk verdict"),
       ("p","Budget NZ$117 or NZ$123 per person, apply once and carefully, and let the two-year validity do the rest. New Zealand is the clearest example in this field of a system whose true cost is the sum of two official numbers, not the one in the headline — and for the full picture across systems, ETA Atlas keeps the comparison in one place."),
      ]),
 dict(slug="canada-eta-ca7-only-official-price",
      title="Canada eTA: CA$7 is the only official price",
      date="2026-12-05", date_label="5 December 2026", cats=["authorisations"],
      desc="Canada's eTA costs CAN$7 on the official Government of Canada site — and only there. Who needs one, the five-year validity, and the copycat sites charging many times more.",
      official="https://www.canada.ca/en/immigration-refugees-citizenship/services/visit-canada/eta.html", official_label="Canada.ca — Electronic travel authorization (eTA), Government of Canada",
      source="Government of Canada — official eTA page (canada.ca), re-checked 20 December 2026",
      body=[
       ("h2","One price, stated in the government's own words"),
       ("p","Some official pages bury their fee three clicks deep. Canada's does the opposite. The first lines of the Government of Canada's eTA page — the page the Wire desk re-read on 20 December 2026 — say this: this is the Government of Canada's official web page to apply for an electronic travel authorization to travel to, or transit through, Canada, and it only costs CAN$7. The emphasis is the government's own, and it is aimed squarely at the copycat industry this post is about. CA$7 is the whole official price. There is no processing fee, no service charge and no faster lane."),
       ("h2","What the eTA is"),
       ("p","The electronic travel authorization is an entry requirement for visa-exempt foreign nationals flying to, or transiting through, a Canadian airport. It is linked electronically to the passport you apply with — there is no sticker, no stamp and no document to print — and it is checked by your airline before boarding. It is not a visa, and it does not guarantee entry: a border services officer still makes the admission decision on arrival, as with every system the Wire desk covers."),
       ("h2","Who needs one — and who does not"),
       ("p","If your nationality is visa-exempt for Canada and you are arriving by air, you need an eTA before you fly. The exceptions matter as much as the rule. Citizens of the United States are exempt. Lawful permanent residents of the United States have also been exempt since 26 April 2022. Travellers who already hold a valid Canadian visa do not need an eTA on top of it. And the sharpest edge case mirrors the British one: Canadian citizens, including dual citizens, cannot use an eTA at all — they must travel on a valid Canadian passport. The eTA is an air-travel requirement; it is the flight, not the land border, that triggers it."),
       ("h2","Validity: five years for seven dollars"),
       ("p","Measured against its peers, the Canadian eTA is the best value in this field by a wide margin. An approved eTA is valid for up to five years, or until the passport it is linked to expires, whichever comes first, and it covers as many trips as you make in that window. The UK charges £20 for two years; the United States charges $40.62 for two years. Canada charges CA$7 for five. The catch is the same one found everywhere in this field: the authorisation dies with the passport. Renew your passport and the eTA linked to the old one is gone — a new application, and another CA$7, is required."),
       ("h2","How applying works"),
       ("p","The official application asks for a valid passport, an email address and a credit or debit card to pay the CA$7 fee, which is non-refundable. One person is covered per form — a parent travelling with two children files three applications and pays three fees, a detail families routinely miss. Most applicants receive their approval by email within minutes. Some do not: Immigration, Refugees and Citizenship Canada warns that some requests take several days, particularly when supporting documents are requested. The official advice follows from that — apply before you book your flight, not after, so a slow decision cannot strand a paid-for ticket."),
       ("h2","The copycat problem"),
       ("p","A CA$7 government fee is an irresistible base for a markup. Commercial sites imitate the look of a government service, run the traveller through the same questions, and charge many times the official price for forwarding an application the traveller could have filed directly in minutes. Canada's response is the bluntest of any government the Wire desk tracks: only apply for an eTA on the official Government of Canada website, and check that the address is canada.ca. If the total on the payment screen is more than CA$7, you are not paying the Canadian government, whatever the page design suggests."),
       ("h2","What has not changed"),
       ("p","In a field where fees keep moving — ESTA has risen twice in just over a year, the UK ETA has doubled since launch, ETIAS rewrote its price in law before it even opened — the Canadian eTA is the still point. The fee the official page stated when this system matured is the fee it states today: CAN$7. That stability is worth naming, because it makes the scam test absolute. There is no year in which a larger official charge was correct, no tier, no surcharge. Seven Canadian dollars, on canada.ca, is the entire transaction."),
       ("h2","The Wire desk verdict"),
       ("p","If you are visa-exempt and flying to Canada, the eTA is the cheapest, longest-lasting authorisation in this comparison — and the easiest to overpay for, precisely because the real price is so low that a marked-up total still looks plausible. Apply on the official page linked below, apply before you book, and treat every other price as a toll charged by a middleman. For how the eTA sits alongside ESTA, the UK ETA and the rest, ETA Atlas keeps the comparison in one place."),
      ]),
 dict(slug="eta-il-25-shekels-mandatory-january-2025",
      title="ETA-IL: Israel's 25-shekel authorisation, mandatory since January 2025",
      date="2026-12-05", date_label="5 December 2026", cats=["authorisations"],
      desc="Since 1 January 2025, visa-exempt visitors to Israel need an ETA-IL before boarding: 25 shekels on the official PIBA portal, valid two years. Who needs one and how it works.",
      official="https://israel-entry.piba.gov.il/apply-for-an-eta-il-2/", official_label="israel-entry.piba.gov.il — Official ETA-IL application (Population and Immigration Authority, Israel)",
      source="Population and Immigration Authority (PIBA), Israel — official ETA-IL portal and help centre, read 5 December 2026",
      body=[
       ("h2","Mandatory since 1 January 2025"),
       ("p","Israel's entry in the authorisation wave is the ETA-IL, run by the Population and Immigration Authority — PIBA. It has been mandatory since 1 January 2025 for nationals of visa-exempt countries: travellers who once simply arrived with a passport must now hold an approved electronic travel authorisation before they board. The system completed its rollout quietly compared with the UK ETA's enforcement headlines, but its legal position is the same. No authorisation, no boarding — the check happens at departure, not at Ben Gurion."),
       ("h2","The fee: 25 shekels"),
       ("p","An ETA-IL application costs 25 Israeli shekels — 25 NIS — paid online by card on the official portal, and the fee is non-refundable. Set against its peers, it is the cheapest of the major authorisations: the UK ETA is £20, the future ETIAS is set at €20, and the US ESTA is $40.62. The shekel figure also gives travellers a precise scam test. The official fee is 25 shekels, not a three-figure sum in dollars; any site whose total looks like a visa fee is not the Israeli government, however official its design feels."),
       ("h2","Who must apply — at every age"),
       ("p","The ETA-IL is for nationals of countries exempt from Israel's B/2 visitor visa. PIBA's help centre is explicit on the point travellers most often get wrong: any person, regardless of age, arriving from a visa-exempt country must obtain an ETA-IL — babies and children included, with an adult completing the form on a minor's behalf. Israeli citizens and holders of an Israeli identity number do not need one. And if your nationality requires a B/2 visa for Israel, the ETA-IL is not a shortcut around it: the visa route remains your route, and the authorisation is not open to you as a substitute."),
       ("h2","Validity and stays"),
       ("p","An approved ETA-IL is valid for two years, or until the passport you applied with expires, whichever comes first, and it covers multiple trips in that window. Each visit under it is capped at 90 days; staying longer requires an extension request to PIBA before the 90 days run out. Two consequences follow from the passport link, both familiar from every system on this site. A new passport ends the authorisation early. And PIBA's help centre adds changes many travellers would not guess: if you obtain a new passport or change your name, gender or country of citizenship, you must apply for a new travel authorisation — and the 25-shekel fee is charged again for each new application."),
       ("h2","Apply before you book, not before you board"),
       ("p","PIBA's own recommendation is unusually far-sighted, and worth following literally: submit the application at least 72 hours before booking flight tickets, hotel rooms and other travel expenses — not merely 72 hours before flying. The logic is sound. A decision is normally returned by email, and PIBA does not require you to print it, though carrying the confirmation number is advised. But if an application needs a second look, the traveller who has not yet paid for flights has options the traveller at the check-in desk does not. The authorisation is permission to travel, not a guarantee of entry — the final decision still rests with the border officer on arrival."),
       ("h2","The official channel, and only the official channel"),
       ("p","Applications are made on the Population and Immigration Authority's portal, israel-entry.piba.gov.il. The address test is the same one this site teaches for every system: the official site ends in gov.il, and PIBA's help centre — eta@piba.gov.il — sits on the same domain. Intermediary sites are not official, and the fee exposes them instantly, because there is nothing legitimate to add to 25 shekels except a markup. Start from the portal linked below, or from an Israeli embassy or consulate page — never from a search advert."),
       ("h2","Where ETA-IL sits among its peers"),
       ("p","The ETA-IL completes the pattern this site exists to track. One by one, the major visa-exempt destinations have moved the border check to before departure: the United States with ESTA, the United Kingdom with its ETA, Canada with the eTA, New Zealand with the NZeTA, Korea with K-ETA, and the European Union with ETIAS still to come. Israel's version is the cheapest of the set and, at two years, as durable as most. What differs between systems is never the shape — an online form, a small fee, a passport link — but the details: the exact fee, the exact validity, the exact official address. Those details are the whole game, and they are why every post on this site ends at the official source."),
       ("h2","The Wire desk verdict"),
       ("p","Visa-exempt and heading to Israel: apply on the official PIBA portal, at least 72 hours before you commit money to the trip, and expect to pay exactly 25 shekels per person — children included. Keep the confirmation number, watch the passport-expiry date against the two-year validity, and re-apply if your passport or personal details change. For the cross-system picture, ETA Atlas keeps the comparison in one place."),
      ]),
 dict(slug="etias-no-start-date-december-2026",
      title="ETIAS still has no start date: the December 2026 status, sourced",
      date="2026-12-04", date_label="4 December 2026", cats=["authorisations"],
      desc="As of December 2026 ETIAS is not in operation and has no confirmed start date. What the official EU portal says now, what changed, and what to do instead.",
      official="https://travel-europe.europa.eu/etias_en", official_label="travel-europe.europa.eu — Official ETIAS portal (European Union)",
      source="European Union — official ETIAS portal, travel-europe.europa.eu, re-checked 20 December 2026",
      body=[
       ("h2","The short answer"),
       ("p","ETIAS is not running. As of December 2026 there is no application form to fill in, no fee to pay, and no confirmed start date. If you are travelling to Europe on a visa-exempt passport in the coming months, you travel exactly as before — with one real change at the border itself, the Entry/Exit System, which is already live and covered below."),
       ("p","That is not our reading of the rumours. It is the position stated on the European Union's own traveller portal at travel-europe.europa.eu: ETIAS is not in operation, and the EU will announce the specific start date several months in advance. No announcement of a specific date had been made when the Wire desk checked the portal on 4 December 2026."),
       ("h2","What changed: the Q4 2026 window disappeared"),
       ("p","For a long stretch, the official portal carried a planning window: ETIAS was expected to start in the last quarter of 2026, following the Entry/Exit System. That window shaped thousands of travel guides, airline pages and news stories — many of which still quote it as if it were a date."),
       ("p","The window is no longer there. The current official wording promises only that the date will be announced several months before launch. The Wire desk treats that removal as the story: a planning window was withdrawn, and nothing has replaced it. Any site, video or post that still gives you a specific ETIAS start day or month is quoting an old page, a guess, or an invention — not the EU."),
       ("p","A later Commission communication has referred to planning for a 2027 window in a specific national context. A planning reference is not a launch date, and we do not present it as one. When the EU publishes a specific date on the official portal, this post will be updated and the change logged with its source."),
       ("h2","Why the delay keeps happening"),
       ("p","ETIAS does not stand alone. It sits on top of the Entry/Exit System (EES), the EU's digital record of entries and exits that replaced passport stamps for short-stay visitors. EES itself was phased in from October 2025 and only became fully operational on 10 April 2026. ETIAS was always sequenced after EES had bedded in, so every slip in the border system pushed the authorisation system behind it."),
       ("p","There is also a scale problem worth stating plainly. ETIAS will apply to visa-exempt visitors from more than 60 countries travelling to 30 European countries. Launching a pre-travel screening system at that scale, with carriers required to check authorisations before boarding, is not a switch the EU can flip quietly — which is precisely why it has promised several months of notice."),
       ("h2","What is actually live at the European border now: EES"),
       ("p","The change travellers do meet today is EES. Since 10 April 2026 the system has been fully operational at Schengen external borders: on a first entry, a border officer records fingerprints and a facial image, and entries and exits are logged digitally instead of by ink stamp. There is no EES application, no EES fee and no EES website form — anyone selling one is running a scam, a point we return to in our scam coverage."),
       ("p","EES and ETIAS are routinely confused, including by otherwise careful guides. EES records you at the border and is already here. ETIAS, when it starts, will be permission checked before you travel. Confusing the two leads to the two commonest errors we see: travellers trying to 'apply for EES' in advance, and travellers believing ETIAS is already required because their fingerprints were taken."),
       ("h2","What you should do now"),
       ("p","First, nothing — in the specific sense that there is nothing to apply for and nothing to pay. Second, check your passport's validity and your Schengen short-stay allowance as you normally would; those rules have not changed. Third, if a website offers to sell you an ETIAS, an ETIAS 'pre-registration' or a place in an ETIAS queue, close it. There is no queue. The only official channel, when the system opens, will be the EU's own portal and app under the europa.eu domain."),
       ("p","If your trip is months away, the sensible habit is a single re-check of the official portal a few weeks before you travel. The EU has committed to announcing the date several months ahead, so a genuine launch cannot ambush a traveller who checks once, late, in the right place."),
       ("h2","How the Wire desk will cover the launch"),
       ("p","We will not publish a start date until the official portal does. When it does, we will log the date, the transition arrangements and the fee in force — which, as our companion post explains, is already set in law at €20, not the €7 figure still circulating from the original 2018 regulation. Until then, this post's headline stands: no start date."),
       ("p","Travelling soon and want to check what you actually need for your passport today? Our sister site ETA Atlas runs a free checker covering ETIAS, EES, the UK ETA, ESTA and more — see the link in the box below. For arrival forms rather than authorisations, Arrival Atlas covers the other half of the paperwork."),
      ]),
 dict(slug="etias-fee-20-euros-not-7",
      title="The ETIAS fee is €20, not €7: the July 2025 law that set it",
      date="2026-12-03", date_label="3 December 2026", cats=["authorisations"],
      desc="The ETIAS fee is €20 by law — Delegated Regulation (EU) 2025/1411 of 16 July 2025 replaced the old €7 figure. Who pays, who is exempt, and why €7 persists.",
      official="https://travel-europe.europa.eu/etias_en", official_label="travel-europe.europa.eu — Official ETIAS portal (European Union)",
      source="Commission Delegated Regulation (EU) 2025/1411 of 16 July 2025 (EUR-Lex, Official Journal), read 4 December 2026; official ETIAS portal re-checked 20 December 2026",
      body=[
       ("h2","The number, and the law behind it"),
       ("p","When ETIAS eventually launches, an application will cost €20. Not €7. The €7 figure was real once — it was written into the original ETIAS regulation, Regulation (EU) 2018/1240, in 2018 — but it no longer is the law. On 16 July 2025 the European Commission adopted Delegated Regulation (EU) 2025/1411, which amended Article 18 of the 2018 regulation and replaced the fee with a single sentence: a travel authorisation fee of EUR 20 shall be paid by the applicant for each application."),
       ("p","The delegated regulation was published in the Official Journal of the European Union in October 2025 and entered into force the following month. The Wire desk has read the text on EUR-Lex, the EU's official law database. There is no ambiguity in it, and no second figure hiding in an annex: €20 per application."),
       ("h2","Why the Commission raised it"),
       ("p","The reasoning given at the time was cost. The €7 figure was set in 2018 prices, for a system that was then expected to launch years earlier than it will. Development and operating costs rose, inflation moved, and the Commission used its delegated power under the original regulation to reset the fee so that the system's running costs are covered by the travellers who use it. One can agree or disagree with the policy; what is not in dispute is the legal result."),
       ("p","The comparison the Commission itself invites is with peer systems. The UK ETA now costs £20. The US ESTA costs $40.62. Against those, a €20 authorisation lasting three years is no longer the outlier it would have been at €7 — a point worth holding in mind before treating the rise as uniquely European sharp practice."),
       ("h2","Who pays — and who does not"),
       ("p","The fee is per application, not per trip. An approved ETIAS is valid for three years, or until the passport used to apply expires, whichever comes first — so for most travellers €20 covers three years of short trips to 30 European countries. A new passport means a new application and a new fee."),
       ("p","Not everyone pays. Applicants under 18 and over 70 are exempt from the fee, though they still need the authorisation itself when the system is live. Certain family members of EU citizens exercising free-movement rights are also exempt under the regulation. Everyone else should expect to pay exactly €20, once, on the official channel only — a detail that matters, because the gap between €20 and what look-alike sites charge is where the money is made off confused travellers."),
       ("h2","Why €7 refuses to die"),
       ("p","Three reasons. First, the original regulation is still the document most guides link to, and summaries written before July 2025 were never updated. Second, €7 was repeated for seven years, in every language, until it became the 'known' price. Third — and least charitably — an old, low official price is commercially useful to intermediaries: a site quoting '€7 official fee plus our service charge' can present a €60 total as if most of it were the state's. With the real fee at €20, that arithmetic collapses, which is exactly why the correction matters."),
       ("p","Search results will keep showing €7 for some time. Treat any page that quotes it as a current price as a page that has not been checked since mid-2025 — and ask what else on it is stale. Dates are the tell: a fee claim without a checked-on date is a claim nobody has stood behind recently."),
       ("h2","What to do with this today"),
       ("p","Nothing is payable now, because ETIAS is not in operation and no application exists — our status post covers that in full. The €20 figure is for planning and for scam-spotting: when the system opens, €20 on the official europa.eu channel is the whole official cost. Any other total, at any time, includes somebody else's margin."),
       ("p","When the launch date is finally announced, the fee question is already settled — unusually for this story, the price was fixed in law before the date was. Bookmark the official portal, ignore the €7 pages, and if you want the wider picture for your passport, ETA Atlas tracks every major authorisation system in one checker."),
      ]),
 dict(slug="uk-eta-20-pounds-enforcement-february-2026",
      title="UK ETA at £20: strict enforcement since February 2026",
      date="2026-12-02", date_label="2 December 2026", cats=["authorisations"],
      desc="The UK ETA costs £20 since April 2026 and has been strictly enforced since 25 February 2026 — carriers check before boarding. Who needs one, who cannot have one.",
      official="https://www.gov.uk/guidance/apply-for-an-electronic-travel-authorisation-eta", official_label="GOV.UK — Apply for an electronic travel authorisation (ETA)",
      source="GOV.UK — ETA guidance, re-checked 20 December 2026; Home Office announcements read 4 December 2026",
      body=[
       ("h2","Two dates that define the UK ETA today"),
       ("p","The United Kingdom's Electronic Travel Authorisation is the most fully settled system the Wire desk covers, and its current shape is defined by two dates. On 25 February 2026, strict enforcement began: eligible visitors without an ETA could no longer expect to board. On 8 April 2026, the fee rose to £20. Everything else about the scheme — who needs it, how long it lasts, where to apply — hangs off those two facts."),
       ("p","Before February 2026 there was a long, forgiving rollout. The scheme opened in stages from November 2023, extended to most non-European visa-exempt nationals in January 2025 and to European nationals in April 2025, but carriers were not yet turning people away as a matter of routine. That grace period is over. The Home Office's phrase for the current policy is 'no permission, no travel', and it is descriptive: airlines, ferry operators and international rail carriers check ETA status against Home Office records before boarding."),
       ("h2","The fee: £10, then £16, now £20"),
       ("p","The ETA launched at £10. It rose to £16 in April 2025, when the scheme extended to Europeans, and to £20 for applications made on or after 8 April 2026. GOV.UK states the current fee plainly, and also states the uncomfortable part plainly: there is no refund, even if the application is refused. Old prices dominate old guides, so the same rule applies here as with ETIAS — a page quoting £10 or £16 as the current price is a page that has not been re-checked."),
       ("p","For the £20, an ETA lasts two years or until the passport it is linked to expires, whichever is sooner, and covers multiple visits of up to six months each. It is permission to travel, not a visa and not a guarantee of entry: a Border Force officer still decides admission on arrival, as GOV.UK's own guidance says."),
       ("h2","Who needs one — and who cannot have one"),
       ("p","The ETA is for visitors who do not need a visa for short stays — the Home Office put the number at 85 nationalities when it announced enforcement, including the United States, Canada, Australia, New Zealand and European countries. If your nationality needs a visa for the UK, the ETA is not your route at all; the visa system is."),
       ("p","The sharpest edge case is dual citizens. British and Irish citizens do not need — and cannot be granted — an ETA. A dual British citizen travelling on a foreign passport alone can therefore be stuck in a way a foreign visitor cannot: the answer is to travel on a valid British passport, or on a foreign passport carrying a certificate of entitlement to the right of abode. This catches people out precisely because it is counter-intuitive, and it is the single most common UK ETA problem reported since enforcement began."),
       ("h2","Applying without overpaying"),
       ("p","There are exactly two official channels: the UK ETA app and GOV.UK. GOV.UK warns against websites that imitate government services and states that no other site or app can deliver a faster decision. Decisions are usually quick, but the official advice is to allow three working days — and since enforcement, you cannot travel on a pending application and fix it at the border. Apply when you book, not when you pack."),
       ("p","Each traveller, babies included, needs their own ETA at £20 a head. Renewing a passport invalidates the ETA linked to the old one: a new passport means a new application and a second £20. Neither fact is hidden on GOV.UK, but both are routinely missed by families who budget for one fee per trip rather than one per person per passport."),
       ("h2","The Wire desk verdict"),
       ("p","Of the big authorisation systems, the UK ETA is the one where 'I did not know' has stopped working as an explanation. It is live, enforced at the departure gate rather than the arrivals desk, and priced at £20 on exactly two official channels. Check whether your passport needs one — ETA Atlas runs the cross-system check — and apply on GOV.UK or the official app in good time."),
      ]),
 dict(slug="esta-fee-40-62-september-2025",
      title="ESTA now costs $40.62: what changed in September 2025",
      date="2026-12-01", date_label="1 December 2026", cats=["authorisations"],
      desc="ESTA rose from $21 to $40 on 30 September 2025 under Public Law 119-21, then to $40.62 by inflation adjustment in October 2026. The breakdown, sourced to CBP.",
      official="https://esta.cbp.dhs.gov", official_label="esta.cbp.dhs.gov — Official ESTA application (U.S. Customs and Border Protection)",
      source="U.S. Customs and Border Protection — official ESTA fee guidance and Federal Register fee notices under Public Law 119-21, re-checked 20 December 2026",
      body=[
       ("h2","A fee that doubled — then kept moving"),
       ("p","For years, an ESTA cost $21, a figure so stable it felt permanent. It is not the price any more. On 30 September 2025 the fee rose to $40, and after the inflation adjustments the law now requires, the official ESTA site charges $40.62 for an approved application — the figure in force since 16 October 2026. A refused application costs $10.62, the processing portion, which every applicant pays."),
       ("p","ESTA — the Electronic System for Travel Authorization — is the online permission citizens of Visa Waiver Program countries need before travelling to the United States for tourism or business stays of up to 90 days without a visa. It is run by U.S. Customs and Border Protection (CBP), and the only official places to apply are esta.cbp.dhs.gov and CBP's official ESTA Mobile app."),
       ("h2","The law: Public Law 119-21"),
       ("p","The increase was not an agency whim. It was written into the 2025 budget law, Public Law 119-21 — the legislation widely known as HR-1 or the One Big Beautiful Bill Act — in its section on immigration fees. That law added a new Treasury General Fund component of at least $13 to the ESTA charge and provided for the operational fee to be adjusted for inflation each fiscal year. CBP implemented the rise by Federal Register notice, effective 30 September 2025, the end of the US fiscal year."),
       ("p","The $40.62 total breaks down into three parts set by law: $17 for the travel authorisation itself, $10.62 as the cost-recovery charge for running the ESTA system — the part charged to every applicant, approved or not — and $13 for the Treasury General Fund. That structure explains the otherwise odd refused-application price: a refusal pays only the $10.62 processing element."),
       ("h2","The inflation escalator is the real story"),
       ("p","The September 2025 jump made the headlines; the escalator is what travellers will actually live with. The fee moved from $40 to $40.27 for fiscal year 2026, then to $40.62 from 16 October 2026 after a further inflation adjustment published in the Federal Register. In other words, there is no longer a single 'ESTA price' that stays true for years. There is a price per fiscal year, and any guide quoting a round, old figure — $21 above all — is describing a system that no longer exists."),
       ("p","For families the arithmetic is not trivial: ESTA is charged per person, per application, so four travellers pay four fees — roughly $162 at the current rate — and a new passport means a new application at whatever the then-current fee is. Approvals are normally valid for two years or until the passport expires."),
       ("h2","Applying at the official price"),
       ("p","CBP's advice has not changed even as the fee has: apply at least 72 hours before travel, apply only on the official site or app, and be suspicious of any third-party charge on top of $40.62. Commercial ESTA sites remain one of the most durable markups in travel — the form they resell is the same form, the decision is made by the same CBP system, and no intermediary can speed it up or improve its odds."),
       ("p","One more discipline point. Proposals to expand the ESTA form — including around social-media disclosure — have been reported and debated through 2025 and 2026. As of the Wire desk's check, the social-media section of the official form remained optional. We report what the live form asks, not what a proposal says it might ask, and we will log any change here with its Federal Register source when — and only when — it takes effect."),
       ("h2","The Wire desk verdict"),
       ("p","Budget $40.62 per person, expect the number to edge up each fiscal year, and pay it only to CBP. If you hold an ESTA approved before the rises, it remains valid on its own terms until it expires — the increases apply to new applications. For the full picture across systems — ESTA alongside ETIAS, the UK ETA and the rest — ETA Atlas keeps the comparison in one place."),
      ]),
 dict(slug="k-eta-exemption-extended-31-december-2027",
      title="K-ETA exemption extended to 31 December 2027: who is exempt",
      date="2026-11-30", date_label="30 November 2026", cats=["authorisations","arrival-forms"],
      desc="Korea's Ministry of Justice extended the temporary K-ETA exemption for 22 countries and regions to 31 December 2027. Who is exempt, who still needs a K-ETA, and the arrival card.",
      official="https://www.k-eta.go.kr", official_label="k-eta.go.kr — Official K-ETA site (Korea Immigration Service, Ministry of Justice)",
      source="Korea Immigration Service / Ministry of Justice — K-ETA official notice of 23 November 2026 and k-eta.go.kr, read 4 December 2026",
      body=[
       ("h2","One more year — announced on 23 November 2026"),
       ("p","South Korea's temporary K-ETA exemption will run for another year. On 23 November 2026 the Ministry of Justice announced on the official K-ETA site that the exemption period is extended from 1 January 2027 to 31 December 2027, Korea time, for the countries and regions where it currently applies. Travellers from those places can continue to visit Korea visa-free without obtaining a K-ETA first."),
       ("p","The K-ETA — Korea Electronic Travel Authorization — is the pre-travel authorisation for visa-free visitors, introduced in 2021. The exemption is a pause button pressed on it for a defined list of countries, first applied in April 2023 to support tourism recovery, and renewed one year at a time ever since. The 2027 extension is the third such renewal, and its one-year-at-a-time pattern is itself information: nothing has been announced for 2028, and travellers planning that far ahead should re-check rather than assume."),
       ("h2","Who is exempt until the end of 2027"),
       ("p","The exemption covers 22 countries and regions — including Australia, Austria, Belgium, Canada, Denmark, Finland, France, Germany, Hong Kong, Italy, Japan, Macao, the Netherlands, New Zealand, Norway, Poland, Singapore, Spain, Sweden, Taiwan, the United Kingdom and the United States. The November notice does not reprint the list; it extends the exemption for 'the countries and regions currently exempt', and the list above is the current one as published through official Korean government channels. The definitive test for your own passport is the eligibility check on the official K-ETA site itself."),
       ("p","Exemption from K-ETA is not exemption from everything. It does not change how long you may stay — that is set by your visa-free entry terms, typically 90 days for most of the listed countries — and it does not remove the arrival declaration. What it removes is the pre-travel application and its fee."),
       ("h2","Who still needs a K-ETA"),
       ("p","If your country allows visa-free entry to Korea but is not on the 22-country exemption list, you still need a K-ETA before boarding: ₩10,000 (about US$7), applied for only on k-eta.go.kr or the official app, normally decided within 72 hours and valid for three years. Age exemptions also exist independently of nationality — travellers aged 17 or under and 65 or over are exempt from K-ETA under the official guidance. And if your nationality needs a visa for Korea, neither K-ETA nor the exemption is your route at all."),
       ("p","Exempt travellers may still apply for a K-ETA voluntarily if they want its benefits — the official notice says so expressly. The practical benefit Korean authorities point to is that a valid K-ETA holder is excused the separate arrival card. Most exempt travellers will not find ₩10,000 worth of convenience in that trade, but the choice is genuinely theirs, which is more than can be said for most systems on this site."),
       ("h2","The arrival card you file instead"),
       ("p","Travellers entering without a K-ETA file Korea's arrival declaration. Since February 2025 that can be done online through the free e-Arrival Card, filed within the three days before arrival, Korea time — the paper card remains accepted as well. Our sister site Arrival Atlas covers the e-Arrival Card's window and exemptions in full; the point for this post is simply not to confuse the two systems. K-ETA is permission, arranged (or, for now, waived) before travel. The arrival card is a declaration about this trip, filed close to departure, and free."),
       ("h2","The Wire desk verdict"),
       ("p","For the 22 listed countries, Korea in 2027 needs no pre-travel authorisation at all — the simplest position of any major destination the Wire desk tracks, and a deliberate tourism policy rather than an oversight. For everyone else visa-free, the K-ETA remains a ₩10,000, official-site-only application. Either way, the only address to trust is k-eta.go.kr, and the date to remember is 31 December 2027: the day this exemption, as currently announced, runs out."),
      ]),
 dict(slug="fake-etias-sites-spot-in-30-seconds",
      title="Fake ETIAS sites: how to spot one in 30 seconds",
      date="2026-11-29", date_label="29 November 2026", cats=["scam-alerts","arrival-forms"],
      desc="ETIAS is not live, so every site selling an ETIAS today is fake by definition. A 30-second check for ETIAS — and the same test for TDAC, ESTA and ETA scams.",
      official="https://travel-europe.europa.eu/etias_en", official_label="travel-europe.europa.eu — Official ETIAS portal (European Union)",
      source="European Union official ETIAS portal; Thailand Immigration Bureau reporting (March 2026) via Arrival Atlas; GOV.UK and CBP scam guidance, read 4 December 2026",
      body=[
       ("h2","The easiest scam check in travel"),
       ("p","Here is the whole test, and it takes less than 30 seconds: ETIAS is not in operation. There is no application, no form and no fee being collected by the European Union today. Therefore every website, app, advert or agent offering to sell you an ETIAS — at any price, in any language, with any promise — is not the EU. You do not need to inspect its design, read its reviews or check its small print. The product does not exist yet, so nobody can legitimately sell it."),
       ("p","That single fact makes fake ETIAS sites the purest scam in the authorisation market. Fake ESTA and ETA sites at least imitate a real transaction. A fake ETIAS site sells a receipt for a future system — often dressed up as 'pre-registration', 'early application' or a 'queue place', none of which exist in the EU's plans. When ETIAS does launch, applications will be taken only through the EU's official portal and app under the europa.eu domain."),
       ("h2","The 30-second routine, for any system"),
       ("p","First, look at the address bar — not the logo, not the colours, the address. Official systems live on government domains: europa.eu for ETIAS, GOV.UK for the UK ETA, a .dhs.gov address for ESTA, k-eta.go.kr for Korea. Scam sites imitate the name, not the domain: expect extra words like 'official', 'apply', 'online' or a country name padded around the real system's name, on a commercial suffix."),
       ("p","Second, check the price against the official one. ETIAS will be €20. The UK ETA is £20. ESTA is $40.62. K-ETA is ₩10,000. A total above the official figure means a middleman has inserted itself; a total collected for a system that is not live means something worse. Third, read the promise. Governments do not offer express processing, guaranteed approval or countdown-timer discounts. Urgency is a sales technique, and official systems have nothing to sell you beyond the authorisation itself."),
       ("h2","This is not a small problem — Thailand measured it"),
       ("p","If the scale of look-alike sites seems exaggerated, consider the one hard measurement in this field. In March 2026, Thailand's Immigration Bureau reported that at least 10% of foreign arrivals had registered through fraudulent websites for the TDAC — the Thailand Digital Arrival Card, a form that is completely free on the official portal. One in ten arrivals, for a free form, in a single country. That is the market fake ETIAS sites are preparing for: millions of travellers who will need a €20 authorisation, searching for it under time pressure, in a results page full of adverts."),
       ("p","The TDAC lesson generalises. Every system the Wire desk covers has the same shape — a modest official fee or a free form, a single official address, and a crowd of commercial copies ranked by advertising spend rather than legitimacy. Search engines do not sort this for you. The address bar does."),
       ("h2","If you have already paid"),
       ("p","Act on the assumption that the seller has your personal data and your card details, because it does. If you paid for an 'ETIAS', there is no application to check the status of — nothing was filed, because nothing can be filed. Contact your card issuer about the charge, and treat any follow-up emails from the site asking for 'additional documents' as the second stage of the same fraud. If you paid an inflated price for a real system like ESTA or the UK ETA, check your status only on the official site; a middleman's submission may or may not exist, and only the government's record decides whether you board."),
       ("p","Then re-apply — or, for ETIAS, simply wait — through the official channel linked below. And note the pattern for next time: the travellers Thailand counted were not careless people. They were ordinary people who searched, clicked an advert and trusted a professional-looking page. Professional-looking is the product these sites actually manufacture."),
       ("h2","The Wire desk rule"),
       ("p","Never start an authorisation from a search advert. Start from a bookmark, a government homepage, or a guide — like ETA Atlas's official-links pages or Arrival Atlas's scam checker — that publishes the one official address and the official price side by side. Thirty seconds in the address bar is the cheapest insurance in travel. For ETIAS specifically, the insurance is even simpler until launch day: if it asks for money, it is fake."),
      ]),
]

def esc(s): return H.escape(s, quote=True)

# --- 11 Dec 2026 review: SEO titles (<=60) + description range guard ---
SEO_TITLES_11DEC = {'/': 'Travel Rules Wire — ETA, ETIAS & Arrival Forms', '/status-board/': 'Travel Authorization Status Board — Fees & Official Sites, Checked 20 Dec 2026', '/posts/canada-eta-ca7-only-official-price/': 'Canada eTA: CA$7 Is the Only Official Price', '/posts/ees-entry-exit-system-traveller-checklist/': 'EES Traveller Checklist: European Border Changes', '/posts/esta-fee-40-62-september-2025/': 'ESTA Now Costs $40.62: September 2025 Change', '/posts/eta-il-25-shekels-mandatory-january-2025/': "ETA-IL: Israel's 25-Shekel Authorisation", '/posts/etias-fee-20-euros-not-7/': 'ETIAS Fee Is €20, Not €7: The 2025 Law', '/posts/etias-no-start-date-december-2026/': 'ETIAS Still Has No Start Date: Dec 2026 Status', '/posts/fake-etias-sites-spot-in-30-seconds/': 'Fake ETIAS Sites: Spot One in 30 Seconds', '/posts/india-e-arrival-card-who-files-when-and-where/': 'India e-Arrival Card: Who Files, When, Where', '/posts/k-eta-exemption-extended-31-december-2027/': 'K-ETA Exemption Extended to 31 December 2027', '/posts/mdac-and-sg-arrival-card-malaysia-singapore/': 'MDAC + SG Arrival Card: Malaysia & Singapore', '/posts/nzeta-ivl-total-cost-maths/': 'NZeTA + IVL: Real Total NZ$117 or NZ$123', '/posts/tdac-scam-warning-the-official-card-is-free/': "TDAC Scam Warning: Thailand's Card Is Free", '/posts/uk-eta-20-pounds-enforcement-february-2026/': 'UK ETA £20: Enforcement Since February 2026'}
SEO_DESCS_11DEC = {}
SEO_PAD_11DEC = ' Dated, sourced, and ending with the official government link only, every time.'
def _seo_fix_11dec(title, desc, path):
    title = SEO_TITLES_11DEC.get(path, title)
    desc = SEO_DESCS_11DEC.get(path, desc)
    desc = desc.strip()
    if desc.endswith("..."):  # pre-truncated excerpt: drop partial last word, pad loop completes it
        desc = desc[:-3].rsplit(" ", 1)[0].rstrip(" ,;:\u2014-") + "."
    desc = desc.replace("...", ".")
    _dangle = {"a","an","the","and","or","to","of","for","with","from","in","on","at","by","is","was","are","were","be","it","its","your","you","every","each","all"}
    while desc.rstrip(".").rsplit(" ",1)[-1].lower() in _dangle or desc.rstrip(".").endswith(("’s","'s")):
        desc = desc.rstrip(".").rsplit(" ",1)[0].rstrip(" ,;:\u2014-") + "."
    if len(desc) > 160:
        cut = desc[:158]
        desc = cut[:cut.rfind(" ")].rstrip(" ,;:") + "."
    desc = desc.rstrip(".") + "."
    for _extra in (SEO_PAD_11DEC, " Checked and dated on the page.",
                   " Sources are linked on the page.", " Updated by the Wire desk.",
                   " Dated and sourced.", " Dated."):
        if len(desc) >= 140:
            break
        if len(desc) + len(_extra) <= 160:  # never truncate a pad mid-sentence
            desc = desc + _extra
    return title, desc

# --- 11 Dec 2026 SEO/query pass: BreadcrumbList schema (matches visible Home crumb) ---
def _crumb_schema(path, title):
    if path == "/":
        return ""
    name = title.split(" | ")[0].split(" \u2014 ")[0].strip()
    if path.startswith("/category/"):
        slug = path.strip("/").split("/")[-1]
        name = {"uae": "UAE"}.get(slug, slug.replace("-", " ").title())
    data = {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Home", "item": BASE + "/"},
                {"@type": "ListItem", "position": 2, "name": name, "item": BASE + path}]}
    return '<script type="application/ld+json">' + json.dumps(data) + '</script>\n'

def head(title, desc, path, extra="", noindex=False):
    title, desc = _seo_fix_11dec(title, desc, path)
    if path == "/saved/": noindex = True  # personal list, no search value
    robots = "noindex, follow" if noindex else "index, follow"
    canon = "" if noindex else f'<link rel="canonical" href="{BASE}{path}">'
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="robots" content="{robots}">
<meta name="google-site-verification" content="4cG-Xgdo_r61ClE7yeh8MrbAPYSqcxFUXi9z2Y-alfo">
<meta name="msvalidate.01" content="1E87C6B7FD19545AFC1FB12AB9DDC39A">
<script async src="https://www.googletagmanager.com/gtag/js?id=G-GM7TTQ431P"></script>
<script>
window.dataLayer = window.dataLayer || [];
function gtag(){{dataLayer.push(arguments);}}
gtag('js', new Date());
gtag('config', 'G-GM7TTQ431P');
</script>
{canon}
<meta property="og:site_name" content="Travel Rules Wire">
<meta property="og:type" content="{'article' if path.startswith('/posts/') else 'website'}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{BASE}{path}">
<meta property="og:image" content="{BASE}/assets/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Travel Rules Wire">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{BASE}/assets/og.png">
<meta name="theme-color" content="{ACCENT}">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<link rel="icon" type="image/png" sizes="48x48" href="/favicon-48.png">
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png">
<link rel="icon" type="image/png" sizes="16x16" href="/favicon-16.png">
<link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Nunito:wght@700;800;900&family=Source+Sans+3:wght@400;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/css/style.css?v=rounded18b">
{_crumb_schema(path, title) if not noindex else ""}{extra}</head>
"""

def header(current=""):
    links = "".join(f'<a href="{u}"{" aria-current=\"page\"" if u==current else ""}>{t}</a>' for u,t in NAV)
    return f"""<body>
<a class="skip-link" href="#main">Skip to main content</a>
<header class="site-header"><div class="wrap header-in">
<a class="logo" href="/"><img class="logo-mark" src="/logo.svg" alt="" width="34" height="34">Travel Rules Wire</a>
<nav class="main-nav" aria-label="Main">{links}</nav>
</div></header>
<div class="ad-slot leader-slot" data-slot="page-top"></div>
"""

RELATED_SITES = [
    ("ETA Atlas", "https://eta-atlas.pages.dev", "Every electronic travel authorisation (ETIAS, ETA, ESTA) checked for your trip"),
    ("Arrival Atlas", "https://arrival-atlas.pages.dev", "Digital arrival forms for every country, with your personal filing window"),
    ("Work-Abroad Finder", "https://work-abroad-finder.pages.dev", "Official work-abroad schemes matched to your passport and age"),
    ("CanIPackIt", "https://canipackit.pages.dev", "Food & customs packing checker"),
    ("CertRoute", "https://certroute.pages.dev", "Vaccine certificate checker"),
]

def related_sites():
    cards = "".join(
        f'<a class="related-card" href="{u}"><span class="related-name">{n}</span>'
        f'<span class="related-desc">{d}</span></a>' for n, u, d in RELATED_SITES)
    return f"""<section class="related-sites"><div class="wrap">
<h2>Related sites</h2>
<div class="related-grid">{cards}</div>
</div></section>
"""

# ---------------------------------------------------------------- fleet directory
# "All our websites" — the complete live fleet (WebMint hub list, 5 Dec 2026).
# The site itself is excluded from its own directory (matched on BASE).
DIRECTORY = [
    ("Study & Scholarships", [
        ("ScholarPath", "https://web.scholarpath.workers.dev", "Scholarships for Pakistani students"),
        ("Scholarship Deadline Wire", "https://scholarship-deadline-wire.pages.dev", "Verified scholarship deadlines, dated"),
        ("Meritwala", "https://meritwala.pages.dev", "MDCAT merit calculator"),
        ("GradeHisab", "https://gradehisab.pages.dev", "GPA & CGPA calculator"),
        ("Typing Test Hub", "https://typingtesthub.pages.dev", "Typing speed test & courses"),
        ("FundsProof", "https://fundsproof.pages.dev", "Proof-of-funds calculator for visas"),
    ]),
    ("Travel & Visas", [
        ("ETA Atlas", "https://eta-atlas.pages.dev", "ETA, ESTA & ETIAS checker"),
        ("Arrival Atlas", "https://arrival-atlas.pages.dev", "Digital arrival forms guide"),
        ("Travel Rules Wire", "https://travel-rules-wire.pages.dev", "Travel rules, dated changes"),
        ("Descent Atlas", "https://citizenship-atlas.pages.dev", "Citizenship by descent checker"),
        ("Work-Abroad Finder", "https://work-abroad-finder.pages.dev", "Work abroad by passport & age"),
        ("UAE Fines Hub", "https://uae-fines-hub.pages.dev", "UAE fines & overstay costs"),
        ("Gulf Settlement Wire", "https://gulf-settlement-wire.pages.dev", "Gulf gratuity & settlement rights"),
        ("PaperChain", "https://paperchain.pages.dev", "Apostille & attestation chain builder"),
        ("CanIPackIt", "https://canipackit.pages.dev", "Food & customs packing checker"),
        ("Family Rights Atlas", "https://family-rights-atlas.pages.dev", "Spouse & dependant rights abroad"),
        ("CertRoute", "https://certroute.pages.dev", "Vaccine certificate checker"),
    ]),
    ("Creator Tools", [
        ("CreatorFlow", "https://creatorsflow-ai.pages.dev", "Free tools for YouTubers"),
        ("SubtitleFlow", "https://subtitleflow-ai.pages.dev", "Subtitle tools & converters"),
        ("Creator Money Wire", "https://creator-money-wire.pages.dev", "YouTube pay & policy news"),
        ("YT Earnings", "https://yt-earnings.pages.dev", "YouTube money calculator"),
        ("PriceMyDeal", "https://pricemydeal.pages.dev", "Brand-deal price calculator"),
        ("CutMint", "https://cutmint.pages.dev", "Auto video editor in your browser"),
        ("SoundMint", "https://soundmint-b7t.pages.dev", "Beat maker & voice studio"),
        ("ToonMint", "https://toonmint.pages.dev", "Cartoon & animation maker"),
        ("PhotoMint", "https://photomint.pages.dev", "Photo editor & ID photos"),
        ("GuestMint", "https://guestmint.pages.dev", "Record podcast guests remotely"),
        ("ClipMint", "https://clipmint-580.pages.dev", "Shorts clipping & captions service"),
    ]),
    ("Money & Pakistan Tools", [
        ("PakCalc", "https://pakcalc.pages.dev", "Pakistan income tax calculator"),
        ("BijliHisab", "https://bijlihisab.pages.dev", "Electricity bill calculator"),
        ("PhoneHisab", "https://phonehisab.pages.dev", "Mobile PTA tax calculator"),
    ]),
    ("Everyday Tools", [
        ("Data File Workbench", "https://datafileworkbench.pages.dev", "Convert & clean data files"),
        ("PDF Tools Hub", "https://pdftoolshub.pages.dev", "PDF tools in your browser"),
        ("Image Tools Hub", "https://imagetoolshub-38j.pages.dev", "Image tools in your browser"),
        ("Text Tools Hub", "https://texttoolshub.pages.dev", "Word counter & text tools"),
        ("DraftMint", "https://draftmint.pages.dev", "Writing tools & word finder"),
        ("Datemint", "https://datemint.pages.dev", "Age & date calculators"),
        ("Qraftly", "https://qraftly.pages.dev", "QR code maker"),
        ("PehchanPhoto", "https://pehchanphoto.pages.dev", "ID photo maker"),
    ]),
    ("Fun & Entertainment", [
        ("Playpocket", "https://playpocket.pages.dev", "200 free browser games"),
        ("Dreamland", "https://dreamlandhd.pages.dev", "Free legal movies & anime"),
        ("Dreamland Audio", "https://dreamland-audio.pages.dev", "Free audiobooks read aloud"),
        ("AniMint", "https://animint.pages.dev", "Anime charts, seasons & manga"),
        ("Anime Watch-Order Wire", "https://anime-watch-order-wire.pages.dev", "Anime watch orders & filler skips"),
        ("Whirlpop", "https://whirlpop.pages.dev", "Spin wheel & name picker"),
        ("PartyMint", "https://partymint.pages.dev", "Multiplayer party games on phones"),
    ]),
    ("Hub", [
        ("WebMint", "https://webmintpk.pages.dev", "All our sites in one hub"),
    ]),
]

def directory_section():
    groups = ""
    for cluster, sites in DIRECTORY:
        items = "".join(
            f'<li><a href="{u}">{n}</a> \u2014 {d}</li>'
            for n, u, d in sites if u != BASE)
        if items:
            groups += f'<div class="dir-group"><h3>{cluster}</h3><ul class="dir-list">{items}</ul></div>'
    return f"""<section class="fleet-directory wrap" id="all-our-websites">
  <h2>All our websites</h2>
  <p class="dir-intro">One small fleet of free sites \u2014 study, travel, creator and everyday tools, plus games and legal entertainment. Every site is free to use.</p>
  <div class="dir-grid">{groups}</div>
</section>
"""


CLOSING_BAND = """<section class="closing-band"><div class="wrap">
  <p class="eyebrow on-deep">Travel Rules Wire</p>
  <h2>Know the real fee and the official link \u2014 before you travel.</h2>
  <p>Every fee rise, delay and launch on this Wire is checked against the official government source and stamped with the date we checked it. The status board keeps all sixteen systems, their fees and their one official site on a single page.</p>
  <a class="closing-cta" href="/status-board/">Open the status board</a>
  <p class="fine">An independent blog, not a government website. We never file applications and never charge for anything: every post ends with the one official government link.</p>
</div></section>
"""

def footer():
    return '<div class="ad-slot" data-slot="page-bottom"></div>\n' + related_sites() + CLOSING_BAND + """<footer class="site-footer"><div class="wrap">
<p><strong>Travel Rules Wire</strong> — the Wire desk. An independent blog, not a government website. We never file applications and never charge for anything: every post ends with the one official government link.</p>
<p class="foot-links"><a href="/">Home</a> · <a href="/status-board/">Status Board</a> · <a href="/category/authorisations/">Authorisations</a> · <a href="/category/arrival-forms/">Arrival Forms</a> · <a href="/category/scam-alerts/">Scam Alerts</a> · <a href="/about/">About</a> · <a href="/privacy/">Privacy</a> · <a href="/#all-our-websites">All our websites</a></p>
<p class="foot-note">Facts checked against official sources — five systems re-checked on 20 December 2026, the rest on 4–5 December 2026; every post and status-board row carries its own checked date. Rules change — always confirm on the official site before you travel. Sister sites: <a href="https://eta-atlas.pages.dev">ETA Atlas</a> · <a href="https://arrival-atlas.pages.dev">Arrival Atlas</a></p>
</div></footer>
<script src="/assets/js/ads.js" defer></script>
<script src="/assets/js/saved.js" defer></script>
</body></html>
"""

def blog_schema():
    data={"@context":"https://schema.org","@type":"Blog","name":"Travel Rules Wire","description":"The dated change-log for travel authorisations (ETIAS, UK ETA, ESTA, eTAs) and digital arrival forms — every fee rise, delay and launch, dated and sourced.","url":BASE+"/"}
    return f'<script type="application/ld+json">{json.dumps(data)}</script>\n'

def website_schema():
    data={"@context":"https://schema.org","@type":"WebSite","name":"Travel Rules Wire","description":"The dated change-log for travel authorisations (ETIAS, UK ETA, ESTA, eTAs) and digital arrival forms \u2014 every fee rise, delay and launch, dated and sourced.","url":BASE+"/"}
    return f'<script type="application/ld+json">{json.dumps(data)}</script>\n'

def article_schema(p):
    data={"@context":"https://schema.org","@type":"Article","image":BASE+"/assets/og.png","inLanguage":"en","headline":p["title"],"description":p["desc"],"datePublished":p["date"],"dateModified":("2026-12-20" if p["slug"] in RECHECKED_20DEC else p["date"]),"mainEntityOfPage":BASE+f'/posts/{p["slug"]}/',"author":{"@type":"Organization","name":"Travel Rules Wire — the Wire desk"},"publisher":{"@type":"Organization","name":"Travel Rules Wire"}}
    return f'<script type="application/ld+json">{json.dumps(data)}</script>\n'

def cat_links(p):
    return " · ".join(f'<a href="/category/{c}/">{CATEGORIES[c]}</a>' for c in p["cats"])

def save_button(p):
    cat = CATEGORIES[p["cats"][0]] if p["cats"] else ""
    return (f'<button type="button" class="save-btn" data-save data-slug="{p["slug"]}" '
            f'data-title="{esc(p["title"])}" data-url="/posts/{p["slug"]}/" '
            f'data-category="{esc(cat)}" aria-pressed="false">Save</button>')

def post_card(p):
    return (f'<article class="post-card"><p class="post-meta">{p["date_label"]} · {cat_links(p)}</p>'
            f'<h2><a href="/posts/{p["slug"]}/">{esc(p["title"])}</a></h2><p>{esc(p["desc"])}</p>'
            f'<p><a href="/posts/{p["slug"]}/">Read the Wire post →</a> {save_button(p)}</p></article>')

def cards_with_ad(posts):
    cards = [post_card(p) for p in posts]
    if len(cards) > 3:
        cards.insert(3, '<div class="ad-slot" data-slot="in-content"></div>')
    return "".join(cards)

def body_html(p, with_ad=False):
    out=[]
    for idx, (kind, text) in enumerate(p["body"]):
        if kind=="h2": out.append(f"<h2>{esc(text)}</h2>")
        else:
            # allow sister-site links in two known sentences via simple markers already plain text; add links after
            t=esc(text)
            t=t.replace("ETA Atlas runs a free checker covering ETIAS, EES, the UK ETA, ESTA and more — see the link in the box below.", '<a href="https://eta-atlas.pages.dev">ETA Atlas</a> runs a free checker covering ETIAS, EES, the UK ETA, ESTA and more.')
            t=t.replace("Arrival Atlas covers the other half of the paperwork.", '<a href="https://arrival-atlas.pages.dev">Arrival Atlas</a> covers the other half of the paperwork.')
            t=t.replace("ETA Atlas tracks every major authorisation system in one checker.", '<a href="https://eta-atlas.pages.dev">ETA Atlas</a> tracks every major authorisation system in one checker.')
            t=t.replace("ETA Atlas runs the cross-system check", '<a href="https://eta-atlas.pages.dev">ETA Atlas</a> runs the cross-system check')
            t=t.replace("ETA Atlas keeps the comparison in one place.", '<a href="https://eta-atlas.pages.dev">ETA Atlas</a> keeps the comparison in one place.')
            t=t.replace("Arrival Atlas covers the e-Arrival Card&#x27;s window and exemptions in full", '<a href="https://arrival-atlas.pages.dev">Arrival Atlas</a> covers the e-Arrival Card\'s window and exemptions in full')
            t=t.replace("ETA Atlas&#x27;s official-links pages or Arrival Atlas&#x27;s scam checker", '<a href="https://eta-atlas.pages.dev">ETA Atlas</a>\'s official-links pages or <a href="https://arrival-atlas.pages.dev">Arrival Atlas</a>\'s scam checker')
            out.append(f"<p>{t}</p>")
        if with_ad and idx == 1:
            out.append('<div class="ad-slot" data-slot="in-content"></div>')
    return "\n".join(out)

def page_home():
    cards=cards_with_ad(POSTS)
    title="Travel Rules Wire — ETIAS, UK ETA, ESTA & Arrival Form Changes, Dated and Sourced"
    desc="Dated travel-rule changes checked on official sources: ETIAS not live (€20 when it opens), UK ETA £20, ESTA $40.62, K-ETA exempt to 2027, free arrival cards."
    strip="""<div class="glance wrap"><div class="glance-item"><strong>ETIAS</strong><span>Not live · No start date · €20</span></div><div class="glance-item"><strong>EES</strong><span>Fully live 10 Apr 2026 · Free</span></div><div class="glance-item"><strong>UK ETA</strong><span>Live · £20 · Enforced 25 Feb 2026</span></div><div class="glance-item"><strong>ESTA</strong><span>Live · $40.62</span></div><div class="glance-item"><strong>K-ETA</strong><span>22 countries exempt to 31 Dec 2027</span></div><div class="glance-item"><strong>TDAC</strong><span>Free · ≥10% used fake sites (Mar 2026)</span></div></div>"""
    body=f"""{header("/")}
<main id="main" tabindex="-1">
<section class="hero"><div class="wrap">
<h1>Know the <span class="hl">real fee</span> and the official link — before you travel.</h1>
<p class="lede">The dated change-log for ETIAS, UK ETA, ESTA, K-ETA and arrival forms. Every fee, delay and launch checked against the official source, stamped with the date. No rumours, no look-alike links.</p>
<p class="hero-free">{len(POSTS)} in-depth posts, free to read</p>
<p class="hero-note">The Wire covers the systems and routes it has checked so far — and travel rules change, so always confirm on the official site before you travel.</p>
<label class="search-label">Search the Wire <input type="search" id="wire-search" placeholder="Try: ETIAS fee, UK ETA, ESTA, scam…" autocomplete="off"></label>
<div id="search-results" aria-live="polite"></div>
</div>{strip}</section>
<section class="wrap"><p class="eyebrow">Latest posts</p><h2>Latest from the Wire desk</h2><div class="post-grid">{cards}</div></section>
<section class="wrap" style="padding:8px 20px 28px"><h2>New guide</h2><p><a href="/etias-vs-esta-vs-uk-eta-vs-canada-eta/"><strong>ETIAS vs ESTA vs UK ETA vs Canada eTA</strong></a> — one table: fees, validity, status, official sites.</p></section>
<section class="band-tint"><div class="wrap"><p class="eyebrow">Status board</p><h2>Every system, one status board</h2><p>Sixteen authorisations and arrival forms — ETIAS to Laos's LDIF — with live status, the official fee, the one official site and a last-checked date for each: the <a href="/status-board/">Travel Rules Wire status board</a>.</p></div></section>
<section class="wrap"><p class="eyebrow">Your trip</p><h2>Check your actual trip</h2><p>Reading about a system is step one. Step two is checking your own passport and dates: <a href="https://eta-atlas.pages.dev">ETA Atlas</a> checks authorisations (ETIAS, ESTA, UK ETA, K-ETA and more), and <a href="https://arrival-atlas.pages.dev">Arrival Atlas</a> checks digital arrival forms and their filing windows. Both are free, and both link only to official government sites.</p></section>
</main>
{directory_section()}
{footer()}"""
    extra=blog_schema()+website_schema()+'<script src="/assets/js/search.js" defer></script>\n'
    return head(title,desc,"/",extra)+body

def page_post(p):
    others="".join(post_card(o) for o in POSTS if o["slug"]!=p["slug"]) 
    title=p["title"]+" | Travel Rules Wire"
    body=f"""{header()}
<main id="main" tabindex="-1"><article class="wrap post">
<p class="crumb"><a href="/">Home</a> / {cat_links(p)}</p>
<h1>{esc(p["title"])}</h1>
<p class="post-meta">By the Wire desk · {p["date_label"]} · {checked_line(p)}</p>
{("<p class=\"post-meta\">"+esc(APPLIES[p["slug"]])+"</p>") if p["slug"] in APPLIES else ""}
<p>{save_button(p)}</p>
{body_html(p, with_ad=True)}
<div class="source-box"><h2>Official source — the only link you need</h2><p><a href="{p["official"]}" target="_blank" rel="noopener">{esc(p["official_label"])}</a></p><p class="src">Source: {esc(p["source"])}. {checked_line(p)}. Confirm on the official site before you travel — rules change.</p></div>
<p>More checks: <a href="https://eta-atlas.pages.dev">ETA Atlas — authorisation checker</a> · <a href="https://arrival-atlas.pages.dev">Arrival Atlas — arrival form checker</a></p>
</article>
<section class="wrap"><h2>More from the Wire</h2><div class="post-grid">{others}</div></section>
</main>
{footer()}"""
    return head(title,p["desc"],f'/posts/{p["slug"]}/',article_schema(p))+body

def page_category(slug):
    name=CATEGORIES[slug]
    posts=[p for p in POSTS if slug in p["cats"]]
    cards=cards_with_ad(posts) or "<p>No posts filed here yet.</p>"
    title=f"{name} — Travel Rules Wire"
    desc=f"Every Travel Rules Wire post in {name}: dated, sourced, and ending with the official government link only."
    body=f"""{header(f'/category/{slug}/')}
<main id="main" tabindex="-1"><section class="wrap page-head"><h1>{name}</h1><p class="lede">{esc(desc)}</p></section>
<section class="wrap"><div class="post-grid">{cards}</div></section></main>
{footer()}"""
    return head(title,desc,f'/category/{slug}/',blog_schema())+body

def page_saved():
    title="Saved articles — Travel Rules Wire"
    desc="The Travel Rules Wire posts you saved on this device. Saves live only in your browser — no account, nothing leaves your device."
    body=f"""{header("/saved/")}
<main id="main" tabindex="-1"><section class="wrap page-head"><h1>Saved articles</h1><p class="lede">Posts you saved with the Save button, kept on this device only — no account and nothing is sent anywhere.</p></section>
<section class="wrap"><p id="saved-empty">You haven't saved anything yet — tap Save on any post.</p><div class="post-grid" id="saved-list"></div></section></main>
{footer()}"""
    return head(title,desc,"/saved/")+body

def page_about():
    title="About — Travel Rules Wire"
    desc="Travel Rules Wire is the Wire desk's dated, sourced change-log for travel authorisations and digital arrival forms. Independent, not a government site."
    body=f"""{header("/about/")}
<main id="main" tabindex="-1"><section class="wrap page-head"><h1>About the Wire</h1></section>
<section class="wrap"><p>Travel authorisations and arrival forms are the fastest-moving paperwork in travel — and the least honestly covered. Fees rise in delegated regulations nobody reads, start dates slip off official portals without announcement, and look-alike websites charge travellers for forms that are free. Travel Rules Wire exists to keep a public, dated record of those changes.</p><h2>How the Wire desk works</h2><ul class="notes"><li>Every fact is checked against an official or primary source, named in the post's source box.</li><li>Every post carries a checked-on date. When a rule changes, we update the post and say what changed.</li><li>Every post ends with the official government link only — never a commercial or look-alike site.</li><li>Unverifiable details are omitted, not guessed.</li></ul><h2>What we are not</h2><ul class="notes"><li>Not a government website, and not connected to any government.</li><li>Not an application service. We never file anything, hold documents or take payments.</li><li>Not immigration advice. For personal cases, use the official site or a licensed adviser.</li></ul><p>Travel Rules Wire sits alongside <a href="https://eta-atlas.pages.dev">ETA Atlas</a> (authorisation checkers) and <a href="https://arrival-atlas.pages.dev">Arrival Atlas</a> (arrival-form checkers) in the same fleet of free guides.</p></section></main>
{footer()}"""
    return head(title,desc,"/about/")+body

def page_privacy():
    title="Privacy — Travel Rules Wire"
    desc="Travel Rules Wire collects no personal data: no accounts, no applications, search runs in your browser over a static index."
    body=f"""{header("/privacy/")}
<main id="main" tabindex="-1"><section class="wrap page-head"><h1>Privacy</h1></section>
<section class="wrap"><p>Travel Rules Wire has no accounts, no application forms and no newsletters. The search box on the home page runs entirely in your browser over a static post index — what you type is never stored or sent anywhere.</p><p>We never ask for passport details, travel documents or payment information. When you follow a link to an official government site, that site's own privacy policy applies.</p><p>Articles you save with the Save button are stored only in your browser's local storage on this device — the list is never sent to us or anyone else, and clearing your browser data removes it.</p><p>This site shows ads served by Adsterra; ad partners may use cookies to show and measure ads.</p></section></main>
{footer()}"""
    return head(title,desc,"/privacy/")+body

def page_404():
    title="Page not found — Travel Rules Wire"
    desc="That page does not exist. Start from the Travel Rules Wire home page."
    body=f"""{header()}
<main id="main" tabindex="-1"><section class="wrap page-head"><h1>That dispatch does not exist</h1><p class="lede">Start again from the <a href="/">Wire home page</a>, or browse <a href="/category/authorisations/">Authorisations</a>, <a href="/category/arrival-forms/">Arrival Forms</a> and <a href="/category/scam-alerts/">Scam Alerts</a>.</p></section></main>
{footer()}"""
    return head(title,desc,"/404.html",noindex=True)+body

CSS = """/* Travel Rules Wire — hard deep teal-green #00695C on pure white. System fonts only. */
:root{--accent:#00695C;--ink:#111;--muted:#555;--line:#e2e2e2}
*{box-sizing:border-box}body{margin:0;font-family:system-ui,-apple-system,'Segoe UI',Roboto,sans-serif;color:var(--ink);background:#fff;line-height:1.65}
.wrap{max-width:980px;margin:0 auto;padding:0 20px}a{color:var(--ink);text-decoration-color:var(--accent);text-decoration-thickness:2px;text-underline-offset:2px}
h1{font-size:2.3rem;line-height:1.15;margin:.2em 0 .4em;font-weight:800;letter-spacing:-.02em}h2{font-size:1.4rem;margin:1.5em 0 .5em;font-weight:800}h3{font-size:1.08rem;margin:.4em 0}
.lede{font-size:1.12rem;max-width:800px}.muted,.src{color:var(--muted);font-size:.9rem}.crumb{color:var(--muted);font-size:.92rem}.notes li{margin:.35em 0}
.site-header{border-bottom:3px solid var(--accent);background:#fff;position:sticky;top:0;z-index:20}.header-in{display:flex;align-items:center;gap:20px;padding-top:12px;padding-bottom:12px;flex-wrap:wrap}
.logo{display:flex;align-items:center;gap:9px;font-weight:800;font-size:1.22rem;text-decoration:none}.logo-mark{width:34px;height:34px;border-radius:8px;display:block;flex:none}
.main-nav{display:flex;gap:4px;flex-wrap:wrap;margin-left:auto}.main-nav a{text-decoration:none;padding:7px 11px;border-radius:7px;font-weight:600;font-size:.95rem}.main-nav a:hover{background:#E0F2F1}.main-nav a[aria-current="page"]{background:var(--ink);color:#fff}
.hero{background:var(--ink);color:#fff;padding:48px 0 0}.hero h1{color:#fff;font-size:2.6rem}.hero .hl{background:var(--accent);color:#fff;padding:0 8px;border-radius:4px}.hero .lede{color:#eee}.hero-kicker{font-weight:700;letter-spacing:.08em;font-size:.82rem;color:#80CBC4}
.search-label{display:block;font-weight:700;margin:22px 0 6px;max-width:640px}.search-label input{display:block;width:100%;margin-top:6px;padding:12px;font:inherit;border:2px solid #fff;border-radius:8px;background:#fff;color:var(--ink)}
#search-results{max-width:640px;padding-bottom:26px}#search-results a{color:#fff;display:block;padding:8px 0}
.glance{display:grid;grid-template-columns:repeat(3,1fr);gap:0;background:#fff;color:var(--ink);border-top:4px solid var(--accent)}
.glance-item{padding:14px 16px;border:1px solid var(--line)}.glance-item strong{display:block;color:var(--accent);font-size:1.02rem}.glance-item span{font-size:.9rem;color:var(--muted)}
.page-head{padding-top:32px}.post-grid{display:grid;grid-template-columns:1fr 1fr;gap:18px;margin:18px 0 30px}
.post-card{border:2px solid var(--line);border-top:5px solid var(--accent);border-radius:10px;padding:16px 18px}.post-card h3 a{text-decoration:none}.post-meta{color:var(--muted);font-size:.88rem;font-weight:600}
.post{max-width:760px}.source-box{border:3px solid var(--accent);border-radius:10px;padding:6px 20px 16px;margin:28px 0;background:#fff}.source-box h2{margin-top:.7em}
.related-sites{margin-top:44px}.related-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:14px;margin:14px 0 4px}.related-card{display:flex;flex-direction:column;gap:5px;border:2px solid var(--line);border-top:5px solid var(--accent);border-radius:10px;padding:15px 17px;text-decoration:none;background:#fff}.related-card:hover{border-color:var(--accent)}.related-name{font-weight:800;font-size:1.05rem;color:var(--accent)}.related-desc{color:#333;font-size:.92rem}
.fleet-directory{margin-top:44px}
.dir-intro{color:var(--muted,#555);font-size:.92rem}
.dir-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:4px 24px}
.dir-group h3{font-size:.95rem;color:var(--accent);margin:14px 0 4px}
.dir-list{list-style:none;margin:0;padding:0}
.dir-list li{font-size:.9rem;margin:.32em 0;color:var(--muted,#555)}
.dir-list a{font-weight:700;color:var(--accent);text-decoration:none}
.dir-list a:hover{text-decoration:underline}
.site-footer{border-top:3px solid var(--accent);margin-top:44px;padding:24px 0 34px}.foot-links{margin:.8em 0}.foot-note{color:var(--muted);font-size:.9rem}
.table-scroll{overflow-x:auto;margin:18px 0}table.status-table{border-collapse:collapse;width:100%;min-width:760px;font-size:.95rem}table.status-table th,table.status-table td{border:1px solid var(--line);padding:10px 12px;text-align:left;vertical-align:top}table.status-table thead th{background:var(--accent);color:#fff}table.status-table tbody th{border-top:3px solid var(--accent);font-weight:700}.faq-item{border:2px solid var(--line);border-top:5px solid var(--accent);border-radius:10px;padding:4px 18px 10px;margin:14px 0}.faq-item h3{margin-top:.7em}
@media(max-width:640px){.hero h1{font-size:2rem}h1{font-size:1.8rem}.post-grid{grid-template-columns:1fr}.glance{grid-template-columns:1fr 1fr}.main-nav{margin-left:0}}

.ad-slot{margin:22px auto;text-align:center}
.ad-label{display:none;font-size:11px;letter-spacing:.1em;text-transform:uppercase;color:#666;text-align:center;margin-bottom:6px}
.ad-slot.filled .ad-label{display:block}
@media (max-width:760px){.ad-slot.leader-slot{display:none}}
/* Mobile overflow guard (11 Dec): third-party ad content (native widget) can inject wider than the viewport (416px at 390) — contain it inside the slot with inner scroll; ad code/keys untouched, desktop unchanged. */
@media (max-width:760px){.ad-slot{max-width:100%;overflow-x:auto;overflow-y:hidden}.ad-slot iframe,.ad-slot img{max-width:100%}}
.hero-free{font-weight:800;font-size:1.05rem;color:#80CBC4;margin:.9em 0 .2em}
.hero-note{color:#ccc;max-width:800px;font-size:.95rem}
.post-grid .ad-slot{grid-column:1/-1;margin:0 auto}
.save-btn{font:inherit;font-weight:700;font-size:.88rem;cursor:pointer;background:#fff;color:var(--accent);border:2px solid var(--accent);border-radius:7px;padding:5px 12px}
.save-btn:hover{background:#E0F2F1}
.save-btn.is-saved{background:var(--accent);color:#fff}

/* === Design Elevation (kit) — #00695C as field; identity hex unchanged === */
:root{--brand:#00695C;--brand-deep:#00332B;--brand-ink:#00473D;--tint-1:color-mix(in srgb,var(--brand) 7%,#fff);--tint-2:color-mix(in srgb,var(--brand) 14%,#fff);--line-c:color-mix(in srgb,var(--brand) 18%,#fff);--sh-1:0 1px 2px rgba(0,51,43,.06),0 10px 30px -12px rgba(0,51,43,.18);--sh-2:0 2px 4px rgba(0,51,43,.08),0 24px 48px -16px rgba(0,51,43,.28);--r-s:10px;--r-m:14px;--r-l:20px;--r-pill:999px}
body{font-family:'Inter',system-ui,-apple-system,'Segoe UI',Roboto,sans-serif;font-size:16.5px}
.wrap{max-width:1180px;padding:0 24px}
h1{font-size:clamp(2rem,4vw,2.6rem);letter-spacing:-.025em;line-height:1.08}
h2{font-size:clamp(1.7rem,3.2vw,2.4rem);letter-spacing:-.02em;line-height:1.15}
.lede{font-size:1.2rem;line-height:1.55}
.eyebrow{font-size:12px;font-weight:700;text-transform:uppercase;letter-spacing:.14em;color:var(--brand-ink);margin:0 0 10px}
.eyebrow.on-deep{color:#80CBC4}
section.wrap{padding-top:clamp(40px,6vw,64px)}
.band-tint{background:var(--tint-1);padding:clamp(56px,9vw,88px) 0;margin-top:clamp(40px,6vw,64px)}
.band-tint .wrap{padding-top:0}
.hero{background:linear-gradient(168deg,#00473D,var(--brand-deep) 62%,#001F19);padding:clamp(56px,8vw,88px) 0 0}
.hero h1{font-size:clamp(2.5rem,5.2vw,3.9rem);line-height:1.05}
.hero-kicker{font-size:12px;letter-spacing:.14em;color:#80CBC4}
.glance{border-top:none;border-radius:var(--r-l);overflow:hidden;box-shadow:var(--sh-2);margin-bottom:-30px;position:relative;z-index:2}
.post-card{border:1px solid var(--line-c);border-top:none;border-radius:var(--r-m);padding:24px;background:#fff;box-shadow:var(--sh-1)}
.post-card:hover{border-color:var(--brand);box-shadow:var(--sh-2)}
.related-card{border:1px solid var(--line-c);border-top:none;border-radius:var(--r-m);padding:20px;box-shadow:var(--sh-1)}
.related-card:hover{border-color:var(--brand);box-shadow:var(--sh-2)}
.faq-item{border:1px solid var(--line-c);border-top:none;border-radius:var(--r-m);padding:18px 22px;background:#fff;box-shadow:var(--sh-1)}
.save-btn{border-radius:var(--r-pill);padding:8px 16px;transition:all .18s}
.save-btn:hover{transform:translateY(-1px)}
.page-head{padding-top:0}
.page-head-band{background:var(--tint-1);padding:clamp(36px,5vw,52px) 0 8px}
.source-box{border-radius:var(--r-m)}
.closing-band{background:linear-gradient(168deg,#00473D,var(--brand-deep) 65%,#001F19);color:#fff;padding:clamp(56px,9vw,88px) 0;margin-top:56px}
.closing-band h2{color:#fff;margin:.1em 0 .35em}
.closing-band p{color:#D9EFEB;max-width:760px}
.closing-band .fine{color:#80CBC4;font-size:.9rem}
.closing-cta{display:inline-block;background:#fff;color:var(--brand-deep);font-weight:700;text-decoration:none;padding:13px 26px;border-radius:var(--r-pill);box-shadow:var(--sh-1);margin-top:10px}
.closing-cta:hover{transform:translateY(-1px)}
.site-footer{border-top:none;margin-top:0}

/* === Pass 2 refinement (8 Dec) — focus/selection/motion, anchor offset, card motion === */
::selection{background:var(--tint-2);color:var(--brand-ink)}
:focus-visible{outline:3px solid var(--brand-ink);outline-offset:2px;border-radius:4px}
.hero :focus-visible,.closing-band :focus-visible{outline-color:#fff}
button,input,select,textarea{font:inherit}
html{scroll-padding-top:84px}
h1,h2{text-wrap:balance}
.post-card,.related-card{transition:box-shadow .18s ease,border-color .18s ease,transform .18s ease}
.post-card:hover,.related-card:hover{transform:translateY(-1px)}
.glance-item strong,table.status-table{font-variant-numeric:tabular-nums}
@media (max-width:640px){html{scroll-padding-top:132px}table.status-table th,table.status-table td{padding:8px 9px;font-size:.88rem}.glance-item{padding:12px 13px}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{transition:none!important;animation:none!important;scroll-behavior:auto!important}.post-card:hover,.related-card:hover,.save-btn:hover,.closing-cta:hover{transform:none}}
/* Accessibility (11 Dec audit): skip link + same-size card heading level */
.skip-link{position:absolute;left:-9999px;top:0;background:#111;color:#fff;padding:12px 16px;z-index:9999;border-radius:0 0 8px 0;font-weight:600}
.skip-link:focus{left:0}
.post-card h2{font-size:1.08rem;margin:.4em 0;letter-spacing:normal;line-height:inherit}
.post-card h2 a{text-decoration:none}

/* DESIGN REBUILD 16DEC — Travel Rules Wire: wire-desk identity.
   White canvas, green masthead rule, dated status board as the hero proof. */
.site-header{border-bottom:4px solid var(--accent)}
.hero{background:#fff;color:var(--ink);padding:36px 0 0}
.hero-kicker{display:none}
.hero h1{color:var(--ink);font-size:clamp(2.2rem,4.4vw,3.2rem);line-height:1.12;max-width:18ch}
.hero h1 .hl{background:none;color:var(--accent);text-decoration:underline 4px var(--accent);text-underline-offset:6px}
.hero .lede{color:#333;max-width:58ch;font-size:1.08rem}
.hero-free{font-weight:800;color:var(--accent)}
.hero-note{color:#555;max-width:58ch}
.hero input[type=search]{border:2px solid var(--ink);border-radius:10px}
.glance{border:2px solid var(--ink);border-top:6px solid var(--accent);border-radius:6px;margin-top:28px;overflow:hidden}
.glance-item strong{color:var(--accent);font-size:1.05rem}
.eyebrow{display:none}
"""

SAVED_JS = """/* Travel Rules Wire — saved articles. localStorage only, on this device.
   Stores slug + title + url + category for each saved post. No accounts. */
(function () {
  var KEY = "trw-saved-articles";
  function load() {
    try { var v = JSON.parse(localStorage.getItem(KEY) || "[]"); return Array.isArray(v) ? v : []; }
    catch (e) { return []; }
  }
  function store(list) { try { localStorage.setItem(KEY, JSON.stringify(list)); } catch (e) {} }
  function isSaved(slug) { return load().some(function (x) { return x.slug === slug; }); }
  function paint() {
    document.querySelectorAll("[data-save]").forEach(function (btn) {
      var on = isSaved(btn.getAttribute("data-slug"));
      btn.textContent = on ? "Saved \\u2713" : "Save";
      btn.setAttribute("aria-pressed", on ? "true" : "false");
      btn.classList.toggle("is-saved", on);
    });
  }
  function toggle(btn) {
    var slug = btn.getAttribute("data-slug");
    var list = load();
    if (isSaved(slug)) { list = list.filter(function (x) { return x.slug !== slug; }); }
    else {
      list.push({ slug: slug, title: btn.getAttribute("data-title") || slug,
                  url: btn.getAttribute("data-url") || ("/posts/" + slug + "/"),
                  category: btn.getAttribute("data-category") || "" });
    }
    store(list); paint(); renderSavedPage();
  }
  function esc(s) { var d = document.createElement("div"); d.textContent = s || ""; return d.innerHTML; }
  function renderSavedPage() {
    var listEl = document.getElementById("saved-list");
    if (!listEl) return;
    var empty = document.getElementById("saved-empty");
    var list = load();
    if (empty) empty.style.display = list.length ? "none" : "";
    listEl.innerHTML = list.map(function (x) {
      return '<article class="post-card"><p class="post-meta">' + esc(x.category) + '</p>' +
        '<h2><a href="' + esc(x.url) + '">' + esc(x.title) + '</a></h2>' +
        '<p><a href="' + esc(x.url) + '">Read the Wire post \\u2192</a> ' +
        '<button type="button" class="save-btn" data-save data-slug="' + esc(x.slug) + '" data-title="' + esc(x.title) +
        '" data-url="' + esc(x.url) + '" data-category="' + esc(x.category) + '" aria-pressed="true">Saved \\u2713</button></p></article>';
    }).join("");
    paint();
  }
  document.addEventListener("click", function (e) {
    var btn = e.target.closest ? e.target.closest("[data-save]") : null;
    if (btn) toggle(btn);
  });
  if (document.readyState === "loading") { document.addEventListener("DOMContentLoaded", function () { paint(); renderSavedPage(); }); }
  else { paint(); renderSavedPage(); }
})();
"""

JS = """(function(){var i=document.getElementById('wire-search'),r=document.getElementById('search-results');if(!i)return;var data=[];fetch('/search-index.json').then(function(x){return x.json()}).then(function(j){data=j});i.addEventListener('input',function(){var q=i.value.trim().toLowerCase();if(q.length<2){r.innerHTML='';return}var hits=data.filter(function(p){return (p.title+' '+p.desc+' '+p.text).toLowerCase().indexOf(q)>-1}).slice(0,6);r.innerHTML=hits.length?hits.map(function(p){return '<a href="'+p.url+'"><strong>'+p.title+'</strong><br><span>'+p.date_label+'</span></a>'}).join(''):'<p>No Wire post matches that yet.</p>'});})();
"""

LOGO_SVG = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#00695C"/><path d="M55 9 L8 27 L23 36 L27 54 L36 42 Z" fill="#ffffff"/><path d="M55 9 L23 36 L36 42 Z" fill="#4DB6AC"/></svg>\n'
FAVICON = LOGO_SVG

# --- Ads fix 16 Dec 2026 (batch B): placement postprocessor, applied
# to every generated page so rebuilds keep Native near result/FAQ,
# leaderboard below hero, 300x250 at end. See assets/js/ads.js.
def fix_ads_html(html, site):
    import re as _re
    # cache-bust loader + stylesheet so the fix reaches returning visitors
    html = _re.sub(r'ads\.js(\?v=[^"\']*)?', 'ads.js?v=adsfix16', html)
    html = _re.sub(r'style\.css(\?v=[^"\']*)?', 'style.css?v=rounded18b', html)
    if 'ad-slot' not in html:
        return html
    NATIVE = '<div class="ad-slot native-slot" data-slot="native"></div>'
    LEADER = '<div class="ad-slot leader-slot" data-slot="page-top"></div>'
    BOTTOM = '<div class="ad-slot" data-slot="page-bottom"></div>'
    if site == 'arrival-atlas':
        BOTTOM = '<div class="ad-slot wrap" data-slot="page-bottom"></div>'
        LEADER = '<div class="ad-slot wrap leader-slot" data-slot="page-top"></div>'
    if site == 'eta-atlas':
        BOTTOM = '<div class="ad-slot wrap" data-slot="page-bottom"></div>'
        LEADER = '<div class="ad-slot wrap leader-slot" data-slot="page-top"></div>'
    if site == 'citizenship-atlas':
        BOTTOM = '<div class="ad-slot bottom-slot" data-slot="page-bottom"></div>'

    def slot_div(name):
        m = _re.search(r'<div[^>]*data-slot="' + name + r'"[^>]*></div>', html)
        return m

    def section_start_before(pos):
        """Start of the <section> enclosing position pos, if it opens nearby."""
        s = html.rfind('<section', 0, pos)
        if s >= 0 and pos - s < 400 and '</section>' not in html[s:pos]:
            return s
        return pos

    def insert_at(pos, snippet):
        nonlocal html
        html = html[:pos] + snippet + '\n' + html[pos:]

    # --- DraftMint: Native (tool-bottom) was buried after Other-tools/FAQ.
    # Move it directly below the tool card (before the guide section).
    if site == 'draftmint':
        m = slot_div('tool-bottom')
        g0 = html.find('<section class="guide">')
        if m and 'native-slot' in m.group(0):
            return html  # already moved (idempotent)
        if m:
            div = m.group(0).replace('class="ad-slot"', 'class="ad-slot native-slot"')
            html = html[:m.start()] + html[m.end():]
            g = html.find('<section class="guide">')
            if g < 0:
                g = html.find('<section class="content-sec">')
            if g < 0:  # about/privacy: after the first content card
                c = html.find('<div class="card"')
                if c >= 0:
                    depth, i = 0, c
                    for mm in _re.finditer(r'<div\b|</div>', html[c:]):
                        depth += 1 if mm.group(0) == '<div' else -1
                        if depth == 0:
                            i = c + mm.end(); break
                    g = i
            if g < 0:
                g = m.start()  # keep original spot rather than drop it
            insert_at(g, div)
        # leader stacked directly on the 300: move leader mid-page
        lm = slot_div('leader'); bm = slot_div('page-bottom')
        if lm and bm and abs(lm.start() - bm.start()) < 200:
            div = lm.group(0)
            html = html[:lm.start()] + html[lm.end():]
            anchor = _re.search(r'<h2[^>]*>[^<]*(?:Other tools|Questions people ask)', html)
            if anchor:
                insert_at(section_start_before(anchor.start()), div)
            else:
                cards = [mm.start() for mm in _re.finditer(r'<div class="card"', html)]
                insert_at(cards[-1] if cards else slot_div('page-bottom').start(), div)
        return html

    # --- Wire sites: leaderboard sat above the hero (before <main>).
    # Move it below the hero / page-head, or below the article title block.
    if site in ('travel-rules-wire', 'anime-watch-order-wire'):
        m = slot_div('page-top')
        if m and m.start() < html.find('<main'):
            div = m.group(0)
            html = html[:m.start()] + html[m.end():]
            hero = _re.search(r'<section[^>]*class="[^"]*(?:hero|page-head)[^"]*"[^>]*>', html)
            if hero:
                depth, end = 0, hero.end()
                for mm in _re.finditer(r'<section\b|</section>', html[hero.start():]):
                    depth += 1 if mm.group(0) == '<section' else -1
                    if depth == 0:
                        end = hero.start() + mm.end(); break
                insert_at(end, div)
            else:
                h2 = html.find('<h2')
                if h2 >= 0:
                    insert_at(h2, div)

    # --- Convert an existing mid-page 300 slot into the Native slot where it
    # already sits next to the result/tool (no extra ad added).
    converted = False
    for mid in ('below-programmes', 'below-checker'):
        m = slot_div(mid)
        if m:
            html = html[:m.start()] + NATIVE + html[m.end():]
            converted = True

    # --- Arrival: results 300 stacked directly on page-bottom 300: drop the
    # duplicate end slot (the 300 stays at the results screen).
    if site == 'arrival-atlas':
        html = _re.sub(r'(<div[^>]*data-slot="results"[^>]*></div>)\s*<div[^>]*data-slot="page-bottom"[^>]*></div>',
                       r'\1', html)

    bottom = slot_div('page-bottom')
    native = slot_div('native')

    # --- Native placement: near result/tool, before FAQ; 300 at page end.
    if not native and not converted:
        if bottom:
            bpos = bottom.start()
            faq = _re.search(r'<h2[^>]*>[^<]*(?:[Qq]uestions|FAQ|Frequently asked)', html)
            if faq and faq.start() < bpos:
                insert_at(section_start_before(faq.start()), NATIVE)
            elif faq and faq.start() > bpos:
                # page-bottom already sits before the FAQ: Native takes that
                # spot, the 300 moves to the end (before related/footer).
                html = html[:bpos] + NATIVE + html[bottom.end():]
                anchor = _re.search(r'<h2[^>]*>[^<]*(?:Related sites|All our websites|Other countries|Other programmes|More by|More from)', html[faq.start():])
                f = html.find('<footer')
                if anchor and (f < 0 or faq.start() + anchor.start() < f):
                    insert_at(section_start_before(faq.start() + anchor.start()), BOTTOM)
                else:
                    insert_at(f if f >= 0 else len(html), BOTTOM)
            else:
                anchor = _re.search(r'<h2[^>]*>[^<]*(?:More from|More by|Related sites|All our websites|Other countries|Other programmes)', html)
                if anchor and anchor.start() < bpos:
                    insert_at(section_start_before(anchor.start()), NATIVE)
                else:
                    # mid-page section boundary if a clean one exists,
                    # else Native takes the bottom spot and the 300 goes
                    # last (before footer, after related/closing bands)
                    secs = [mm.end() for mm in _re.finditer(r'</section>', html) if mm.end() < bpos]
                    h1 = html.find('</h1>')
                    secs = [s for s in secs if s > h1 and bpos * 0.25 < s < bpos * 0.8
                            and 'ad-slot' not in html[s:s + 120]
                            and 'ad-slot' not in html[max(0, s - 200):s]]
                    arts = [mm.end() for mm in _re.finditer(r'</article>', html) if mm.end() < bpos]
                    if secs:
                        insert_at(min(secs, key=lambda s: abs(s - bpos * 0.5)), NATIVE)
                    elif len(arts) >= 6:
                        # list/grid page: Native mid-grid, 300 stays at end
                        insert_at(arts[len(arts) // 2], NATIVE)
                    else:
                        html = html[:bpos] + NATIVE + html[bottom.end():]
                        f = html.find('<footer')
                        insert_at(f if f >= 0 else len(html), BOTTOM)
        else:
            # no end slot at all: Native before related/footer, 300 last
            anchor = _re.search(r'<h2[^>]*>[^<]*(?:Related sites|All our websites)', html)
            if anchor:
                insert_at(section_start_before(anchor.start()), NATIVE)
            f = html.find('<footer')
            insert_at(f if f >= 0 else len(html), BOTTOM)

    # --- Leaderboard missing (AniMint inner pages etc.): add below hero,
    # i.e. after the first content section. Existing key, desktop only
    # (CSS hides .leader-slot / page-top on phones, loader viewport-gates).
    if not slot_div('page-top') and site != 'draftmint':
        h1 = html.find('</h1>')
        first_slot = html.find('ad-slot')
        secs = [mm.end() for mm in _re.finditer(r'</section>', html)
                if mm.end() > h1 and (first_slot < 0 or mm.end() < first_slot)]
        spot = None
        for s in secs:
            if 'ad-slot' not in html[s:s + 160]:
                spot = s; break
        if spot is not None:
            insert_at(spot, LEADER)
        else:
            # below the hero intro: before the grid / first heading
            art = html.find('<article', h1 if h1 >= 0 else 0)
            h2 = html.find('<h2', h1 if h1 >= 0 else 0)
            spot = art if art >= 0 else h2
            if spot >= 0:
                insert_at(spot, LEADER)
            elif h1 >= 0:
                insert_at(h1 + len('</h1>'), LEADER)
    return html


def write(path, content):
    if isinstance(content, str) and ('ad-slot' in content or 'ads.js' in content):
        content = fix_ads_html(content, 'travel-rules-wire')
    full=os.path.join(ROOT,path); os.makedirs(os.path.dirname(full),exist_ok=True)
    open(full,"w",encoding="utf-8").write(content); return path

STATUS_ROWS = [
 # system, where, status, fee, official url, official label, checked
 ("ETIAS", "European Union — 30 countries", "Announced — no start date", "€20 when it opens; nothing is payable now", "https://travel-europe.europa.eu/etias_en", "travel-europe.europa.eu — Official ETIAS portal (EU)", "20 Dec 2026"),
 ("EES (Entry/Exit System)", "Schengen external borders", "Live — fully operational 10 Apr 2026", "Free — no application; registered at the border", "https://travel-europe.europa.eu/ees_en", "travel-europe.europa.eu — Official EES pages (EU)", "5 Dec 2026"),
 ("UK ETA", "United Kingdom", "Live — strictly enforced since 25 Feb 2026", "£20", "https://www.gov.uk/guidance/apply-for-an-electronic-travel-authorisation-eta", "GOV.UK — Apply for an ETA", "20 Dec 2026"),
 ("ESTA", "United States", "Live", "$40.62 (a refusal costs the $10.62 processing part)", "https://esta.cbp.dhs.gov", "esta.cbp.dhs.gov — Official ESTA site (CBP)", "20 Dec 2026"),
 ("K-ETA", "South Korea", "Live — 22 countries/regions exempt until 31 Dec 2027", "₩10,000 for travellers who still need one", "https://www.k-eta.go.kr", "k-eta.go.kr — Official K-ETA site (Korea Immigration Service)", "4 Dec 2026"),
 ("Canada eTA", "Canada", "Live", "CA$7", "https://www.canada.ca/en/immigration-refugees-citizenship/services/visit-canada/eta.html", "Canada.ca — Electronic travel authorization (Government of Canada)", "20 Dec 2026"),
 ("Australia ETA (subclass 601)", "Australia", "Live — app only", "AUD 20 app service charge; no visa application charge", "https://immi.homeaffairs.gov.au/visas/getting-a-visa/visa-listing/electronic-travel-authority-601", "Home Affairs — Electronic Travel Authority (subclass 601)", "5 Dec 2026"),
 ("NZeTA + IVL", "New Zealand", "Live", "NZ$17 (app) or NZ$23 (web) + NZ$100 IVL = NZ$117 / NZ$123 total", "https://nzeta.immigration.govt.nz/", "Immigration New Zealand — official NZeTA site", "5 Dec 2026"),
 ("ETA-IL", "Israel", "Live — mandatory since 1 Jan 2025", "₪25", "https://israel-entry.piba.gov.il/", "israel-entry.piba.gov.il — Official ETA-IL portal (PIBA)", "5 Dec 2026"),
 ("TDAC", "Thailand — arrival form", "Live — since 1 May 2025", "Free — file within 3 days before arrival", "https://tdac.immigration.go.th", "tdac.immigration.go.th — Official TDAC (Thai Immigration Bureau)", "20 Dec 2026"),
 ("MDAC", "Malaysia — arrival form", "Live", "Free — file within 3 days before arrival", "https://imigresen-online.imi.gov.my/mdac/main", "Immigration Department of Malaysia — MDAC registration", "5 Dec 2026"),
 ("SG Arrival Card (SGAC)", "Singapore — arrival form", "Live", "Free — file within 3 days before arrival, arrival day included", "https://www.ica.gov.sg/enter-transit-depart/entering-singapore/sg-arrival-card", "ICA — SG Arrival Card (Singapore)", "5 Dec 2026"),
 ("India e-Arrival Card", "India — arrival form", "Live — paper card abolished 1 Apr 2026", "Free — file within 72 hours before arrival", "https://indianvisaonline.gov.in/earrival", "Indian Visa Online — e-Arrival Card", "5 Dec 2026"),
 ("All Indonesia", "Indonesia — arrival form", "Live — mandatory at all entry points since 1 Oct 2025", "Free — file within 3 days before arrival", "https://allindonesia.imigrasi.go.id", "All Indonesia — official arrival declaration (Imigrasi)", "5 Dec 2026"),
 ("Vietnam Pre-Arrival Information (PAI)", "Vietnam — arrival form", "Pilot — optional, at five international airports", "Free — file within 3 days before arrival", "https://prearrival.immigration.gov.vn", "prearrival.immigration.gov.vn — Immigration Department, Ministry of Public Security", "5 Dec 2026"),
 ("Laos LDIF", "Laos — arrival form", "Pilot — four checkpoints since 1 Sep 2025", "Free — file within 3 days before arrival and departure", "https://immigration.gov.la", "immigration.gov.la — Lao Department of Immigration (LDIF)", "5 Dec 2026"),
]

FAQS = [
 ("Can I apply for ETIAS today?", "No. ETIAS is not in operation, no applications are being collected, and the EU has set no start date. It will announce the date several months in advance. Any site selling an ETIAS today is not the EU."),
 ("Which travel authorisations are open for applications now?", "The UK ETA (£20), the US ESTA ($40.62), Canada's eTA (CA$7), Australia's ETA (AUD 20 app service charge), New Zealand's NZeTA (NZ$17 in the app or NZ$23 online, plus the NZ$100 IVL for most visitors), Israel's ETA-IL (₪25) and South Korea's K-ETA (₩10,000, unless your country is on the exemption list that runs to 31 December 2027)."),
 ("How much does the UK ETA cost?", "£20 per person, paid on GOV.UK or in the official UK ETA app. It has cost £20 since 8 April 2026, it is not refundable, and it lasts two years or until the passport it is linked to expires."),
 ("What is the real total cost of an NZeTA?", "NZ$117 through the official app or NZ$123 on the Immigration New Zealand website. That is the NZeTA fee (NZ$17 or NZ$23) plus the International Visitor Conservation and Tourism Levy of NZ$100, charged in the same transaction."),
 ("Which digital arrival forms are free?", "All of the ones on our status board: Thailand's TDAC, Malaysia's MDAC, Singapore's SG Arrival Card, India's e-Arrival Card, Indonesia's All Indonesia form, Vietnam's pilot Pre-Arrival Information form and Laos's LDIF are all free on their official sites. A site charging for any of them is not the government."),
 ("When should I file a digital arrival form?", "Most open only three days — 72 hours — before arrival, including TDAC, MDAC, the SG Arrival Card, India's e-Arrival Card, All Indonesia, Vietnam's PAI and Laos's LDIF. Filing earlier is not possible; filing on the official site inside the window is the whole task."),
]

def faq_schema():
    data={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQS]}
    return f'<script type="application/ld+json">{json.dumps(data)}</script>\n'

def page_status_board():
    title="Travel Authorization Status Board — Fees & Official Sites, Checked 20 Dec 2026"
    desc="Every major travel authorization and arrival form in one table: status, official fee, the one official site, and a last-checked date per row. ETIAS, UK ETA, ESTA and more."
    rows=""
    for name,where,status,fee,url,label,checked in STATUS_ROWS:
        rows+=(f'<tr><th scope="row">{esc(name)}<br><span class="muted">{esc(where)}</span></th>'
               f'<td>{esc(status)}</td><td>{esc(fee)}</td>'
               f'<td><a href="{url}" target="_blank" rel="noopener">{esc(label)}</a></td>'
               f'<td>{esc(checked)}</td></tr>')
    faq_html="".join(f'<div class="faq-item"><h3>{esc(q)}</h3><p>{esc(a)}</p></div>' for q,a in FAQS)
    body=f"""{header("/status-board/")}
<main id="main" tabindex="-1"><section class="wrap page-head"><h1>Status board: every system, one table</h1>
<p class="lede">Every travel authorization and digital arrival form the Wire desk tracks, on one page: what it is, whether it is live, the official fee, the one official site, and the date we last checked it against that site. If a figure here ever disagrees with the official site, the official site wins — tell us and we will log the change.</p>
<p class="post-meta">Five systems re-checked on 20 December 2026 (ETIAS, UK ETA, ESTA, Canada eTA, TDAC) · Every row carries its own last-checked date — rows not re-opened keep their 4–5 December 2026 date</p></section>
<section class="wrap"><div class="table-scroll"><table class="status-table">
<thead><tr><th scope="col">System</th><th scope="col">Status</th><th scope="col">Official fee</th><th scope="col">Official site — the only link you need</th><th scope="col">Last checked</th></tr></thead>
<tbody>{rows}</tbody></table></div>
<p class="src">Fees are the official government charges only. Commercial sites add their own margins on top of the same applications — and charge for arrival forms that are free. Statuses: <strong>Live</strong> = in force now · <strong>Announced — no start date</strong> = legislated but not open · <strong>Pilot</strong> = running at limited checkpoints or on a voluntary basis · <strong>Exempt until</strong> = the system exists but a named list of countries is currently excused from it.</p>
<h2>What this board does not do</h2>
<p>It does not tell you whether <em>your</em> passport needs a given authorisation — that depends on your nationality and your trip. For that check, use <a href="https://eta-atlas.pages.dev">ETA Atlas</a> for authorisations and <a href="https://arrival-atlas.pages.dev">Arrival Atlas</a> for arrival forms and their filing windows. This board is the change-log layer above both: the dated, sourced record of what each system costs and whether it is live.</p>
<h2>Frequently asked questions</h2>
{faq_html}
</section></main>
{footer()}"""
    return head(title,desc,"/status-board/",faq_schema())+body


def main():
    urls=[]
    def emit(path,content,url): write(path,content); urls.append(url)
    emit("index.html",page_home(),"/")
    emit("status-board/index.html",page_status_board(),"/status-board/")
    for p in POSTS: emit(f'posts/{p["slug"]}/index.html',page_post(p),f'/posts/{p["slug"]}/')
    for slug in CATEGORIES: emit(f'category/{slug}/index.html',page_category(slug),f'/category/{slug}/')
    emit("saved/index.html",page_saved(),"/saved/")
    emit("about/index.html",page_about(),"/about/")
    emit("privacy/index.html",page_privacy(),"/privacy/")
    write("404.html",page_404())
    write("assets/css/style.css?v=rounded18b",CSS)
    write("assets/js/search.js",JS)
    write("assets/js/saved.js",SAVED_JS)
    write("favicon.svg",FAVICON)
    write("logo.svg",LOGO_SVG)
    idx=[{"title":p["title"],"desc":p["desc"],"url":f'/posts/{p["slug"]}/',"date_label":p["date_label"],"text":" ".join(t for _,t in p["body"])} for p in POSTS]
    write("search-index.json",json.dumps(idx,ensure_ascii=False,indent=1))
    changed20={"/","/status-board/","/etias-vs-esta-vs-uk-eta-vs-canada-eta/"}|{f"/posts/{x}/" for x in RECHECKED_20DEC}
    allurls=[u for u in urls if u != "/saved/"]+["/etias-vs-esta-vs-uk-eta-vs-canada-eta/"]
    items="".join(f'  <url><loc>{BASE}{u}</loc><lastmod>{"2026-12-20" if u in changed20 else "2026-12-11"}</lastmod></url>\n' for u in allurls)
    write("sitemap.xml",'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+items+"</urlset>\n")
    write("robots.txt",f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n")
    write("_headers","/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n")
    write(INDEXNOW_KEY+".txt",INDEXNOW_KEY)
    print(f"Built {len(urls)} pages + 404, {len(POSTS)} posts")

if __name__=="__main__": main()
