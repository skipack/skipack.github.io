# -*- coding: utf-8 -*-
"""Teile-Namen und Wetterlagen in zehn Sprachen."""

PERSONAL   = ["skipass","ski","boots","poles","helmet","gloves","jacket","pants","socks","baselayer","balaclava"]
PERSONAL_X = ["goggles","beanie","apres","backprot","suncream","swim","toiletries","pyjama","meds"]
GENERAL    = ["wax","spareclothes","backpack","thermos","camera","chains"]
GENERAL_X  = ["batteries","powerbank","firstaid","carkit","scraper","straps","skibag",
              "handwarmers","snacks","documents","tuning","headlamp"]

# Alte deutsche Beschriftungen -> Schluessel, damit gesetzte Haken erhalten bleiben
ALT = {
 "Skipass":"skipass","Ski":"ski","Skischuhe":"boots","Skistöcke":"poles","Skihelm":"helmet",
 "Handschuhe":"gloves","Jacke":"jacket","Hose":"pants","Socken":"socks","Unterwäsche":"baselayer",
 "Sturmhaube":"balaclava","Skibrille":"goggles","Mütze":"beanie","Après-Ski-Schuhe":"apres",
 "Rückenprotektor":"backprot","Sonnencreme & Lippenpflege":"suncream","Badesachen":"swim",
 "Kulturbeutel":"toiletries","Pyjama":"pyjama","Medikamente":"meds","Skiwachs":"wax",
 "Ersatzkleidung":"spareclothes","Rucksack":"backpack","Thermosflaschen":"thermos",
 "Filmkamera":"camera","Schneeketten":"chains","Kamera-Akkus & Speicherkarten":"batteries",
 "Powerbank & Ladekabel":"powerbank","Erste-Hilfe-Set":"firstaid",
 "Warndreieck, Warnwesten, Verbandskasten":"carkit","Eiskratzer & Schneeschaufel":"scraper",
 "Spanngurte / Dachboxschlüssel":"straps","Skisack":"skibag","Handwärmer":"handwarmers",
 "Jause & Getränke":"snacks","Vignette, E-Cards, Ausweise":"documents",
 "Kantenfeile & Skiservice-Werkzeug":"tuning","Stirnlampe":"headlamp",
}

