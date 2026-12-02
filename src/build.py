import json, html

M = "https://www.google.com/maps/search/?api=1&query="
def mp(q): return M + q.replace(" ", "+").replace(",", "%2C")
def a(text, url): return f'<a href="{html.escape(url)}" target="_blank" rel="noopener">{text}</a>'
def A(text, url): return a(f"<b>{text}</b>", url)
def P(text, q): return A(text, mp(q))

BOOK = '<span class="tag book">Book ahead</span>'
LOCAL = '<span class="tag local">Lesser known</span>'
BOOKED = '<span class="tag booked">Booked</span>'
def G(t="Guess"): return f'<span class="tag guess">{t}</span>'
MUST = '<span class="tag must">Must have</span>'

# weather (typical mid March averages)
W = {
 "venice":  ("Venice", "55°F / 13°C", "41°F / 5°C", "about 1 day in 4", "6:10 PM", "Damp and breezy on the water"),
 "bologna": ("Bologna", "59°F / 15°C", "40°F / 4°C", "about 1 day in 4", "6:15 PM", "Porticoes keep you dry"),
 "florence":("Florence", "61°F / 16°C", "41°F / 5°C", "about 1 day in 3", "6:15 PM", "Sunny afternoons, chilly evenings"),
 "tuscany": ("Montecatini, Lucca, Pisa", "61°F / 16°C", "41°F / 5°C", "about 1 day in 3", "6:15 PM", "Warm water, cool air: bring a cover up"),
 "orvieto": ("Orvieto", "57°F / 14°C", "39°F / 4°C", "about 1 day in 3", "6:15 PM", "Windy on the hilltop"),
 "rome":    ("Rome", "63°F / 17°C", "45°F / 7°C", "about 1 day in 3", "6:20 PM", "The warmest stop, light jacket weather"),
 "milan":   ("Milan", "57°F / 14°C", "38°F / 3°C", "about 1 day in 5", "6:20 PM", "Cool morning at the airport"),
}

# hotel links
PV = A("Palazzo Veneziano", "https://www.booking.com/hotel/it/palazzo-veneziano.html")
PV_MAP = a("Fondamenta delle Zattere 1413", mp("Palazzo Veneziano, Fondamenta delle Zattere 1413, Venice"))
ARTE = A("Artè Boutique Hotel", "https://www.booking.com/hotel/it/arte-39-boutique.html")
ARTE_MAP = a("Via Cavour 14", mp("Arte' Boutique Hotel, Via Cavour 14, Florence"))
ART = A("Hotel Artemide", "https://www.hotelartemide.it/")
ART_MAP = a("Via Nazionale 22", mp("Hotel Artemide, Via Nazionale 22, Rome"))
SHER_URL = "https://www.marriott.com/hotels/travel/milmp-sheraton-milan-malpensa-airport-hotel-and-conference-centre/"
SHER = A("Sheraton Milan Malpensa", SHER_URL)

# eat helpers: (name, url, note)
def E(name, q, note): return (name, mp(q), note)
def EU(name, url, note): return (name, url, note)

