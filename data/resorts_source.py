# -*- coding: utf-8 -*-
"""Quellliste der Alpen-Skigebiete, nach Land und Region.

Die Koordinaten holt geocode.py von der Open-Meteo-Ortssuche und prueft sie
gegen Land und Alpen-Bounding-Box. Eintraege koennen (Name, Suchbegriff) sein,
wenn der Anzeigename nicht geocodierbar ist.
"""

RESORTS = {
("AT", "Tirol"): [
  "Ischgl", "Sölden", "St. Anton am Arlberg", "Kitzbühel", "Mayrhofen",
  ("Hintertux", "Tux Tirol"), "Serfaus", "Fiss", "Ladis", "Obergurgl", "Hochgurgl",
  "Seefeld in Tirol", "Kühtai", ("Axamer Lizum", "Axams"), ("Stubaital", "Neustift im Stubaital"),
  "Zell am Ziller", "Gerlos", "Fügen", "Alpbach", "Westendorf", "Brixen im Thale",
  ("Söll", "Söll Tirol"), "Ellmau", "Going am Wilden Kaiser", "St. Johann in Tirol",
  "Fieberbrunn", "Waidring", "Lermoos", "Ehrwald", "Biberwier", "Reutte",
  "Nauders", "Galtür", "Kappl", ("See im Paznaun", "See Paznaun"), "Landeck", "Imst",
  ("Hochoetz", "Oetz"), ("Niederau", "Wildschönau"), "Kirchberg in Tirol", "Jochberg",
  "Pertisau", "Achenkirch", "Steinach am Brenner", "Matrei in Osttirol", "Lienz",
  "St. Jakob in Defereggen", "Kals am Großglockner", "Sillian", "Obertilliach",
],
("AT", "Salzburg"): [
  "Saalbach-Hinterglemm", "Zell am See", "Kaprun", "Bad Gastein", "Bad Hofgastein",
  "Dorfgastein", "Obertauern", "Flachau", "Wagrain", "St. Johann im Pongau",
  ("Zauchensee", "Altenmarkt im Pongau"), "Radstadt", "Filzmoos", "Mühlbach am Hochkönig",
  "Maria Alm", "Leogang", "Saalfelden", "Rauris", "Großarl", "Lofer", "Abtenau",
  "Krimml", "Neukirchen am Großvenediger", "Mittersill", "Werfenweng", "Eben im Pongau",
],
("AT", "Vorarlberg"): [
  "Lech", "Zürs", "Warth", "Schröcken", "Damüls", "Mellau", "Brand", "Bürserberg",
  "Gargellen", "St. Gallenkirch", "Schruns", "Tschagguns", "Gaschurn", "Partenen",
  "Bezau", "Au", "Schoppernau", "Schwarzenberg", "Sonntag", "Riezlern",
],
("AT", "Steiermark"): [
  "Schladming", "Ramsau am Dachstein", ("Hauser Kaibling", "Haus im Ennstal"),
  ("Reiteralm", "Pichl Schladming"), ("Kreischberg", "Sankt Georgen ob Murau"),
  "Turracher Höhe", ("Lachtal", "Schönberg-Lachtal"), ("Präbichl", "Vordernberg"),
  ("Stuhleck", "Spital am Semmering"), ("Riesneralm", "Donnersbachwald"),
  "Tauplitz", ("Loser", "Altaussee"), "Mariazell", "Murau",
],
("AT", "Kärnten"): [
  ("Nassfeld", "Hermagor"), "Bad Kleinkirchheim", ("Gerlitzen", "Treffen am Ossiacher See"),
  ("Mölltaler Gletscher", "Flattach"), ("Ankogel", "Mallnitz"), "Katschberg",
  "Heiligenblut", ("Goldeck", "Spittal an der Drau"), "Weissensee",
  ("Dreiländereck", "Arnoldstein"), ("Koralpe", "Wolfsberg Kärnten"), "Hochrindl",
],
("AT", "Niederösterreich"): [
  ("Annaberg", "Annaberg Niederösterreich"), ("Lackenhof am Ötscher", "Lackenhof"),
  ("Hochkar", "Göstling an der Ybbs"), "Mönichkirchen", ("Gemeindealpe", "Mitterbach am Erlaufsee"),
  ("Unterberg", "Pernitz"), ("Zauberberg Semmering", "Semmering"), "St. Corona am Wechsel",
  ("Schneeberg", "Puchberg am Schneeberg"), ("Jauerling", "Maria Laach am Jauerling"),
],
("AT", "Oberösterreich"): [
  "Hinterstoder", ("Wurzeralm", "Spital am Pyhrn"), ("Dachstein West", "Gosau"),
  ("Krippenstein", "Obertraun"), ("Feuerkogel", "Ebensee"), ("Kasberg", "Grünau im Almtal"),
  "Hochficht", "Windischgarsten",
],
("CH", "Wallis"): [
  "Zermatt", "Saas-Fee", "Verbier", "Crans-Montana", "Nendaz", "Veysonnaz",
  "Grimentz", "Zinal", "Grächen", "Bettmeralp", "Riederalp", "Fiesch", "Leukerbad",
  "Anzère", "Ovronnaz", "Champéry", "Les Crosets", "Morgins", "Saas-Grund", "Blatten",
],
("CH", "Graubünden"): [
  "Davos", "Klosters", "St. Moritz", "Pontresina", "Arosa", "Lenzerheide", "Laax",
  "Flims", "Scuol", "Samnaun", "Savognin", "Disentis", "Sedrun", "Splügen",
  "Zuoz", "Bivio", "Andeer", "Valbella",
],
("CH", "Berner Oberland"): [
  "Grindelwald", "Wengen", "Mürren", "Lauterbrunnen", "Adelboden", "Lenk",
  "Gstaad", "Saanenmöser", "Zweisimmen", "Kandersteg", "Meiringen", "Hasliberg",
  "Beatenberg", "Grimmialp",
],
("CH", "Zentralschweiz"): [
  "Engelberg", "Andermatt", "Melchsee-Frutt", "Sörenberg", "Stoos", "Hoch-Ybrig",
  "Klewenalp", "Rigi", "Titlis", "Brunni",
],
("CH", "Waadt und Freiburg"): [
  "Villars-sur-Ollon", "Les Diablerets", "Leysin", "Château-d'Oex", "Charmey",
  "Moléson", "Les Paccots", "Sainte-Croix",
],
("CH", "Ostschweiz"): [
  "Flumserberg", ("Pizol", "Wangs"), "Braunwald", "Elm", "Wildhaus", "Unterwasser",
  "Amden", "Toggenburg",
],
("CH", "Tessin"): [ "Airolo", "Bosco Gurin", "Carì", ],
("FR", "Savoie"): [
  "Tignes", "Val-d'Isère", "Courchevel", "Méribel", "Val Thorens", "Les Menuires",
  "Saint-Martin-de-Belleville", "La Plagne", "Les Arcs", "Bourg-Saint-Maurice",
  "La Rosière", "Sainte-Foy-Tarentaise", "Valmorel", "Les Saisies", "Valloire",
  "Valmeinier", "Val Cenis", "Aussois", "La Norma", "Valfréjus", "Bonneval-sur-Arc",
  "La Toussuire", "Le Corbier", "Saint-Sorlin-d'Arves", "Albiez-Montrond", "Peisey-Nancroix",
],
("FR", "Haute-Savoie"): [
  "Chamonix-Mont-Blanc", "Les Houches", "Argentière", "Megève", "Combloux",
  "Saint-Gervais-les-Bains", "Les Contamines-Montjoie", "La Clusaz", "Le Grand-Bornand",
  "Flaine", "Les Carroz", "Morillon", "Samoëns", "Avoriaz", "Morzine", "Les Gets",
  "Châtel", "Abondance", "La Chapelle-d'Abondance", "Saint-Jean-d'Aulps", "Praz-sur-Arly",
  "Notre-Dame-de-Bellecombe", "Manigod", "Le Reposoir",
],
("FR", "Isère"): [
  "L'Alpe d'Huez", "Les Deux Alpes", "Vaujany", "Oz-en-Oisans", "Villard-Reculas",
  "Chamrousse", "Villard-de-Lans", "Autrans", "Lans-en-Vercors", "Gresse-en-Vercors",
  "Les Sept Laux", "Corrençon-en-Vercors",
],
("FR", "Hautes-Alpes und Süden"): [
  ("Serre Chevalier", "Saint-Chaffrey"), "Montgenèvre", "Puy-Saint-Vincent", "Vars",
  "Risoul", "Orcières", "Superdévoluy", "Les Orres", "Pra-Loup", "Le Sauze",
  "Isola 2000", "Auron", "Valberg", "Saint-Véran", "Ceillac", "Briançon",
],
("IT", "Südtirol"): [
  "Corvara", "Colfosco", "La Villa", "San Cassiano", "Badia", "Ortisei", "Santa Cristina",
  "Selva di Val Gardena", "Castelrotto", ("Kronplatz", "Brunico"), "San Vigilio di Marebbe",
  "Sesto", "San Candido", "Dobbiaco", "Solda", "Senales", "Merano 2000", "Racines",
  "Vipiteno", "Campo Tures", "Valle Aurina", "Rio Pusteria", "Bressanone", "Obereggen",
  "Nova Levante", "Nova Ponente", "San Martino in Badia",
],
("IT", "Trentino"): [
  "Madonna di Campiglio", "Pinzolo", "Folgarida", "Marilleva", "Andalo",
  "Fai della Paganella", "Cavalese", "Predazzo", "Canazei", "Campitello di Fassa",
  "Moena", "Vigo di Fassa", "Pozza di Fassa", "San Martino di Castrozza", "Passo Rolle",
  "Folgaria", "Lavarone", "Passo del Tonale", "Pejo", "Monte Bondone",
],
("IT", "Aostatal"): [
  "Courmayeur", "Breuil-Cervinia", "Valtournenche", "La Thuile", "Pila", "Champoluc",
  "Gressoney-La-Trinité", "Gressoney-Saint-Jean", "Cogne", "Champorcher", "Aosta",
],
("IT", "Piemont"): [
  "Sestriere", "Sauze d'Oulx", "Bardonecchia", "Claviere", "Pragelato", "Limone Piemonte",
  "Prato Nevoso", "Artesina", "Macugnaga", "Alagna Valsesia", "Oulx", "Cesana Torinese",
],
("IT", "Lombardei"): [
  "Livigno", "Bormio", "Santa Caterina Valfurva", "Aprica", "Chiesa in Valmalenco",
  "Ponte di Legno", "Madesimo", "Foppolo", "Montecampione", "Temù",
],
("IT", "Venetien und Friaul"): [
  "Cortina d'Ampezzo", "Arabba", "Alleghe", "Falcade", "Auronzo di Cadore", "Misurina",
  "Sappada", "Tarvisio", "Sella Nevea", "Forni di Sopra", ("Zoncolan", "Ravascletto"),
  "Piancavallo", "Asiago", "Recoaro Terme",
],
("DE", "Bayern"): [
  "Garmisch-Partenkirchen", "Grainau", "Oberstdorf", "Bad Hindelang", "Balderschwang",
  "Bolsterlang", "Ofterschwang", "Oberstaufen", "Pfronten", "Nesselwang",
  "Reit im Winkl", "Ruhpolding", "Inzell", ("Jenner", "Schönau am Königssee"),
  "Lenggries", "Spitzingsee", "Bayrischzell", "Mittenwald", "Oberammergau",
  "Berchtesgaden", "Kreuth", "Rottach-Egern",
],
("SI", "Slowenien"): [
  "Kranjska Gora", ("Vogel", "Bohinj"), ("Krvavec", "Cerklje na Gorenjskem"), "Rogla",
  ("Mariborsko Pohorje", "Maribor"), "Cerkno", ("Kope", "Slovenj Gradec"),
  ("Golte", "Mozirje"), ("Kanin", "Bovec"), "Soriška Planina", ("Stari Vrh", "Škofja Loka"),
],
("LI", "Liechtenstein"): [ ("Malbun", "Triesenberg"), ],
}
