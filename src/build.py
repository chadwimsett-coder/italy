import json, html

M = "https://www.google.com/maps/search/?api=1&query="
def mp(q): return M + q.replace(" ", "+").replace(",", "%2C")
def a(text, url): return f'<a href="{html.escape(url)}" target="_blank" rel="noopener">{text}</a>'

BOOK = '<span class="tag book">Book ahead</span>'
LOCAL = '<span class="tag local">Lesser known</span>'
def G(t="Guess"): return f'<span class="tag guess">{t}</span>'
MUST = '<span class="tag must">Must have</span>'

# weather (typical mid March averages, °F/°C)
W = {
 "venice":  ("Venice", "55°F / 13°C", "41°F / 5°C", "about 1 day in 4", "6:10 PM", "Damp and breezy on the water"),
 "bologna": ("Bologna", "59°F / 15°C", "40°F / 4°C", "about 1 day in 4", "6:15 PM", "Porticoes keep you dry"),
 "florence":("Florence", "60°F / 16°C", "41°F / 5°C", "about 1 day in 3", "6:15 PM", "Sunny afternoons, chilly evenings"),
 "tuscany": ("Montecatini, Lucca, Pisa", "60°F / 16°C", "41°F / 5°C", "about 1 day in 3", "6:15 PM", "Warm water, cool air: bring a cover up"),
 "orvieto": ("Orvieto", "57°F / 14°C", "39°F / 4°C", "about 1 day in 3", "6:15 PM", "Windy on the hilltop"),
 "rome":    ("Rome", "62°F / 17°C", "45°F / 7°C", "about 1 day in 3", "6:20 PM", "The warmest stop, light jacket weather"),
 "milan":   ("Milan", "57°F / 14°C", "38°F / 3°C", "about 1 day in 5", "6:20 PM", "Cool morning at the airport"),
}

# item: (time, html, photo_key or None, is_train)
DAYS_SHARED_START = [
 dict(legs="Malpensa → Milan → Venice", date="Tue · Mar 16", title="Land at 6:45, lunch on the Grand Canal", w="venice", hero="venice-grand-canal", items=[
  ("~8:30", "After passport control, Malpensa Express to Milano Centrale (about 50 min), then Frecciarossa or Italo at ~10:05 to Venezia Santa Lucia, arriving ~12:15. " + G(), None, True),
  ("12:30", "Buy a 24 hour vaporetto pass and ride " + a("<b>line 1</b>", "https://actv.avmspa.it/en") + " down the whole Grand Canal, the cheapest Grand Canal tour there is. Drop bags at the hotel.", "venice-grand-canal", False),
  ("Lunch", LOCAL + " Cicchetti (Venetian small plates) standing at a bacaro near the Rialto. " + a("<b>Cantina Do Mori</b>", mp("Cantina Do Mori, Venice")) + " has poured wine since 1462.", "venice-do-mori", False),
  ("~3:00 PM", BOOK + " " + a("<b>St. Mark's Basilica</b>", "https://www.basilicasanmarco.it/") + " and its gold mosaics, then " + a("<b>Piazza San Marco</b>", mp("Piazza San Marco, Venice")) + ".", "venice-san-marco", False),
  ("Then", LOCAL + " " + a("<b>Scala Contarini del Bovolo</b>", mp("Scala Contarini del Bovolo, Venice")) + ", a spiral staircase tower hidden in a courtyard.", "venice-bovolo", False),
  ("", LOCAL + " " + a("<b>Libreria Acqua Alta</b>", mp("Libreria Acqua Alta, Venice")) + ", books stacked in bathtubs and a gondola. Cross the canal on a " + a("<b>traghetto</b>", mp("Traghetto Santa Sofia, Venice")) + " for about €2. " + G(), "venice-acqua-alta", False),
  ("~6:10 PM", "Sunset from the " + a("<b>Accademia bridge</b>", mp("Ponte dell'Accademia, Venice")) + ", looking down the canal to the Salute church.", "venice-accademia", False),
  ("Evening", "Dinner in " + a("<b>Cannaregio</b>", mp("Fondamenta della Misericordia, Venice")) + " along Fondamenta della Misericordia, then a quiet walk back through San Marco.", "venice-misericordia", False),
 ], sleep="Venice (picks below)"),
]