ITEMS = {
"de": ["Skipass","Ski","Skischuhe","Skistöcke","Skihelm","Handschuhe","Jacke","Hose","Socken","Unterwäsche","Sturmhaube",
       "Skibrille","Mütze","Après-Ski-Schuhe","Rückenprotektor","Sonnencreme & Lippenpflege","Badesachen","Kulturbeutel","Pyjama","Medikamente",
       "Skiwachs","Ersatzkleidung","Rucksack","Thermosflaschen","Filmkamera","Schneeketten",
       "Kamera-Akkus & Speicherkarten","Powerbank & Ladekabel","Erste-Hilfe-Set","Warndreieck, Warnwesten, Verbandskasten",
       "Eiskratzer & Schneeschaufel","Spanngurte / Dachboxschlüssel","Skisack","Handwärmer","Jause & Getränke",
       "Vignette, E-Cards, Ausweise","Kantenfeile & Skiservice-Werkzeug","Stirnlampe"],

"en": ["Lift pass","Skis","Ski boots","Poles","Helmet","Gloves","Jacket","Trousers","Socks","Base layer","Balaclava",
       "Goggles","Beanie","Après-ski boots","Back protector","Sunscreen & lip balm","Swimwear","Wash bag","Pyjamas","Medication",
       "Ski wax","Spare clothes","Backpack","Thermos flasks","Video camera","Snow chains",
       "Camera batteries & memory cards","Power bank & cables","First aid kit","Warning triangle, hi-vis vests, first aid kit",
       "Ice scraper & snow shovel","Straps / roof box key","Ski bag","Hand warmers","Snacks & drinks",
       "Vignette, insurance cards, ID","Edge file & ski tuning kit","Head torch"],

"fr": ["Forfait","Skis","Chaussures de ski","Bâtons","Casque","Gants","Veste","Pantalon","Chaussettes","Sous-vêtements thermiques","Cagoule",
       "Masque de ski","Bonnet","Après-skis","Dorsale","Crème solaire & stick à lèvres","Maillot de bain","Trousse de toilette","Pyjama","Médicaments",
       "Fart","Vêtements de rechange","Sac à dos","Bouteilles thermos","Caméra","Chaînes à neige",
       "Batteries & cartes mémoire","Batterie externe & câbles","Trousse de secours","Triangle, gilets, trousse de secours",
       "Grattoir & pelle à neige","Sangles / clé du coffre de toit","Housse à skis","Chauffe-mains","En-cas & boissons",
       "Vignette, cartes d'assurance, papiers","Lime & kit d'entretien","Lampe frontale"],

"it": ["Skipass","Sci","Scarponi","Bastoncini","Casco","Guanti","Giacca","Pantaloni","Calze","Intimo termico","Passamontagna",
       "Maschera","Berretto","Doposci","Paraschiena","Crema solare & burrocacao","Costume da bagno","Beauty case","Pigiama","Medicinali",
       "Sciolina","Vestiti di ricambio","Zaino","Thermos","Videocamera","Catene da neve",
       "Batterie & schede di memoria","Power bank & cavi","Kit di pronto soccorso","Triangolo, gilet, kit di pronto soccorso",
       "Raschietto & pala da neve","Cinghie / chiave del box da tetto","Sacca portasci","Scaldamani","Spuntini & bevande",
       "Vignetta, tessere sanitarie, documenti","Lima & kit manutenzione sci","Lampada frontale"],

"nl": ["Skipas","Ski's","Skischoenen","Skistokken","Helm","Handschoenen","Jas","Broek","Sokken","Thermo-ondergoed","Bivakmuts",
       "Skibril","Muts","Après-skischoenen","Rugprotector","Zonnebrand & lippenbalsem","Zwemkleding","Toilettas","Pyjama","Medicijnen",
       "Skiwax","Reservekleding","Rugzak","Thermoskannen","Videocamera","Sneeuwkettingen",
       "Camera-accu's & geheugenkaarten","Powerbank & kabels","EHBO-set","Gevarendriehoek, hesjes, verbanddoos",
       "IJskrabber & sneeuwschep","Spanbanden / sleutel dakkoffer","Skitas","Handwarmers","Proviand & drinken",
       "Vignet, verzekeringspasjes, ID","Kantenvijl & skionderhoud","Hoofdlamp"],

"sl": ["Smučarska vozovnica","Smuči","Smučarski čevlji","Palice","Čelada","Rokavice","Bunda","Hlače","Nogavice","Termo perilo","Podkapa",
       "Smučarska očala","Kapa","Čevlji za après-ski","Ščitnik za hrbet","Krema za sončenje & balzam","Kopalke","Toaletna torbica","Pižama","Zdravila",
       "Vosek za smuči","Rezervna oblačila","Nahrbtnik","Termovke","Kamera","Snežne verige",
       "Baterije & spominske kartice","Powerbank & kabli","Komplet prve pomoči","Trikotnik, odsevni jopiči, prva pomoč",
       "Strgalo & lopata za sneg","Trakovi / ključ strešnega kovčka","Vreča za smuči","Grelci za roke","Prigrizki & pijača",
       "Vinjeta, kartice, dokumenti","Pila za robnike & servisni komplet","Naglavna svetilka"],

"cs": ["Skipas","Lyže","Lyžařské boty","Hůlky","Přilba","Rukavice","Bunda","Kalhoty","Ponožky","Termoprádlo","Kukla",
       "Lyžařské brýle","Čepice","Boty po lyžování","Chránič páteře","Opalovací krém & balzám na rty","Plavky","Toaletní taška","Pyžamo","Léky",
       "Vosk na lyže","Náhradní oblečení","Batoh","Termosky","Kamera","Sněhové řetězy",
       "Baterie & paměťové karty","Powerbanka & kabely","Lékárnička","Trojúhelník, vesty, lékárnička",
       "Škrabka & lopata na sníh","Popruhy / klíč od střešního boxu","Vak na lyže","Ohřívače rukou","Svačina & pití",
       "Dálniční známka, průkazy pojištěnce, doklady","Pilník na hrany & servisní sada","Čelovka"],

"pl": ["Karnet","Narty","Buty narciarskie","Kijki","Kask","Rękawice","Kurtka","Spodnie","Skarpety","Bielizna termiczna","Kominiarka",
       "Gogle","Czapka","Buty après-ski","Ochraniacz kręgosłupa","Krem z filtrem & pomadka","Strój kąpielowy","Kosmetyczka","Piżama","Leki",
       "Smar do nart","Ubranie na zmianę","Plecak","Termosy","Kamera","Łańcuchy śniegowe",
       "Akumulatory & karty pamięci","Powerbank & kable","Apteczka","Trójkąt, kamizelki, apteczka",
       "Skrobaczka & łopata do śniegu","Pasy / klucz do boxu dachowego","Pokrowiec na narty","Ogrzewacze do rąk","Przekąski & napoje",
       "Winieta, karty ubezpieczenia, dokumenty","Pilnik do krawędzi & zestaw serwisowy","Latarka czołowa"],

"hu": ["Síbérlet","Síléc","Síbakancs","Síbotok","Sisak","Kesztyű","Kabát","Nadrág","Zokni","Aláöltözet","Símaszk",
       "Síszemüveg","Sapka","Après-ski cipő","Gerincvédő","Napkrém & ajakápoló","Fürdőruha","Piperetáska","Pizsama","Gyógyszerek",
       "Síwax","Váltóruha","Hátizsák","Termoszok","Kamera","Hólánc",
       "Akkumulátorok & memóriakártyák","Powerbank & kábelek","Elsősegélycsomag","Elakadásjelző, mellények, elsősegélycsomag",
       "Jégkaparó & hólapát","Hevederek & tetőbox-kulcs","Síléctáska","Kézmelegítő","Útravaló & ital",
       "Matrica, biztosítási kártyák, iratok","Élreszelő & sílécszerviz-készlet","Fejlámpa"],

"ro": ["Abonament ski","Schiuri","Clăpari","Bețe","Cască","Mănuși","Geacă","Pantaloni","Șosete","Lenjerie termică","Cagulă",
       "Ochelari de ski","Căciulă","Încălțăminte après-ski","Protecție de spate","Cremă de soare & balsam de buze","Costum de baie","Trusă de toaletă","Pijama","Medicamente",
       "Ceară de schi","Haine de schimb","Rucsac","Termosuri","Cameră video","Lanțuri de zăpadă",
       "Acumulatori & carduri de memorie","Baterie externă & cabluri","Trusă de prim ajutor","Triunghi, veste reflectorizante, trusă medicală",
       "Răzuitoare & lopată de zăpadă","Chingi / cheia cutiei de portbagaj","Husă de schiuri","Încălzitoare de mâini","Gustări & băuturi",
       "Rovinietă, carduri de asigurare, acte","Pilă de canturi & kit de întreținere","Lanternă frontală"],
}