# item: (time, html, photo_key or None, kind)  kind: "" | "train" | "box"
DAYS = [
 dict(legs="Malpensa → Milan → Venice", date="Tue · Mar 16", title="Land at 6:45, the Grand Canal and cicchetti", w="venice", hero="venice-grand-canal", items=[
  ("~8:30", "There's no direct train from the airport to Venice. After passport control, take the " + A("Malpensa Express", "https://www.malpensaexpress.it/en/") + " to Milano Centrale, about 50 min. Then a Frecciarossa or Italo to Venezia Santa Lucia at about 10:05, a little over 2 hours. You arrive around 12:15. " + G(), None, "train"),
  ("12:30", MUST + " Buy a 24 hour vaporetto pass (it covers tomorrow morning too) and ride " + A("line 1", "https://actv.avmspa.it/en") + " from Ferrovia down the Grand Canal to Rialto, bags and all. About 25 min.", None, ""),
  ("Lunch", "Cicchetti (Venetian small plates) standing at a bacaro near the Rialto, like " + P("Cantina Do Mori", "Cantina Do Mori, Venice") + ", pouring since 1462. More picks below.", "venice-do-mori", ""),
  ("~2:00 PM", "Back on line 1 for the second half of the Grand Canal, Rialto to Accademia. Walk about 12 min along the Zattere waterfront to " + PV + " " + BOOKED + " (" + PV_MAP + ", Dorsoduro). Check in opens at 2:00. " + G(), None, ""),
  ("~2:45 PM", "<b>Traghetto gondola across the Grand Canal.</b> Walk about 15 min from the hotel to the " + P("San Tomà traghetto", "Traghetto San Toma, Venice") + " pier (follow the \"Traghetto\" signs), then stand up for the 3 minute crossing to Sant'Angelo in a two oar gondola, the way Venetians do. About €2 a person, cash. If it isn't running, cross on foot at the " + P("Accademia bridge", "Ponte dell'Accademia, Venice") + ". " + G("Check hours"), None, "box"),
  ("~3:30 PM", BOOK + " " + MUST + " " + A("St. Mark's Basilica", "https://www.basilicasanmarco.it/") + " and its gold mosaics, then " + P("Piazza San Marco", "Piazza San Marco, Venice") + ", about 15 min on foot from the Sant'Angelo side.", "venice-san-marco", ""),
  ("Then", LOCAL + " " + P("Scala Contarini del Bovolo", "Scala Contarini del Bovolo, Venice") + ", a spiral staircase tower hidden in a courtyard.", "venice-bovolo", ""),
  ("", LOCAL + " " + P("Libreria Acqua Alta", "Libreria Acqua Alta, Venice") + ", where books are stacked in bathtubs and a gondola.", "venice-acqua-alta", ""),
  ("~6:10 PM", "Sunset from the " + P("Accademia bridge", "Ponte dell'Accademia, Venice") + ", looking down the canal to the Salute church. It's on your way home.", "venice-accademia", ""),
  ("Evening", "Stay in Dorsoduro: Campo Santa Margherita, the student square, then a slow walk back along the " + P("Zattere", "Fondamenta delle Zattere, Venice") + " looking across to Giudecca. Early night.", None, ""),
 ], sleep="Venice, " + PV + " (booked)",
 eat=[("Venice · Rialto (lunch) and Dorsoduro (near the hotel)", {
  "Food":[E("Cantina Do Mori","Cantina Do Mori, Venice","standing room bacaro by the Rialto, pouring since 1462. Lunch."),
          E("All'Arco","All'Arco, Venice","tiny Rialto bacaro locals queue for; warm cicchetti. Lunch, closes mid afternoon."),
          E("Cantinone già Schiavi","Cantinone gia Schiavi, Fondamenta Nani 992, Venice","\"Al Bottegon\" to locals, 5 min from the hotel. Cold crostini, €1.50 to €3 each. Closed Sundays."),
          E("Osteria Al Squero","Osteria Al Squero, Dorsoduro, Venice","cicchetti facing the San Trovaso gondola yard.")],
  "Pizza":[E("Al Profeta","Pizzeria Al Profeta, Dorsoduro, Venice","the pizzeria many Venetians name first, with a courtyard. Sit down dinner near Campo Santa Margherita."),
           E("Pizza al Volo","Pizza al Volo, Campo Santa Margherita, Venice","cheap takeaway slices on Campo Santa Margherita.")],
  "Drinks":[E("Cantinone già Schiavi","Cantinone gia Schiavi, Fondamenta Nani 992, Venice","an ombra (small glass of wine) or spritz on the canal bank.")],
  "Dessert":[E("Gelateria Nico","Gelateria Nico, Zattere, Venice","on the Zattere since 1928, steps from the hotel. Get the gianduiotto: hazelnut chocolate gelato in whipped cream."),
             E("Gelateria Il Doge","Gelateria Il Doge, Campo Santa Margherita, Venice","on Campo Santa Margherita; try the Crema del Doge.")],
 })]),

 dict(legs="Venice → Bologna → Florence", kind="Stopover · Bologna between trains", date="Wed · Mar 17", title="Doge's secrets, then Bologna on the way to Florence", w="bologna", hero="bologna-maggiore", items=[
  ("7:30", LOCAL + " " + P("Rialto Market", "Mercato di Rialto, Venice") + " with the fish stalls in full swing, and an espresso at the counter. Vaporetto from Zattere, or about 25 min on foot. " + G() + " Optional second traghetto: the " + P("Pescaria to Santa Sofia traghetto", "Traghetto Santa Sofia, Venice") + " leaves right from the fish market. Across and back for about €4 a person.", "venice-rialto-market", ""),
  ("10:00", BOOK + " " + MUST + " " + A("Doge's Palace Secret Itineraries", "https://palazzoducale.visitmuve.it/en/layout-and-collections/special-itineraries/") + ": hidden offices, the torture chamber, Casanova's cell under the lead roof, and the " + P("Bridge of Sighs", "Ponte dei Sospiri, Venice") + ". Afterward, wander the main palace rooms.", "venice-sighs", ""),
  ("~12:45 PM", "Back to the hotel for bags (checkout is noon, so leave them at the desk in the morning). Vaporetto from the Zattere or San Basilio stops to Piazzale Roma, then a short walk over the bridge to the station. Allow 30 min. " + G(), None, ""),
  ("~1:45 PM", "Frecciarossa Venezia Santa Lucia to Bologna, from 1h21. Leave bags at the station's left luggage. Grab a bite on the train, or fresh pasta when you arrive. " + G(), None, "train"),
  ("Afternoon", P("Piazza Maggiore", "Piazza Maggiore, Bologna") + ", " + P("San Petronio", "Basilica di San Petronio, Bologna") + " and the food stalls of the " + P("Quadrilatero", "Quadrilatero, Bologna") + ".", None, ""),
  ("", "The leaning " + P("Two Towers", "Due Torri, Bologna") + " from outside (closed for restoration). " + LOCAL + " The whispering corners of the " + P("Voltone del Podestà", "Voltone del Podestà, Bologna") + ".", "bologna-towers", ""),
  ("", LOCAL + " The anatomical theatre in the " + A("Archiginnasio", "https://www.archiginnasio.it/") + ".", "bologna-archiginnasio", ""),
  ("", LOCAL + " The little " + P("window on Via Piella", "Finestrella di Via Piella, Bologna") + " over a hidden canal.", "bologna-piella", ""),
  ("~6:00 PM", "An early dinner before the train. Most Bologna trattorias don't open until 7:30, so pick one that serves all day (below).", None, ""),
  ("~7:30 PM", "Frecciarossa Bologna to Florence, about 40 min, then a 15 min walk or short taxi to " + ARTE + " " + BOOKED + " (" + ARTE_MAP + "). <b>Its desk closes at 9:00 PM</b>, so tell the hotel your arrival time. " + G("Check late arrival") + " Shorter version: skip Bologna and take a direct train Venice to Florence, from 1h59.", None, "train"),
 ], sleep="Florence, " + ARTE + " (booked), night 1 of 3",
 eat=[("Bologna", {
  "Food":[E("Osteria dell'Orsa","Osteria dell'Orsa, Via Mentana 1, Bologna","long wooden tables, tagliatelle al ragù and tortellini, cheap. Open all day, 12:15 to 10:30 PM, so it fits a 6:00 dinner."),
          E("Sfoglia Rina","Sfoglia Rina, Via Castiglione 5, Bologna","fresh pasta shop with a busy lunch counter; a good late lunch."),
          E("Trattoria Anna Maria","Trattoria Anna Maria, Via Belle Arti 17, Bologna","the tortellini locals point you to. Dinner opens later, so only with a later train.")],
  "Pizza":[E("Berberè","Berberè pizzeria, Bologna","Bologna born pizzeria with naturally leavened dough.")],
  "Drinks":[E("Osteria del Sole","Osteria del Sole, Vicolo Ranocchi, Bologna","in the Quadrilatero since 1465. It only pours wine; bring food from the market stalls around it.")],
  "Dessert":[E("Cremeria Santo Stefano","Cremeria Santo Stefano, Bologna","many locals' pick for the best gelato in town."),
             E("Gelateria Gianni","Gelateria Gianni, Via San Vitale 2, Bologna","a local chain famous for its over the top flavors.")],
 })]),

 dict(date="Thu · Mar 18", title="David, the dome, the Uffizi, and chant at sunset", w="florence", hero="florence-duomo", items=[
  ("8:15", BOOK + " " + MUST + " " + A("Accademia", "https://www.galleriaaccademiafirenze.it/en/") + " for Michelangelo's David, before the tour groups. A 3 min walk from the hotel. Allow about an hour.", "florence-accademia", ""),
  ("~10:00", BOOK + " " + MUST + " " + A("Brunelleschi's dome", "https://duomo.firenze.it/en/") + " climb (463 steps), a 5 min walk away. Save the Baptistery and museum on the same pass for later if you're short on time.", None, ""),
  ("Lunch", "Around " + P("Mercato Centrale", "Mercato Centrale, Florence") + " and San Lorenzo. Frittelle di San Giuseppe from any bakery this week. Picks below.", "florence-mercato", ""),
  ("1:30 PM", BOOK + " " + MUST + " " + A("Uffizi", "https://www.uffizi.it/en") + ": Botticelli's Birth of Venus, Leonardo, Caravaggio. Allow 2.5 hours. " + LOCAL + " Add the Vasari Corridor, the Medici's private walkway over the Ponte Vecchio, if you can get a slot.", "florence-uffizi", ""),
  ("4:30 PM", MUST + " Through " + P("Piazza della Signoria", "Piazza della Signoria, Florence") + " and across the " + P("Ponte Vecchio", "Ponte Vecchio, Florence") + ", then a slow walk up through " + P("San Niccolò", "San Niccolò, Florence") + ".", "florence-ponte-vecchio", ""),
  ("~6:00 PM", MUST + " " + P("Piazzale Michelangelo", "Piazzale Michelangelo, Florence") + " for sunset, about 6:15 PM.", "florence-michelangelo", ""),
  ("6:30 PM", LOCAL + " Walk 10 min up to " + P("San Miniato al Monte", "San Miniato al Monte, Florence") + ". The monks sing vespers in Gregorian chant at 6:30, after the 6:00 Mass. Free; sit quietly at the back. " + G("Check time"), "florence-san-miniato", ""),
  ("Evening", "Walk down into the Oltrarno and Santo Spirito, with a glass from the " + P("Babae wine window", "Babae, Via Santo Spirito 21r, Florence") + ".", None, ""),
 ], sleep="Florence, night 2 of 3",
 eat=[("Florence · San Lorenzo (lunch) and Santo Spirito (evening)", {
  "Food":[E("Trattoria Mario","Trattoria Mario, Via Rosina 2, Florence","shared tables by Mercato Centrale, menu changes daily; order anything with ragù. Lunch."),
          E("Mercato Centrale","Mercato Centrale, Florence","upstairs food hall; lampredotto if you're brave."),
          E("Osteria Santo Spirito","Osteria Santo Spirito, Piazza Santo Spirito 16r, Florence","big portions on the piazza; the truffle gnocchi is the signature."),
          E("Trattoria Cammillo","Trattoria Cammillo, Borgo San Jacopo, Florence","an Oltrarno stalwart barely changed since 1945.")],
  "Pizza":[E("Gusta Pizza","Gusta Pizza, Via Maggio 46r, Florence","the busiest Neapolitan style pizzeria in Florence, 2 blocks from Pitti. Locals eat on the Santo Spirito church steps."),
           E("Berberè Firenze","Berberè, Piazza de' Nerli 1, Florence","sourdough pizza in San Frediano.")],
  "Drinks":[E("Babae wine window","Babae, Via Santo Spirito 21r, Florence","a glass passed through a 1600s wine window."),
            E("Il Santino","Il Santino, Via Santo Spirito 60r, Florence","tiny wine bar for an aperitivo.")],
  "Dessert":[E("La Sorbettiera","La Sorbettiera, Piazza Tasso, Florence","Oltrarno gelato locals walk across town for."),
             E("Gelateria dei Neri","Gelateria dei Neri, Florence","near Santa Croce if you're heading back that way.")],
 })]),

 dict(legs="Florence → Montecatini → Lucca → Pisa → Florence", kind="Day trip · all by train from Florence", date="Fri · Mar 19", title="Grotta Giusti spa, Lucca and Pisa by train", w="tuscany", hero="lucca-anfiteatro", items=[
  ("~7:45", "Regional train from Firenze S.M.N. (a 12 min walk from the hotel) to Montecatini Terme, about 50 min. Then a taxi of about 15 min to Grotta Giusti in Monsummano Terme. " + G(), None, "train"),
  ("9:00", BOOK + " " + MUST + " " + A("Grotta Giusti thermal grotto", "https://terme.grottagiustispa.com/en/offers/thermal-steam-bath-in-the-natural-grotto/") + ": Europe's largest natural thermal cave, which Verdi called \"the eighth wonder of the world.\" Three chambers named Paradise, Purgatory and Hell run from 28 to 34°C, with a warm underground lake at the bottom. The steam bath lasts 50 min and costs €50 a person. Reservation only: terme@grottagiustispa.com or +39 0572 9077992. Over 12 only, so your 15 year old can go. Swim caps required (sold at the boutique). Opens at 9:00.", None, "box"),
  ("~10:30", "Taxi back to Montecatini, then a train to Lucca, about 30 min. " + G(), None, "train"),
  ("11:15", P("Piazza dell'Anfiteatro", "Piazza dell'Anfiteatro, Lucca") + ", an oval square built inside a Roman arena. Lunch in Lucca, picks below.", None, ""),
  ("1:00 PM", P("Bike the walls of Lucca", "Mura di Lucca") + ", a 4 km tree lined loop on top of the Renaissance walls; shops by the gates rent by the hour. Then climb the " + P("Guinigi Tower", "Torre Guinigi, Lucca") + ", with oak trees on its roof.", "lucca-guinigi", ""),
  ("~3:15 PM", "Lucca to Pisa Centrale, from 20 min. Then a bus or a 20 min walk to the Field of Miracles.", None, "train"),
  ("~4:30 PM", BOOK + " " + A("Leaning Tower climb", "https://www.opapisa.it/en/") + ": 251 steps at a fixed time, so pick the latest slot that fits. Then the Cathedral and Baptistery in the same square. " + G("Check March closing time"), "pisa-tower", ""),
  ("~6:30 PM", "Pisa to Florence, from 46 min. Or eat in Pisa first and take a later train.", None, "train"),
 ], sleep="Florence, night 3 of 3. It's a full day; for an easier one, skip Pisa and ride back from Lucca.",
 eat=[("Lucca", {
  "Food":[E("Buca di Sant'Antonio","Buca di Sant'Antonio, Lucca","Lucca's classic old restaurant; tordelli lucchesi (meat filled pasta in ragù). Book lunch.")],
  "Pizza":[E("Da Felice","Pizzeria Da Felice, Via Buia, Lucca","a hole in the wall for pizza by the slice and cecina, the warm chickpea flatbread.")],
  "Dessert":[E("Taddeucci","Taddeucci, Piazza San Michele, Lucca","buccellato, Lucca's anise and raisin sweet bread, since 1881.")],
 }), ("Pisa", {
  "Food":[E("Osteria dei Cavalieri","Osteria dei Cavalieri, Via San Frediano 16, Pisa","traditional Pisan trattoria if you stay for dinner.")],
  "Pizza":[E("Pizzeria Il Montino","Pizzeria Il Montino, Vicolo del Monte 1, Pisa","the students' spot: pan pizza and the town's best known cecina, about €8 a head. 15 min from the tower.")],
 }), ("Florence (back in town)", {
  "Food":[E("Trattoria Sostanza","Trattoria Sostanza, Via del Porcellana 25r, Florence","bistecca alla fiorentina and the famous butter chicken. Book ahead.")],
  "Dessert":[E("Vivoli","Vivoli gelateria, Florence","an affogato (gelato drowned in espresso) near Santa Croce.")],
 })]),

 dict(legs="Florence → Orvieto → Rome", kind="Stopover · Orvieto between trains", date="Sat · Mar 20", title="Orvieto on the way to Rome, Trevi by night", w="orvieto", hero="orvieto-duomo", items=[
  ("Early", LOCAL + " If you're up early, the " + A("Santa Maria Novella pharmacy", "https://www.smnovella.com/") + ", a monks' pharmacy running since 1612, right by the station. Free to look around. " + G("Check opening time"), "florence-pharmacy", ""),
  ("~9:30", "Regional or Intercity train from Firenze S.M.N. to Orvieto, about 2 hours. Fast trains don't stop here.", None, "train"),
  ("11:30", "Store bags near the station, then take the funicular up to the hilltop town. " + G("Check luggage options"), None, ""),
  ("Midday", P("Orvieto Cathedral", "Duomo di Orvieto") + " and Signorelli's Last Judgment frescoes in the San Brizio Chapel. Lunch in town, picks below.", None, ""),
  ("Afternoon", LOCAL + " The " + P("Orvieto Underground", "Orvieto Underground") + ", Etruscan caves beneath the town, and " + P("St. Patrick's Well", "Pozzo di San Patrizio, Orvieto") + ", whose two spiral staircases never meet.", "orvieto-well", ""),
  ("~4:30 PM", "Train from Orvieto to Roma Termini, about 1h15. You arrive around 5:45.", None, "train"),
  ("~6:00 PM", "Walk about 10 min from Termini up Via Nazionale to " + ART + " " + BOOKED + " (" + ART_MAP + "). Check in, then a drink on the hotel's rooftop.", None, ""),
  ("~9:00 PM", "Rome night walk, about 1.5 miles and 90 min. Taxi or bus 40 or 64 from Via Nazionale to Largo Argentina, about 10 min. " + G() + " Then " + P("Campo de' Fiori", "Campo de' Fiori, Rome") + " → " + P("Piazza Navona", "Piazza Navona, Rome") + " → " + MUST + " " + P("Pantheon", "Pantheon, Rome") + " → gelato at " + P("Giolitti", "Giolitti, Rome") + " → " + LOCAL + " the " + P("Temple of Hadrian", "Tempio di Adriano, Piazza di Pietra, Rome") + " columns.", "rome-navona", ""),
  ("", MUST + " → " + P("Trevi Fountain", "Trevi Fountain, Rome") + " after 10 PM, when there's no fee and fewer people → " + P("Spanish Steps", "Spanish Steps, Rome") + ". Home on Metro A from Spagna to Repubblica (2 stops and a 4 min walk), or about 20 min on foot. " + G("Check late metro"), "rome-trevi", ""),
 ], sleep="Rome, " + ART + " (booked), night 1 of 2",
 eat=[("Orvieto (lunch)", {
  "Food":[E("Trattoria del Moro Aronne","Trattoria del Moro Aronne, Via San Leonardo 7, Orvieto","historic trattoria by the Torre del Moro; try umbrichelli, Orvieto's hand rolled pasta."),
          E("Mezza Luna","Trattoria Mezza Luna, Orvieto","affordable regional dishes, a local favorite.")],
  "Pizza":[E("Pizzeria Charlie","Pizzeria Charlie, Orvieto","a local favorite since 1989.")],
  "Drinks":[E("Caffè Montanucci","Caffe Montanucci, Corso Cavour, Orvieto","coffee and pastries, or an aperitivo before the train.")],
  "Dessert":[E("Il Gelato di Pasqualetti","Il Gelato di Pasqualetti, Via del Duomo 10, Orvieto","by the cathedral; dark chocolate with rum, or crème brûlée.")],
 }), ("Rome · Monti and near the hotel (dinner)", {
  "Food":[E("Trattoria Monti","Trattoria Monti, Via di San Vito 13, Rome","many call it the best trattoria in the area; food from Le Marche. About 10 min from the hotel. Book."),
          E("La Carbonara","La Carbonara, Via Panisperna 214, Rome","Monti classic for carbonara and cacio e pepe.")],
  "Pizza":[E("Alle Carrette","Pizzeria Alle Carrette, Via della Madonna dei Monti 95, Rome","thin, crispy Roman pizza in Monti, plus great supplì (fried rice balls)."),
           E("Forno da Milvio","Forno da Milvio, Via dei Serpenti, Rome","family bakery since 1930 for pizza by the slice.")],
  "Drinks":[E("Ambrosia Rooftop","Hotel Artemide, Via Nazionale 22, Rome","the Artemide's own rooftop bar."),
            E("Ai Tre Scalini","Ai Tre Scalini, Via Panisperna 251, Rome","ivy covered Monti wine bar.")],
  "Dessert":[E("Giolitti","Giolitti, Rome","on the night walk; open late."),
             E("Fatamorgana","Fatamorgana gelato, Monti, Rome","natural gelato with unusual flavors.")],
 })]),

 dict(date="Sun · Mar 21", title="Ancient Rome, beneath Trevi, and the Borghese", w="rome", hero="rome-colosseum", items=[
  ("7:30", "Breakfast at the hotel. Its buffet is the one reviewers rave about.", None, ""),
  ("9:00", BOOK + " " + MUST + " " + A("Colosseum, Roman Forum and Palatine Hill", "https://colosseo.it/en/") + " on the same ticket. About 20 min on foot downhill through Monti, or Metro B from Termini to Colosseo. " + G(), None, ""),
  ("", "Walk the Forum toward the Capitoline for the classic view.", "rome-forum", ""),
  ("12:15", LOCAL + " " + P("San Clemente", "Basilica di San Clemente, Rome") + ", a church on top of a church on top of a Roman house, a short walk from the Colosseum. Go down all three levels. " + G("Check Sunday hours"), "rome-san-clemente", ""),
  ("Lunch", "Up in " + P("Monti", "Rione Monti, Rome") + ". Picks below.", None, ""),
  ("2:15 PM", MUST + " " + A("Vicus Caprarius, the City of Water", "https://www.vicuscaprarius.com/en") + ": ruins of a Roman house and an aqueduct cistern 9 m under the Trevi district, steps from the fountain. Open Tue to Sun 11 to 5, closed Mondays. Book by WhatsApp or phone, +39 339 7786192. Taxi about 10 min from Monti, then see the fountain by day.", "rome-trevi", "box"),
  ("4:00 PM", BOOK + " " + MUST + " " + A("Galleria Borghese", "https://galleriaborghese.cultura.gov.it/en/") + ", for Bernini's sculptures and six Caravaggios. Taxi about 10 min from Trevi. " + G(), "rome-borghese", ""),
  ("Evening", LOCAL + " The " + P("Aventine Keyhole", "Buco della Serratura, Aventine, Rome") + " frames St. Peter's dome, and the Orange Garden is next to it.", "rome-aventine", ""),
  ("", "Then dinner in " + P("Trastevere", "Trastevere, Rome") + ". Taxi back to Via Nazionale.", "rome-trastevere", ""),
 ], sleep="Rome, night 2 of 2",
 eat=[("Rome · Monti (lunch) and Trastevere (evening)", {
  "Food":[E("La Carbonara","La Carbonara, Via Panisperna 214, Rome","if you didn't make it Saturday."),
          E("Da Enzo al 29","Da Enzo al 29, Trastevere, Rome","tiny Trastevere trattoria; cacio e pepe and carbonara. No bookings, so queue early.")],
  "Pizza":[E("Ai Marmi","Pizzeria Ai Marmi, Viale di Trastevere 53, Rome","Trastevere institution since 1933, nicknamed \"the morgue\" for its marble tables. Locals order the diavola."),
           E("Da Remo","Pizzeria Da Remo, Piazza di Santa Maria Liberatrice 44, Rome","Testaccio's paper thin pizza romana; noisy and great. A short taxi from the Aventine.")],
  "Drinks":[E("Freni e Frizioni","Freni e Frizioni, Trastevere, Rome","a former garage turned aperitivo bar.")],
  "Dessert":[E("Fatamorgana","Fatamorgana Trastevere, Rome","gelato, with a branch in Trastevere."),
             E("Pasticceria Regoli","Pasticceria Regoli, Via dello Statuto 60, Rome","maritozzi (cream filled buns) for Monday's early breakfast, near the hotel.")],
 })]),

 dict(legs="Rome → Milan → Malpensa", date="Mon · Mar 22", title="The Vatican before it opens, then north to the airport", w="rome", hero="rome-st-peters", items=[
  ("~5:45", "Check out and leave your bags at the front desk. Grab Regoli's maritozzi the day before; the hotel breakfast starts too late today.", None, ""),
  ("~6:00", "Taxi to the Vatican Museums entrance, about 15 min. " + G(), None, ""),
  ("6:30", BOOK + " " + MUST + " <b>Small group tour before opening</b> of the " + A("Vatican Museums and Sistine Chapel", "https://www.museivaticani.va/") + ": in before the 8:00 public opening, with the Raphael Rooms, Gallery of Maps and the Sistine Chapel nearly empty. The Tour Guy runs groups of up to 20 with " + A("5:45 AM (key ceremony) and 6:30 AM entries", "https://thetourguy.com/tours/vatican/vatican-after-hours-small-group-tour") + "; their 2026 dates sold out, so book the day 2027 dates open. Book only a tour that clearly says entry before 8:00. " + G("Book early · check 2027 dates"), "rome-vatican", "box"),
  ("~9:30", MUST + " " + A("St. Peter's Basilica", "https://www.basilicasanpietro.va/en/") + " (free), and the dome climb if your legs allow. Some tours walk you straight in through the passage from the Sistine Chapel.", None, ""),
  ("Lunch", "Pizza by the slice at " + P("Bonci Pizzarium", "Bonci Pizzarium, Via della Meloria 43, Rome") + ", 10 min from the Vatican Museums.", None, ""),
  ("~1:30 PM", "Metro A from Ottaviano back to Repubblica, pick up bags at the Artemide, and walk 10 min to Termini.", None, ""),
  ("~3:00 PM", "Frecciarossa Roma Termini to Milano Centrale, about 3h10. You arrive around 6:10 PM. " + G(), None, "train"),
  ("~6:15 PM", "Dinner inside Milano Centrale at " + P("Mercato Centrale Milano", "Mercato Centrale Milano, Via Sammartini 2, Milan") + ", then the " + A("Malpensa Express", "https://www.malpensaexpress.it/en/") + " to Terminal 1, about 50 min, every 30 min. At the hotel around 8:30.", None, "train"),
 ], sleep=SHER + " (booked), connected to Terminal 1. No train from Rome gets you there in time for a noon flight.",
 eat=[("Rome · Vatican (lunch)", {
  "Pizza":[E("Bonci Pizzarium","Bonci Pizzarium, Via della Meloria 43, Rome","Gabriele Bonci's famous pizza by the slice. Toppings change all day. Opens at 11 AM; eat on the sidewalk like everyone else.")],
 }), ("Dinner on the way to the airport", {
  "Food":[E("Mercato Centrale Milano","Mercato Centrale Milano, Via Sammartini 2, Milan","a food hall built into Milano Centrale: fresh pasta, fish, dumplings and more. Open until 11 PM, with departure boards inside."),
          EU("Sheraton Milan Malpensa", SHER_URL, "the Monterosa Bar serves food in the evening. Fine, but nothing special.")],
  "Pizza":[E("Crosta at Mercato Centrale","Mercato Centrale Milano, Via Sammartini 2, Milan","the pizza counter inside the food hall.")],
  "Dessert":[("Gelato and chocolate counters", None, "inside Mercato Centrale Milano.")],
 })]),

 dict(date="Tue · Mar 23", title="Fly home", w="milan", hero="malpensa", items=[
  ("~8:30", "Breakfast at Il Canneto in the hotel, then walk to the terminal. The Sheraton connects to Terminal 1, so check which terminal your airline uses.", None, ""),
  ("12:00", "Flight home. Arrivederci, Italia.", None, ""),
 ], sleep=None, eat=[]),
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

LAB = {"Food": "food", "Pizza": "pizza", "Drinks": "drinks", "Dessert": "dessert"}
def eat(blocks):
    if not blocks: return ""
    out = []
    for city, cats in blocks:
        cols = []
        for k, items in cats.items():
            lis = "".join(f'<li>{A(html.escape(n), u) if u else "<b>"+html.escape(n)+"</b>"}: {html.escape(note)}</li>' for n, u, note in items)
            cols.append(f'<div><p class="elab {LAB[k]}">{k}</p><ul>{lis}</ul></div>')
        out.append(f'<p class="ecity">{city}</p><div class="egrid">{"".join(cols)}</div>')
    where = " · ".join(c.split(" ·")[0].split(" (")[0] for c, _ in blocks)
    return f'<details class="eat"><summary><span>Where to eat</span><small>{html.escape(where)}: food, pizza, drinks, dessert</small></summary>{"".join(out)}</details>'

SVG = '<svg class="ti" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 2c-4 0-8 .5-8 4v9.5A3.5 3.5 0 0 0 7.5 19L6 20.5v.5h2l2-2h4l2 2h2v-.5L16.5 19a3.5 3.5 0 0 0 3.5-3.5V6c0-3.5-4-4-8-4zM7.5 17a1.5 1.5 0 1 1 0-3 1.5 1.5 0 0 1 0 3zm3.5-7H6V6h5v4zm2 0V6h5v4h-5zm3.5 7a1.5 1.5 0 1 1 0-3 1.5 1.5 0 0 1 0 3z"/></svg>'
def day(d, n):
    hero = d["hero"]
    lis = []
    for t, body, ph, kind in d["items"]:
        img = f'<img src="img/{ph}.jpg" alt="{html.escape(CAP[ph])}" loading="lazy">' if ph and ph != hero else ""
        tcell = f'<span class="tl">{SVG}Train</span>{t}' if kind == "train" else t
        cls = " ".join(x for x in [kind, "hasimg" if img else ""] if x)
        lis.append(f'<li class="{cls}"><span class="t">{tcell}</span><span class="b">{body}</span>{img}</li>')
    sleep = f'<p class="sleep">Sleep: {d["sleep"]}</p>' if d["sleep"] else ""
    kind = f'<p class="kind">{d["kind"]}</p>' if d.get("kind") else ""
    legs = ('<p class="trainday">' + SVG + '<b>Train day</b> ' + d["legs"] + '</p>') if d.get("legs") else ''
    cls = "day" + (" special" if d.get("kind") else "")
    return f'''<article class="{cls}" id="day-{n}">
<figure class="hero"><img src="img/{hero}.jpg" alt="{html.escape(CAP[hero])}" loading="lazy"><figcaption>{CAP[hero]}</figcaption><span class="dnum">Day {n} of {len(DAYS)}</span></figure>
<div class="dbody"><div class="dayhead">{kind}<span class="date">{d["date"]}</span><h3>{d["title"]}</h3>{legs}</div>
{wx(d["w"])}
<ul class="plan">{"".join(lis)}</ul>{sleep}{eat(d.get("eat"))}</div></article>'''

days_html = "".join(day(d, i + 1) for i, d in enumerate(DAYS))
chips = "".join(f'<a href="#day-{i+1}">{d["date"].split(" · ")[1].replace("Mar ", "")} <small>{d["date"].split(" · ")[0]}</small></a>' for i, d in enumerate(DAYS))

used = set()
for d in DAYS:
    used.add(d["hero"])
    for it in d["items"]:
        if it[2]: used.add(it[2])
used.add("venice-grand-canal")

cred = json.load(open("credits.json"))
credits_html = "".join(
    f'<li>{CAP[k]}: {a(html.escape(cred[k]["title"][5:]), cred[k]["page"])}, {html.escape(cred[k]["artist"] or "Wikimedia Commons")}, {html.escape(cred[k]["license"])}</li>'
    for k in sorted(used) if cred.get(k))

tpl = open("template.html").read()
out = tpl.replace("{{DAYS}}", days_html).replace("{{CREDITS}}", credits_html).replace("{{CHIPS}}", chips)
open("index.html", "w").write(out)
print(len(out), "used photos:", len(used))