A_MID = [
 dict(legs="Venice → Bologna → Florence", date="Wed · Mar 17", title="Doge's secrets, then Bologna on the way to Florence", w="bologna", hero="bologna-maggiore", items=[
  ("7:30", LOCAL + " " + a("<b>Rialto Market</b>", mp("Mercato di Rialto, Venice")) + " with the fish stalls in full swing, and an espresso at the counter.", "venice-rialto-market", False),
  ("10:00", BOOK + " " + a("<b>Doge's Palace Secret Itineraries</b>", "https://palazzoducale.visitmuve.it/en/layout-and-collections/special-itineraries/") + ": hidden offices, Casanova's cell and the " + a("<b>Bridge of Sighs</b>", mp("Ponte dei Sospiri, Venice")) + ".", "venice-sighs", False),
  ("~1:30 PM", "Frecciarossa Venice to Bologna, from 1h21. Leave bags at the station's left luggage. " + G(), None, True),
  ("Afternoon", a("<b>Piazza Maggiore</b>", mp("Piazza Maggiore, Bologna")) + ", " + a("<b>San Petronio</b>", mp("Basilica di San Petronio, Bologna")) + " and the food stalls of the " + a("<b>Quadrilatero</b>", mp("Quadrilatero, Bologna")) + ".", "bologna-maggiore", False),
  ("", "The leaning " + a("<b>Two Towers</b>", mp("Due Torri, Bologna")) + " from outside (closed for restoration). " + LOCAL + " The whispering corners of the " + a("<b>Voltone del Podestà</b>", mp("Voltone del Podestà, Bologna")) + ".", "bologna-towers", False),
  ("", LOCAL + " The anatomical theatre in the " + a("<b>Archiginnasio</b>", "https://www.archiginnasio.it/") + ".", "bologna-archiginnasio", False),
  ("", LOCAL + " The little " + a("<b>window on Via Piella</b>", mp("Finestrella di Via Piella, Bologna")) + " over a hidden canal. Dinner: tortellini in brodo or tagliatelle al ragù.", "bologna-piella", False),
  ("~8:00 PM", "Frecciarossa Bologna to Florence, about 40 min.", None, True),
 ], sleep="Florence, Artè Boutique Hotel (booked), night 1 of 3"),
 dict(date="Thu · Mar 18", title="David, the dome, the Uffizi, and chant at sunset", w="florence", hero="florence-duomo", items=[
  ("8:15", BOOK + " " + MUST + " " + a("<b>Accademia</b>", "https://www.galleriaaccademiafirenze.it/en/") + " for Michelangelo's David, before the tour groups.", "florence-accademia", False),
  ("~10:00", BOOK + " " + MUST + " " + a("<b>Brunelleschi's dome</b>", "https://duomo.firenze.it/en/") + " climb, 463 steps.", "florence-duomo", False),
  ("Lunch", a("<b>Mercato Centrale</b>", mp("Mercato Centrale, Florence")) + " food hall, plus frittelle di San Giuseppe from a bakery (it's St. Joseph's week).", "florence-mercato", False),
  ("1:30 PM", BOOK + " " + MUST + " " + a("<b>Uffizi</b>", "https://www.uffizi.it/en") + ": Botticelli, Leonardo, Caravaggio. " + LOCAL + " Add the Vasari Corridor if you can get a slot.", "florence-uffizi", False),
  ("4:30 PM", a("<b>Piazza della Signoria</b>", mp("Piazza della Signoria, Florence")) + " and across the " + a("<b>Ponte Vecchio</b>", mp("Ponte Vecchio, Florence")) + ".", "florence-ponte-vecchio", False),
  ("~6:00 PM", a("<b>Piazzale Michelangelo</b>", mp("Piazzale Michelangelo, Florence")) + " for sunset, about 6:15 PM.", "florence-michelangelo", False),
  ("6:30 PM", LOCAL + " Vespers in Gregorian chant at " + a("<b>San Miniato al Monte</b>", mp("San Miniato al Monte, Florence")) + ". Free. " + G("Check time") + " Then dinner in San Niccolò and the " + a("<b>Babae wine window</b>", mp("Babae, Via Santo Spirito 21r, Florence")) + ".", "florence-san-miniato", False),
 ], sleep="Florence, night 2 of 3"),
 dict(legs="Florence → Montecatini → Lucca → Pisa → Florence", date="Fri · Mar 19", title="Grotta Giusti spa, Lucca and Pisa by train", w="tuscany", hero="lucca-anfiteatro", items=[
  ("~7:45", "Regional train to Montecatini Terme, about 50 min, then a taxi of about 15 min to Monsummano Terme. " + G(), None, True),
  ("9:00", BOOK + " " + MUST + " " + a("<b>Grotta Giusti thermal grotto</b>", "https://terme.grottagiustispa.com/en/offers/thermal-steam-bath-in-the-natural-grotto/") + ": a natural thermal cave with chambers called Paradise, Purgatory and Hell. 50 min steam bath, €50 per person, reservation only (terme@grottagiustispa.com, +39 0572 9077992). Over 12 only. Swim caps required.", None, False),
  ("~10:30", "Taxi back to Montecatini, then the regional train to Lucca, about 30 min. " + G(), None, True),
  ("11:15", a("<b>Piazza dell'Anfiteatro</b>", mp("Piazza dell'Anfiteatro, Lucca")) + ", built inside a Roman arena. Tordelli lucchesi, then buccellato from " + a("<b>Taddeucci</b>", mp("Taddeucci, Piazza San Michele, Lucca")) + ".", "lucca-anfiteatro", False),
  ("1:00 PM", a("<b>Bike the walls of Lucca</b>", mp("Mura di Lucca")) + " (4 km loop), then climb the " + a("<b>Guinigi Tower</b>", mp("Torre Guinigi, Lucca")) + " with oak trees on its roof.", "lucca-guinigi", False),
  ("~4:30 PM", BOOK + " " + MUST + " " + a("<b>Leaning Tower climb</b>", "https://www.opapisa.it/en/") + ", 251 steps, plus the Cathedral and Baptistery. Try cecina. " + G("Check March closing time"), "pisa-tower", False),
  ("~6:30 PM", "Pisa to Florence, from 46 min. Bistecca dinner and an affogato at " + a("<b>Vivoli</b>", mp("Vivoli gelateria, Florence")) + ".", None, True),
 ], sleep="Florence, night 3 of 3"),
 dict(legs="Florence → Orvieto → Rome", date="Sat · Mar 20", title="Orvieto on the way to Rome, Trevi by night", w="orvieto", hero="orvieto-duomo", items=[
  ("Early", LOCAL + " " + a("<b>Santa Maria Novella pharmacy</b>", "https://www.smnovella.com/") + ", a monks' pharmacy running since 1612, by the station. " + G("Check opening time"), "florence-pharmacy", False),
  ("~9:30", "Regional or Intercity train to Orvieto, about 2 hours. Funicular up to the hilltop town; store bags first. " + G("Check luggage options"), None, True),
  ("Midday", a("<b>Orvieto Cathedral</b>", mp("Duomo di Orvieto")) + " and Signorelli's Last Judgment frescoes.", "orvieto-duomo", False),
  ("Afternoon", LOCAL + " The " + a("<b>Orvieto Underground</b>", mp("Orvieto Underground")) + " Etruscan caves and " + a("<b>St. Patrick's Well</b>", mp("Pozzo di San Patrizio, Orvieto")) + ", whose two spiral staircases never meet.", "orvieto-well", False),
  ("~4:30 PM", "Train to Roma Termini, about 1h15.", None, True),
  ("~9:00 PM", "Rome night walk: " + a("<b>Campo de' Fiori</b>", mp("Campo de' Fiori, Rome")) + " → " + a("<b>Piazza Navona</b>", mp("Piazza Navona, Rome")) + " → " + a("<b>Pantheon</b>", mp("Pantheon, Rome")) + " → gelato at " + a("<b>Giolitti</b>", mp("Giolitti, Rome")) + ".", "rome-navona", False),
  ("", MUST + " → " + a("<b>Trevi Fountain</b>", mp("Trevi Fountain, Rome")) + " after 10 PM, when it's quieter → " + a("<b>Spanish Steps</b>", mp("Spanish Steps, Rome")) + ".", "rome-trevi", False),
 ], sleep="Rome, night 1 of 2"),
 dict(date="Sun · Mar 21", title="Ancient Rome, beneath Trevi, and the Borghese", w="rome", hero="rome-colosseum", items=[
  ("9:00", BOOK + " " + MUST + " " + a("<b>Colosseum, Roman Forum and Palatine Hill</b>", "https://colosseo.it/en/") + " on one ticket.", "rome-colosseum", False),
  ("", "Walk the Forum toward the Capitoline for the classic view.", "rome-forum", False),
  ("12:15", LOCAL + " " + a("<b>San Clemente</b>", mp("Basilica di San Clemente, Rome")) + ", a church on a church on a Roman house, 5 min from the Colosseum. " + G("Check Sunday hours") + " Quick lunch in " + a("<b>Monti</b>", mp("Rione Monti, Rome")) + ".", "rome-san-clemente", False),
  ("2:15 PM", MUST + " " + a("<b>Vicus Caprarius, the City of Water</b>", "https://www.vicuscaprarius.com/en") + ": ruins of a Roman house and the aqueduct cistern 9 m under the Trevi district, steps from the fountain. Open Tue to Sun 11 to 5, closed Mondays. Book by WhatsApp or phone +39 339 7786192. Then see the fountain by day.", "rome-trevi", False),
  ("4:00 PM", BOOK + " " + MUST + " " + a("<b>Galleria Borghese</b>", "https://galleriaborghese.cultura.gov.it/en/") + ", for Bernini and six Caravaggios. Taxi about 10 min from Trevi.", "rome-borghese", False),
  ("Evening", "Dinner in " + a("<b>Trastevere</b>", mp("Trastevere, Rome")) + ".", "rome-trastevere", False),
 ], sleep="Rome, night 2 of 2"),
]