# Wetterlagen: die 30 Codes auf 15 Lagen zusammengefasst
COND = ["clear","mclear","partly","overcast","fog","drizzle","fdrizzle","rain","frain",
        "snow","grains","rshower","sshower","storm","hail"]
CONDS = {
"de": ["Klar","Überwiegend klar","Teils wolkig","Bedeckt","Nebel","Niesel","Gefrierender Niesel","Regen","Gefrierender Regen",
       "Schneefall","Schneegriesel","Regenschauer","Schneeschauer","Gewitter","Gewitter mit Hagel"],
"en": ["Clear","Mostly clear","Partly cloudy","Overcast","Fog","Drizzle","Freezing drizzle","Rain","Freezing rain",
       "Snow","Snow grains","Rain showers","Snow showers","Thunderstorm","Thunderstorm with hail"],
"fr": ["Ciel clair","Peu nuageux","Partiellement nuageux","Couvert","Brouillard","Bruine","Bruine verglaçante","Pluie","Pluie verglaçante",
       "Neige","Grésil","Averses de pluie","Averses de neige","Orage","Orage avec grêle"],
"it": ["Sereno","Poco nuvoloso","Parzialmente nuvoloso","Coperto","Nebbia","Pioviggine","Pioviggine gelata","Pioggia","Pioggia gelata",
       "Neve","Nevischio","Rovesci di pioggia","Rovesci di neve","Temporale","Temporale con grandine"],
"nl": ["Helder","Overwegend helder","Half bewolkt","Bewolkt","Mist","Motregen","IJzel-motregen","Regen","IJzel",
       "Sneeuw","Motsneeuw","Regenbuien","Sneeuwbuien","Onweer","Onweer met hagel"],
"sl": ["Jasno","Pretežno jasno","Delno oblačno","Oblačno","Megla","Rosenje","Zmrzujoče rosenje","Dež","Zmrzujoč dež",
       "Sneženje","Snežna zrna","Plohe","Snežne plohe","Nevihta","Nevihta s točo"],
"cs": ["Jasno","Převážně jasno","Polojasno","Zataženo","Mlha","Mrholení","Mrznoucí mrholení","Déšť","Mrznoucí déšť",
       "Sněžení","Sněhová zrna","Dešťové přeháňky","Sněhové přeháňky","Bouřka","Bouřka s krupobitím"],
"pl": ["Bezchmurnie","Przeważnie bezchmurnie","Częściowe zachmurzenie","Pochmurno","Mgła","Mżawka","Marznąca mżawka","Deszcz","Marznący deszcz",
       "Śnieg","Śnieg ziarnisty","Przelotny deszcz","Przelotny śnieg","Burza","Burza z gradem"],
"hu": ["Derült","Többnyire derült","Részben felhős","Borult","Köd","Szitálás","Ónos szitálás","Eső","Ónos eső",
       "Havazás","Hódara","Záporok","Hózáporok","Zivatar","Zivatar jégesővel"],
"ro": ["Senin","Predominant senin","Parțial noros","Acoperit","Ceață","Burniță","Burniță înghețată","Ploaie","Ploaie înghețată",
       "Ninsoare","Măzăriche","Averse de ploaie","Averse de ninsoare","Furtună","Furtună cu grindină"],
}

LANGS = ["de","en","fr","it","nl","sl","cs","pl","hu","ro"]
LANGNAMES = {"de":"Deutsch","en":"English","fr":"Français","it":"Italiano","nl":"Nederlands",
             "sl":"Slovenščina","cs":"Čeština","pl":"Polski","hu":"Magyar","ro":"Română"}