B_MID = [
 dict(date="Wed · Mar 17", title="Doge's secrets, then straight to Florence", w="florence", hero="florence-ponte-vecchio", items=[
  ("7:30", LOCAL + " " + a("<b>Rialto Market</b>", mp("Mercato di Rialto, Venice")) + " and an espresso at the counter.", "venice-rialto-market", False),
  ("10:00", BOOK + " " + a("<b>Doge's Palace Secret Itineraries</b>", "https://palazzoducale.visitmuve.it/en/layout-and-collections/special-itineraries/") + " and the " + a("<b>Bridge of Sighs</b>", mp("Ponte dei Sospiri, Venice")) + ".", "venice-sighs", False),
  ("~1:00 PM", "Direct Frecciarossa Venice to Florence, from 1h59. Check in by ~3:30. No Bologna stop.", None, True),
  ("4:00 PM", BOOK + " " + MUST + " " + a("<b>Uffizi</b>", "https://www.uffizi.it/en") + " in the late afternoon light. " + G("Check closing time"), "florence-uffizi", False),
  ("~6:00 PM", "Across the " + a("<b>Ponte Vecchio</b>", mp("Ponte Vecchio, Florence")) + " at dusk, then dinner in Santo Spirito and the " + a("<b>Babae wine window</b>", mp("Babae, Via Santo Spirito 21r, Florence")) + ".", "florence-ponte-vecchio", False),
 ], sleep="Florence, Artè Boutique Hotel (booked), night 1 of 3"),
 dict(date="Thu · Mar 18", title="David, the dome, and sunset over Florence", w="florence", hero="florence-duomo", items=[
  ("8:15", BOOK + " " + MUST + " " + a("<b>Accademia</b>", "https://www.galleriaaccademiafirenze.it/en/") + " for David.", "florence-accademia", False),
  ("~10:00", BOOK + " " + MUST + " " + a("<b>Brunelleschi's dome</b>", "https://duomo.firenze.it/en/") + " climb, then the Baptistery and bell tower on the same pass.", "florence-duomo", False),
  ("Lunch", a("<b>Mercato Centrale</b>", mp("Mercato Centrale, Florence")) + " and frittelle di San Giuseppe.", "florence-mercato", False),
  ("2:00 PM", a("<b>Medici Chapels</b>", "https://www.bargellomusei.it/") + " or the " + a("<b>Bargello</b>", "https://www.bargellomusei.it/") + ", then " + a("<b>Santa Croce</b>", mp("Basilica di Santa Croce, Florence")) + " and gelato at " + a("<b>Gelateria dei Neri</b>", mp("Gelateria dei Neri, Florence")) + ".", None, False),
  ("~6:00 PM", a("<b>Piazzale Michelangelo</b>", mp("Piazzale Michelangelo, Florence")) + " sunset.", "florence-michelangelo", False),
  ("6:30 PM", LOCAL + " Vespers at " + a("<b>San Miniato al Monte</b>", mp("San Miniato al Monte, Florence")) + ". " + G("Check time"), "florence-san-miniato", False),
 ], sleep="Florence, night 2 of 3"),
 dict(date="Fri · Mar 19", title="Thermal spa day around Florence", w="tuscany", hero="lucca-guinigi", items=[
  ("~8:00", "Regional train to Montecatini Terme, about 50 min, taxi about 15 min to Monsummano Terme. " + G(), None, True),
  ("9:00", BOOK + " " + MUST + " " + a("<b>Grotta Giusti thermal grotto</b>", "https://terme.grottagiustispa.com/en/offers/thermal-steam-bath-in-the-natural-grotto/") + " steam bath (50 min, €50 per person, over 12 only, swim caps required).", None, False),
  ("10:30", "Stay on at Grotta Giusti for its big thermal pool with waterfall and whirlpools, then lunch at the resort. Ask about a day spa package when you book. " + G("Check price"), None, False),
  ("2:30 PM", "Taxi to Montecatini Terme. Walk the park of the " + a("<b>Terme Tettuccio</b>", mp("Terme Tettuccio, Montecatini Terme")) + ", the grand old drinking spa (day pass about €15). " + G("Check March hours") + " Ride the funicular up to Montecatini Alto for the view.", None, False),
  ("~6:00 PM", "Train back to Florence. Easy dinner and an affogato at " + a("<b>Vivoli</b>", mp("Vivoli gelateria, Florence")) + ". Optional: a short Lucca stop on the way back (30 min by train) for " + a("<b>Piazza dell'Anfiteatro</b>", mp("Piazza dell'Anfiteatro, Lucca")) + ".", "lucca-anfiteatro", True),
 ], sleep="Florence, night 3 of 3"),
 dict(date="Sat · Mar 20", title="Fast train to Rome, a whole extra afternoon", w="rome", hero="rome-pantheon", items=[
  ("~9:00", "Direct Frecciarossa Florence to Roma Termini, about 1h35. Drop bags by ~11:00. " + G(), None, True),
  ("11:30", MUST + " " + a("<b>Pantheon</b>", mp("Pantheon, Rome")) + ", then " + a("<b>Piazza Navona</b>", mp("Piazza Navona, Rome")) + ". Lunch nearby.", "rome-pantheon", False),
  ("1:30 PM", MUST + " " + a("<b>Trevi Fountain</b>", mp("Trevi Fountain, Rome")) + " and right next to it " + a("<b>Vicus Caprarius, the City of Water</b>", "https://www.vicuscaprarius.com/en") + ", the Roman ruins beneath it (open Tue to Sun 11 to 5; book +39 339 7786192).", "rome-trevi", False),
  ("4:00 PM", BOOK + " " + MUST + " " + a("<b>Galleria Borghese</b>", "https://galleriaborghese.cultura.gov.it/en/") + ".", "rome-borghese", False),
  ("~9:00 PM", "Night walk: Campo de' Fiori → Navona → Giolitti → " + a("<b>Temple of Hadrian</b>", mp("Tempio di Adriano, Piazza di Pietra, Rome")) + " → Trevi again after 10 PM → " + a("<b>Spanish Steps</b>", mp("Spanish Steps, Rome")) + ".", "rome-navona", False),
 ], sleep="Rome, night 1 of 2"),
 dict(date="Sun · Mar 21", title="Ancient Rome at an easy pace", w="rome", hero="rome-colosseum", items=[
  ("9:00", BOOK + " " + MUST + " " + a("<b>Colosseum, Roman Forum and Palatine Hill</b>", "https://colosseo.it/en/") + ".", "rome-colosseum", False),
  ("", "The Forum and the view from the Capitoline.", "rome-forum", False),
  ("1:00 PM", "Lunch in " + a("<b>Monti</b>", mp("Rione Monti, Rome")) + ", then " + LOCAL + " " + a("<b>San Clemente</b>", mp("Basilica di San Clemente, Rome")) + ", all three levels. " + G("Check Sunday hours"), "rome-san-clemente", False),
  ("4:30 PM", LOCAL + " The " + a("<b>Aventine Keyhole</b>", mp("Buco della Serratura, Aventine, Rome")) + " and the Orange Garden view at sunset.", "rome-aventine", False),
  ("Evening", "Dinner in " + a("<b>Trastevere</b>", mp("Trastevere, Rome")) + ".", "rome-trastevere", False),
 ], sleep="Rome, night 2 of 2"),
]

DAYS_SHARED_END = [
 dict(legs="Rome → Milan → Malpensa", date="Mon · Mar 22", title="Vatican, then north to the airport", w="rome", hero="rome-st-peters", items=[
  ("8:00", BOOK + " " + MUST + " " + a("<b>Vatican Museums and Sistine Chapel</b>", "https://www.museivaticani.va/") + ". Book the earliest slot.", "rome-vatican", False),
  ("11:30", MUST + " " + a("<b>St. Peter's Basilica</b>", "https://www.basilicasanpietro.va/en/") + " (free, security line), dome climb if your legs allow.", "rome-st-peters", False),
  ("~2:30 PM", "Frecciarossa Roma Termini to Milano Centrale, about 3h10, then the Malpensa Express, about 50 min.", None, True),
 ], sleep="Sheraton Milan Malpensa, connected to Terminal 1"),
 dict(date="Tue · Mar 23", title="Fly home", w="milan", hero="malpensa", items=[
  ("~8:30", "Walk from the hotel to the terminal. Check which terminal your airline uses.", "malpensa", False),
  ("12:00", "Flight home.", None, False),
 ], sleep=None),
]

CAP = {
 "venice-grand-canal":"Rialto Bridge on the Grand Canal","venice-do-mori":"A Venetian bacaro","venice-san-marco":"St. Mark's Basilica doorway","venice-bovolo":"Scala Contarini del Bovolo","venice-acqua-alta":"Libreria Acqua Alta","venice-accademia":"The Salute from the Accademia bridge","venice-misericordia":"Fondamenta della Misericordia","venice-rialto-market":"Rialto fish market hall","venice-sighs":"Bridge of Sighs",
 "bologna-maggiore":"Piazza Maggiore","bologna-towers":"The Two Towers","bologna-archiginnasio":"Archiginnasio anatomical theatre","bologna-piella":"The window on Via Piella",
 "florence-accademia":"Accademia courtyard","florence-duomo":"Brunelleschi's dome","florence-mercato":"Mercato Centrale","florence-uffizi":"Uffizi courtyard","florence-ponte-vecchio":"Ponte Vecchio at dusk","florence-michelangelo":"Florence from Piazzale Michelangelo","florence-san-miniato":"View from San Miniato","florence-pharmacy":"Santa Maria Novella pharmacy",
 "lucca-anfiteatro":"Piazza dell'Anfiteatro, Lucca","lucca-guinigi":"Guinigi Tower, Lucca","pisa-tower":"Field of Miracles, Pisa","orvieto-duomo":"Orvieto Cathedral","orvieto-well":"St. Patrick's Well",
 "rome-navona":"Piazza Navona","rome-pantheon":"Pantheon","rome-trevi":"Trevi Fountain","rome-colosseum":"Colosseum","rome-forum":"Roman Forum","rome-san-clemente":"San Clemente","rome-borghese":"Galleria Borghese","rome-trastevere":"Trastevere lane","rome-aventine":"Rome from the Orange Garden","rome-vatican":"Vatican Museums staircase","rome-st-peters":"St. Peter's Basilica","malpensa":"Malpensa Terminal 1",
}

def wx(k):
    c, hi, lo, rain, sun, note = W[k]
    return f'<div class="wx"><b>{c} in mid March</b><span>High {hi}</span><span>Low {lo}</span><span>Rain {rain}</span><span>Sunset {sun}</span><em>{note}</em></div>'

SVG = '<svg class="ti" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 2c-4 0-8 .5-8 4v9.5A3.5 3.5 0 0 0 7.5 19L6 20.5v.5h2l2-2h4l2 2h2v-.5L16.5 19a3.5 3.5 0 0 0 3.5-3.5V6c0-3.5-4-4-8-4zM7.5 17a1.5 1.5 0 1 1 0-3 1.5 1.5 0 0 1 0 3zm3.5-7H6V6h5v4zm2 0V6h5v4h-5zm3.5 7a1.5 1.5 0 1 1 0-3 1.5 1.5 0 0 1 0 3z"/></svg>'
def day(d, cls=""):
    hero = d["hero"]
    lis = []
    for t, body, ph, tr in d["items"]:
        img = f'<img src="img/{ph}.jpg" alt="{html.escape(CAP[ph])}" loading="lazy">' if ph and ph != hero else ""
        tcell = f'<span class="tl">{SVG}Train</span>{t}' if tr else t
        lis.append(f'<li class="{"train" if tr else ""}{" hasimg" if img else ""}"><span class="t">{tcell}</span><span class="b">{body}</span>{img}</li>')
    sleep = f'<p class="sleep">Sleep: {d["sleep"]}</p>' if d["sleep"] else ""
    return f'''<article class="day {cls}">
<figure class="hero"><img src="img/{hero}.jpg" alt="{html.escape(CAP[hero])}" loading="lazy"><figcaption>{CAP[hero]}</figcaption></figure>
<div class="dbody"><div class="dayhead"><span class="date">{d["date"]}</span><h3>{d["title"]}</h3>{('<p class="trainday">'+SVG+'<b>Train day</b> '+d["legs"]+'</p>') if d.get("legs") else ''}</div>
{wx(d["w"])}
<ul class="plan">{"".join(lis)}</ul>{sleep}</div></article>'''

days_html = "".join(day(d) for d in DAYS_SHARED_START) + \
    "".join(day(d) for d in A_MID) + \
    "".join(day(d) for d in DAYS_SHARED_END)

cred = json.load(open("credits.json"))
used = sorted(set(CAP))
credits_html = "".join(
    f'<li>{CAP[k]}: {a(html.escape(cred[k]["title"][5:]), cred[k]["page"])}, {html.escape(cred[k]["artist"] or "Wikimedia Commons")}, {html.escape(cred[k]["license"])}</li>'
    for k in used if cred.get(k))

tpl = open("template.html").read()
out = tpl.replace("{{DAYS}}", days_html).replace("{{CREDITS}}", credits_html)
open("index.html", "w").write(out)
print(len(out))
