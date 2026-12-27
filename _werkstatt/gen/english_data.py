# Daten der English Editions (von english.py und linkcheck.py genutzt).
N='Novels'; F='Nonfiction'
# (key, Titel, Untertitel, Autor, Bereich, Kurzbeschreibung)
# Quellen: Beschreibung.txt / EPUB-Metadaten in outputs/en/<KUERZEL>/; bei KARMA, LUCK, ORDER, BAD LUCK und
# The Game Never Stops gibt es keine Beschreibung.txt -> Übersetzung des deutschen Webseitentexts (catalog.BLURB).
EN=[
 ('karma','KARMA','A Novel','Konstanze Frey',N,'Primary school teacher Maggie Hollweg wants to make the world a little better, but her good deeds keep ending in chaos. Her suspicion: her karma works in reverse. A humorous small-town novel full of comedy and heart.'),
 ('luck','LUCK','A Novel','Konstanze Frey',N,'Manni Ackermann works at the lost-and-found office of a small town. As inexplicable coincidences pile up, everyone starts calling him the “Lucky Man”. A warm-hearted novel with gentle humor about kindness and the small encounters that change a life.'),
 ('order','ORDER','A Novel','Konstanze Frey',N,'Since the death of his wife, order has been Gerd Bollmann’s only reliable companion. But suddenly things and people stop keeping to what was agreed. A wise, warm-hearted novel about control, loss and letting go.'),
 ('bad-luck','BAD LUCK','A Novel','Konstanze Frey',N,'Rosi Diekmann has a plan for everything: spare keys, an emergency kit, smoke detectors. Until someone enters her life who sees possibilities wherever she sees risks. A warm-hearted novel about fear, control and life as a risk.'),
 ('manuscript','The Manuscript','','Evan J. Moore',N,'One rainy evening in Berlin, magazine editor Adrian Kessler finds a black notebook on the street. Soon afterward, handwritten pages describe his life with a precision that should be impossible. A quiet, hypnotic literary mystery about grief, memory, and what remains when the line between a story and reality begins to disappear.'),
 ('black-water','Black Water','','Juna Morel',N,'Lena Vargas is a ghostwriter in Vienna. When the reclusive investor Nikolaj Voss hires her to write his memoir, she travels to his estate in the Austrian mountains, where a small black lake lies among the firs. An atmospheric dark romance about control and trust, about what we hide and what we let someone see.'),
 ('game','The Game Never Stops','How Incentives Shape Societies — and Who Writes the Rules','Friedhelm Westerkamp',F,'Why do capable, well-meaning people so often produce outcomes nobody wanted? Friedhelm Westerkamp argues that the answer rarely lies in bad character, but in the rules of the game. Drawing on game theory, economics, psychology and political science, the book shows how incentive structures quietly steer behavior across society, and what it takes to rewrite the rules.'),
 ('beauty','Why Beauty Is Power','The Modern Art of Feminine Radiance and Impact','Katharina Bruns',F,'An honest look at beauty as a social force: how attractiveness shapes dating, friendships and the workplace, and which mechanisms run in the background that nobody names openly. Every chapter ends with a practical exercise.'),
 ('spirit','The Big Book of Spiritual Practice','','Leonard Kramer',F,'A workbook and reference guide for people who are searching but don’t want a doctrine. It keeps three things strictly apart: what research supports, what traditions teach, and what people report from their own experience. With 56 guided exercises and a 90-day integration program.'),
 ('psych','Psychology in Everyday Life','','Friedhelm Westerkamp',F,'A complete tour of the science of the human mind, written for curious readers rather than specialists. Forty chapters, from the brain, perception and memory to emotions, stress, relationships, sleep, work and aging, with an honest account of how the famous studies have held up.'),
 ('drugs','DRUGS','History, Effects, Addiction and Policy','Alessandro Noto',F,'A sober, fact-based account of psychoactive substances and their place in human history, from a thirteen-thousand-year-old brew to today’s synthetic opioids. With a reference lexicon of substances. Abridged English edition.'),
 ('body-cult','Body Cult','Scars, Ink and Identity','Samuel Dorn',F,'Long before people wrote, they began to change their skin. Body Cult follows this impulse across more than 100,000 years, from Stone Age body paint and the tattoos of Ötzi the Iceman to Polynesian tattooing, Japanese irezumi and modern body modification.'),
 ('astrology','ASTROLOGY','The Big Book of Zodiac Signs, Planets, Houses, and Your Personal Birth Chart','Vivian Dahl',F,'Your zodiac sign is only the first word of a much richer language. This book takes you from the basics to reading your own birth chart, step by step and without dogma, and is honest about what astrology is and isn’t.'),
 ('ai','Artificial Intelligence','Understand It. Use It. Shape It.','Friedhelm Westerkamp',F,'A clear, practical guide for beginners, professionals and businesses: what AI assistants actually do, how to write prompts that get results, and where AI saves real time and where it doesn’t. Revised and updated English edition.'),
 ('digital-exhaustion','Digital Exhaustion','How Constant Digital Stimulation Drains and Empties Us—and What We Can Really Do About It','Friedhelm Westerkamp',F,'Why do you feel exhausted after a day in which you did almost nothing? Friedhelm Westerkamp shows how the attention economy works, what it does to concentration, sleep and relationships, and how to win back attention and rest. Revised and updated English edition.'),
]
# --- Weitere 20 Titel, bei Google Play eingereicht (Werkstatt-Jobs google3, google4, google5, google-preis; Stand 08.11.2026) ---
# Titel/Untertitel/Autor aus den EPUB-Metadaten (PC: Dokumente\\740 Publishing\\Englisch\\*_EN.epub), Kurztext gekürzt aus *_Beschreibung.txt.
# Project Aurora, Between Light and Shadow, Kings of Ash: keine Beschreibung.txt -> Übersetzung des deutschen Webseitentexts.
EN+=[
 ('sicily','To Sicily','','Alessandro Noto',N,'Yoshi has everything, Jamie carries things he talks to no one about. Two twelve-year-olds meet in a fight on a basketball court and set off for Sicily without their parents, without a plan and with far too little money. A moving coming-of-age novel about friendship, family and the long road to the place you have been dreaming of.'),
 ('catastrophe','The Friendly Catastrophe','A Novel','Konstanze Frey',N,'Michelle Kirstensen can’t keep quiet. When something is wrong and everyone else nods along, she says so, politely, reasonably and with devastating consequences. Then she notices that behind many of her small town’s misfortunes stands the same charming man. A satirical novel about power, going along and civil courage.'),
 ('crown','Crown of Concrete','A Novel','Sandro Urban',N,'Robert grows up in a concrete housing estate on the edge of Hanover with nothing but a notebook full of rhymes. As the rapper Rodeo he climbs to gold records and sold-out arenas, and loses more with every step. A novel about the way up and the harder way back to yourself.'),
 ('maps','Where the Maps End','','Alessandro Noto',N,'Geologist Frank Kern follows an unexplained magnetic anomaly into the Tian Shan mountains of Kazakhstan and wakes up below a city that appears on no map. A novel about home, belief and the price of a single truth.'),
 ('aurora','Project Aurora','Do You Know Who You Are?','Judith Bahlmann',N,'Neuropsychologist Hannah Kordt leads a study on cognitive bias until inconsistencies appear: a wrong date, confidential files, people who know things about her life she never told anyone. A psychological thriller about memory, identity and control.'),
 ('kings','Kings of Ash','A Crime Novel','Evan J. Moore',N,'Milan Bakker grows up in the coal harbor of Novahaven, where the money never stretches far enough. At sixteen he delivers his first backpack, at twenty he meets the man who gives him recognition and access. From bottle collector to money launderer: a dark crime novel about power, money and betrayal.'),
 ('light-shadow','Between Light and Shadow','','Sandro Noto',N,'Emilia, daughter of one of Hamburg’s most influential families, flees an expensive dinner into the rain and meets Adrian in a pub in Hammerbrook. Something begins between them that should not be. Two worlds, one decision.'),
 ('blood-asphalt','Between Blood and Asphalt','A Sky Devils MC Novel','Juna Morel',N,'Roman has been the enforcer of the Sky Devils MC for eight years. Nora fixes engines and asks no questions she doesn’t need answered. When the club heads toward a fateful deal, Roman stands between the family he would sacrifice everything for and the woman who makes him doubt it all. A dark MC romance.'),
 ('jabari','Jabari','A Novel','Amari Diallo',N,'Jabari Omondi is eleven when he promises the rain he will one day buy his mother a real house. From reselling batteries in Kibera and a cramped repair workshop to a scholarship at the University of Nairobi: a novel about education, ambition and the courage to believe in a bigger future.'),
 ('coffee','Coffee','From the Ritual of Sufi Monks to a Global Commodity','Sandro Noto',F,'From a legend about dancing goats in the Ethiopian highlands and the Sufi monks of Yemen to the coffeehouses of the Enlightenment and today’s commodity exchanges: the improbable, contradictory history of the little brown bean in your cup.'),
 ('beer','Beer','From the Song of Ninkasi to Alcohol-Free Beer','Sandro Noto',F,'Nearly four thousand years ago, a Sumerian hymn to the goddess Ninkasi described how to brew beer. In 34 chapters this book follows beer from Mesopotamia and the monastery breweries to the Pilsner revolution, craft beer and alcohol-free beer.'),
 ('shamanism','SHAMANISM','The Big Book of Traditions, Rituals, Power Animals, and the Shamanic Journey','Vivian Dahl',F,'A drumbeat in the night and a world of very different people behind it. In 73 chapters Vivian Dahl travels through the history of shamanism and living traditions around the world, and explains the shamanic worldview, power animals and the shamanic journey.'),
 ('optimized','The Optimized Human','Testosterone, HGH, Peptides, Weight-Loss Injections, and the New Era of Self-Optimization','Victor Cross',F,'A critical, evidence-oriented history and analysis of human enhancement: from the first doping agents to testosterone, growth hormone, peptides, the GLP-1 revolution, nootropics and longevity protocols.'),
 ('human','What Is a Human Being?','Between Science, Consciousness, and the Question of Reality','Michael Rabenau',F,'Are we a chance product of matter that has become aware of itself, or something more? This book sets out materialism, dualism and idealism as fairly as their best advocates would and tests them against the evidence, from consciousness to free will and quantum physics.'),
 ('invisibility','Learned Invisibility','Why Most People Aren’t Shy, Just Out of Practice','Konstantin Reeder',F,'Most people who feel socially invisible are not shy by nature. Over the years they have learned a behavior that keeps them from standing out. It feels like character, but it is a habit, and habits can be changed.'),
 ('love','Is This Still Love?','A Compass for Women in Difficult Relationships','Friedhelm Westerkamp',F,'“Am I being too sensitive, or is something really wrong here?” This book gives a clear distinction to work with: normal relationship friction, unhealthy but changeable patterns, and toxic or abusive behavior.'),
 ('back-to-life','How I Found My Way Back to Life','An Honest Guide Through Grief, Pain, and the Quiet Return to Yourself','Clara Winter',F,'Not a set of instructions for healing and not a promise that everything will be fine again, but a companion through grief. In seventeen short chapters Clara Winter walks with you through what loss does to you and how it can be carried.'),
 ('fitness','The Big Fitness Book','From Beginner to Pro — Everything for Your Body','Alessandro Noto',F,'Fitness is a question of consistency, knowledge and patience. Training principles, the Big 5 compound lifts, complete plans for every level and the nutrition you need, in one book.'),
 ('gardening','The Big Book of Self-Sufficient Gardening','From Seed to Harvest — Everything for Your Garden','Alessandro Noto',F,'Grow your own vegetables, fruit and herbs, from the first seed to the harvest: soil, sowing, watering and fertilizing, companion planting and crop rotation, plus detailed plant profiles.'),
 ('emigrate','Emigrate, But Where To?','The Honest Compass to 15 Countries – Between Dream and Daily Life','Mika Solberg',F,'Most guides to emigrating say: just take the leap. This book says: look closely first. Fifteen countries compared honestly, with the Emigration Compass to find out which one fits your life fifty weeks a year, not two.'),
]
# --- Weitere 14 Titel, bei Google Play eingereicht am 14.11.2026 (Status „Kontoüberprüfung“, noch nicht im Shop) ---
# Titel/Untertitel/Autor aus den EPUB-Metadaten (PC: Dokumente\\740 Publishing\\Englisch\\*_EN.epub), Kurztext gekürzt aus *_Beschreibung.txt (nur Shoptext).
# Am selben Tag: The Game Never Stops mit neuer Beschreibung.txt und neuem Cover (Eintrag oben aktualisiert).
EN+=[
 ('second-emilia','The Second Emilia','A Novel','Judith Bahlmann',N,'Forensic evaluator Dr. Emilia von Hardenberg has one task: to assess Alexander Brenner, the former head of a private youth facility, and the methods he learned at a boarding school that officially no longer exists. The deeper she digs, the more the line blurs between professional curiosity and something far more personal. A psychological literary thriller about memory and repression.'),
 ('gardeners','The Gardeners of History','A Novel','Markus Wieland',N,'What if history isn’t only written, but made? A historian, a local journalist, a private investigator and a man who has quietly carried out assignments for twelve years follow four separate traces that all lead to the same place: an inconspicuous company in Frankfurt’s Westend. An atmospheric conspiracy thriller about power, manipulation and who decides what becomes history.'),
 ('beyond-sky','Beyond the Sky','A Novel','Leo Winter',N,'Four teenagers. An old shed. An idea bigger than their world. Over one long winter of Saturdays, Leon and his friends turn a brewery tank from the local junkyard into a spacecraft, and one early summer morning they climb inside. A warm, quietly told coming-of-age novel about curiosity, friendship and the courage to think bigger.'),
 ('theme-park','We’re Going to the Theme Park','A Novel','Tobias Kranz',N,'It was supposed to be an ordinary family day out. Then, over lunch at Fabelland, the tables begin to shake, and something beneath the park is awake. A horror thriller about a family that has forgotten how to talk to one another, and a single day that forces them to stay together or lose everything.'),
 ('addiction','Addiction','A Novel','Sandro Urban',N,'Marcel breaks into other people’s houses to pay for what he can no longer live without. Then one afternoon a homeowner comes home early, finds him on her stairs and does not scream. A quiet, unflinching novel about addiction, guilt and trust, about relapse and honesty, and about what it takes to get up again the next morning.'),
 ('colombia','The Hidden Side of Colombia','30 Places Off the Beaten Track','Mika Solberg',F,'Cartels or Caribbean beaches: this guide takes you to a third Colombia, the quiet, generous one. 30 places off the beaten track, from Mompox and the cloud forest of Minca to Caño Cristales and the whales of Nuquí, each with a practical toolkit, plus honest budgets, safety notes and itineraries of 7 to 30 days.'),
 ('peru','The Hidden Side of Peru','30 Places Off the Beaten Track','Mika Solberg',F,'Tell people you’re going to Peru, and they say: Machu Picchu, right? This guide is about everything else: 30 places off the beaten track, from Kuélap and Gocta to the Cordillera Blanca, Choquequirao and the Cotahuasi Canyon, with a practical toolkit for each, realistic budgets, altitude advice and itineraries.'),
 ('grown-up','Playing Grown-Up','Why the Child in Us Stays – and What It Really Means to Grow Up','Friedhelm Westerkamp',F,'You’re not too sensitive. You’re reacting the way you once learned to. Drawing on attachment research and developmental psychology, this book explains in plain language why old experiences still steer present-day reactions, and how to live with the child in us: to feel without being ruled, to set boundaries without guilt and to keep our curiosity.'),
 ('gen-algorithm','Generation Algorithm','How Algorithms, TikTok, and Social Media Are Changing the Way We Think','Friedhelm Westerkamp',F,'You think you decide what you see. Most of the time, the algorithm has already decided. From infinite scroll to an economy that treats attention as a raw material: a clear, balanced and well-sourced book about how the feed shapes our thinking, with concrete steps for parents, young people, schools and policymakers.'),
 ('piercing','The Piercing Academy','Your Path to Becoming a Body Piercer','Alessandro Noto',F,'A practical textbook for aspiring body piercers: legal basics and consent, history, pain and local anesthetics, hygiene and sterile technique, aftercare, materials, jewelry and tools, and an overview of ear, face, body and genital piercings, closing with the procedure step by step. Contains photographs of genital piercings. For readers aged 18 and over.'),
 ('delegation','The Delegation System','How to Finally Let Go as a Mom, Without Having to Do Everything Yourself','Alessandro Noto',F,'You’re not overwhelmed because you can’t do it. You’re overwhelmed because you’re carrying too much. A short, practical workbook for exhausted moms: what the mental load really is, the 5 traps almost every mom falls into, a clear 4-step plan, a Family Board template and a conversation guide for your partner.'),
 ('soccer','The Dark Side of Soccer','Scandals. Power. Money.','Jan Völker',F,'Everyone knows soccer. Hardly anyone knows what happens behind the opening whistle. Twenty-five true stories from seven decades of the world’s most popular sport, from the 1971 Bundesliga bribery scandal and Hillsborough to FIFA arrests and the 2022 World Cup in Qatar, each with a fact box and source notes.'),
 ('power-woman','Project Power Woman','Transforming Body, Mind, and Self-Confidence','Victor Cross',F,'Most women don’t lose themselves in one dramatic crisis, but one reasonable sacrifice at a time. A direct, practical system for getting back: strength training, nutrition and energy, sleep, cycle and hormones, charisma and self-confidence, focus and routines, closing with the Power Woman Code and a 30-day challenge.'),
 ('superhuman','Project Superhuman','Transforming Body, Mind, and Identity','Victor Cross',F,'Most men don’t grow weak overnight, but in small, reasonable steps. A direct, no-nonsense guide in five parts: mindset and discipline, training and recovery, nutrition, presence and self-confidence, focus, routines and mission, with training plans, a 7-day nutrition plan, a 30-day challenge and a 90-day roadmap.'),
]
# --- Weitere 7 Titel (Nachtrag 14.11.2026, Status wie oben: eingereicht, noch nicht im Shop) ---
EN+=[
 ('thailand','The Hidden Side of Thailand','30 Places Off the Beaten Track','Mika Solberg',F,'Isn’t Thailand completely overrun by now? Only where everyone goes. 30 places off the beaten track, from the mountain salt wells of Bo Kluea and the bamboo bridge of Su Tong Pae to the Mekong and the savanna of Koh Phra Thong, each with a practical toolkit, plus honest budgets, safety notes and itineraries of 7 to 30 days.'),
 ('vietnam','The Hidden Side of Vietnam','30 Places Off the Beaten Track','Mika Solberg',F,'Most people think of Vietnam as one of two pictures: the war, or Ha Long Bay. This guide is about everything in between: 30 places off the beaten track, from the valley of Du Gia and the Me Pia Pass to a night inside Hang En cave and the flooded forest of Tra Su, each with a practical toolkit, realistic budgets and itineraries.'),
 ('japan','The Hidden Side of Japan','30 Places Off the Beaten Track','Mika Solberg',F,'Tokyo, Kyoto, Osaka: this guide takes you to the other Japan. 30 places off the beaten track from north to south, from the islands of Rishiri and Rebun and Ginzan Onsen to Kōya-san, the Kumano Kodō, the Iya Valley and Yakushima, each with a practical toolkit, plus the unwritten rules, honest budgets and itineraries of 7 to 30 days.'),
 ('china','The Hidden Side of China','30 Places Off the Beaten Track','Mika Solberg',F,'The Great Wall, the Forbidden City, the Terracotta Army: this guide takes you to the other China. 30 places off the beaten track as one journey, from the Rainbow Mountains of Zhangye and Dunhuang along the Silk Road to the Tibetan highlands, Shaxi and the rice terraces of Yuanyang, each with a practical toolkit, routes and realistic budgets.'),
 ('mexico','The Hidden Side of Mexico','30 Places Off the Beaten Track','Mika Solberg',F,'Mexico is more than a beach behind a hotel wall or a headline. 30 places off the beaten track, from the Copper Canyon and the Cascada de Tamul to the Pueblos Mancomunados, the jungle city of Calakmul and the Lagoon of Seven Colors at Bacalar, each with a practical toolkit, plus safety without panic, realistic budgets and itineraries.'),
 ('ecuador','The Hidden Side of Ecuador','30 Places Off the Beaten Track','Mika Solberg',F,'Four worlds in one small country: volcanoes and crater lakes, cloud forests, the Amazon and the Pacific. 30 places off the beaten track, from Cuicocha and the Quilotoa Loop to Cajas, Cuyabeno and Isla Isabela, each with a practical toolkit, plus a detailed safety chapter, realistic budgets and itineraries.'),
 ('tolerance','In the Name of Tolerance','How Morality Becomes a Weapon','Theodor Brenner',F,'Are there things you think but don’t say? This book is about a diffuse social pressure that narrows the range of what can be said, and justifies itself with ideals of openness and tolerance. It describes mechanisms found on the left and the right, insists on the difference between criticism and annihilation, and makes the case for dissent as a democratic virtue.'),
]
# --- Nachtrag 15.11.2026: NOMEN (Der Schöpfer) und Those Who See Nothing … (Wer nichts sieht …) – bei Google angelegt, Konto noch in Prüfung ---
EN+=[
 ('nomen','NOMEN','A Novel','Markus Wieland',N,'His project has been cut, but robotics researcher Anselm Kroll doesn’t stop. In the basement of his late father’s house he secretly builds a machine that is meant to learn everything, not from data, but from attention. Nomen learns words, then people, then the white lie. Then one night it is gone. A quiet, haunting novel about creation, responsibility and trust.'),
 ('see-nothing','Those Who See Nothing …','A Crime Novel','Hanna Sedlak',N,'Twelve dead people and a graphic: that is all the year-end piece is supposed to be. Then journalist Nadja Schumacher notices that a dead man’s phone was used minutes before he died. A dark, character-driven crime novel told from many perspectives, about watching and being watched, loyalty and guilt.'),
]
# --- Nachtrag 15.11.2026 (Quelle: 04 Englisch\\Englisch\\*_Beschreibung.txt; fertig übersetzt, noch nicht im Shop) ---
EN+=[
 ('hidden-within','The Hidden Within Us','A Journey Through Spirituality, Mysticism, and the Great Mystery of Being Human','Michael Rabenau',F,'Is there something more? From the first graves and the shamans to Egypt, Eleusis and the Gnostics, to mystics, alchemists and Freemasons, and on to psychedelic research and near-death experiences: Michael Rabenau carefully separates what is documented, what remains disputed and what is legend. Neither a confession of faith nor a debunking, but an honest journey.'),
 ('lingering-doubt','Lingering Doubt','32 Mysterious Cases, Baffling Phenomena, and the Question of What Is Really Proven','Markus Wieland',F,'A phantom who never existed, three lighthouse keepers who vanish without a trace, the deaths at Dyatlov Pass: 32 baffling cases and phenomena, each told like a case file. At the end of every chapter, the Evidence Scale shows soberly what a piece of evidence proves and what it does not. For everyone who loves unsolved puzzles and still wants to know what has really been proven.'),
]
# --- Nachtrag 12.12.2026: 12 neue Titel, direkt im eigenen Shop (Quelle: Englisch/<Titel>/Beschreibung.txt; GTA: Übersetzung des deutschen Webseitentexts) ---
# „Why Beauty Is a Choice“ bleibt draußen: ältere Fassung von „Why Beauty Is Power“.
_P='30 Places Off the Beaten Track'
EN+=[
 ('gta','GRAND THEFT AUTO','The Story of a Video Game Legend','Niklas Stone',F,'How Grand Theft Auto came about, reinvented gaming with GTA III and grew into one of the biggest brands in entertainment. It covers the controversies, the violence debate, the psychology of its appeal, GTA Online and what GTA VI changes. An unofficial nonfiction book, independent of Rockstar Games and Take-Two Interactive.'),
 ('window','The Window','A Science Fiction Thriller','Leo Winter',N,'Rafi Voss is seventeen, a physics prodigy, and finds a pattern in his data that shouldn’t exist. It answers. Eighteen years ago a doctoral student worked in the same basement room, opened a window into another world and never came back. Now the window is opening again.'),
 ('door','The Door Behind the Wardrobe','The Subterra Chronicles, Book 1','Leo Winter',N,'Something is knocking in the cellar of Great-Uncle Bertold’s crooked old house. Behind a warm black wardrobe, twelve-year-old Felix, his fearless little sister Lina and their neighbor Mira find the way down to Subterra, a glowing world deep underground. A fantasy adventure for ages 10 and up.'),
 ('rituals','RITUALS','The Big Book of Magic, Spells, Customs, and Your Own Ritual','Vivian Dahl',F,'191 rituals to try yourself, each marked as handed down, modern or newly designed, and between them the real history of magic: curse tablets, witch trials, living traditions and what research says about why magic feels so real. At the end you design a ritual of your own.'),
 ('brazil','The Hidden Side of Brazil',_P,'Mika Solberg',F,'Copacabana, Carnival, Iguaçu? This guide is about the other Brazil: an island where police officers ride water buffalo, a forest that sinks ten meters underwater every year, a spring where you can’t sink. 30 places from the Amazon to the far south, with costs, safety notes and itineraries.'),
 ('canada','The Hidden Side of Canada',_P,'Mika Solberg',F,'Beyond Lake Louise and Niagara Falls: Gaelic fiddle tunes on Cape Breton, singing belugas in Hudson Bay, a gold-rush town under the midnight sun. 30 places from Newfoundland to Nunavut, with costs, advice on bears, tides and wildfire, and itineraries from one week to a month.'),
 ('greece','The Hidden Side of Greece',_P,'Mika Solberg',F,'Not Santorini and not the Acropolis: stone villages above the Vikos Gorge, pelicans on the Prespa Lakes, a steaming crater you can walk across and a village on Crete that no road has ever reached. 30 places from the northwest to the islands, with costs, ferry advice and itineraries.'),
 ('indonesia','The Hidden Side of Indonesia',_P,'Mika Solberg',F,'“Oh, Bali?” This guide is about everything else in a country of more than 17,000 islands: cone-shaped houses in a cloud forest on Flores, stone guardians in the rice fields of Sulawesi, the nutmeg island once traded for Manhattan. 30 places, with costs, safety notes and itineraries.'),
 ('italy','The Hidden Side of Italy',_P,'Mika Solberg',F,'A Samnite theater on a mountainside, lentil fields in stripes of red and blue, the last bears of the Apennines and an island where they speak an old Genoese dialect. 30 places from the Valle Maira to Pantelleria and Carloforte, with costs, safety notes and a route without a car.'),
 ('spain','The Hidden Side of Spain',_P,'Mika Solberg',F,'Slate villages where twenty people spend the winter, wild brown bears, a desert near the Ebro and an island where people talk across ravines by whistling. 30 places from the Ribeira Sacra to El Hierro, with costs, safety notes and a route without a car.'),
 ('turkey','The Hidden Side of Turkey',_P,'Mika Solberg',F,'A temple of Athena above a lake that was once a sea, wooden mosques with painted ceilings, tea gardens above the clouds and a ruined city on the edge of a gorge. 30 places from Edirne to Lake Van, with costs, the laws visitors need to know and itineraries.'),
 ('usa','The Hidden Side of the USA',_P,'Mika Solberg',F,'A fishing village where the country sees the sun rise first, a juke joint in the Mississippi Delta, the dark skies of Nevada and a copper mine in Alaska that the road doesn’t quite reach. 30 places from Maine to Hawaii, with costs, the 2026 park fees and itineraries from one week to a month.'),
]
GPLAY={k:'' for k,*_ in EN}
# Geprüft am 05.12.2026 (Titel und Autor auf der Google-Play-Seite; optimized dort als „Viktor Cross“ geschrieben).
# Noch nicht bei Google Play: hidden-within, lingering-doubt -> bleiben „Coming soon“.
GPLAY['addiction']='https://play.google.com/store/books/details?id=sDMtEgAAQBAJ'
GPLAY['ai']='https://play.google.com/store/books/details?id=9sUoEgAAQBAJ'
GPLAY['astrology']='https://play.google.com/store/books/details?id=-sUoEgAAQBAJ'
GPLAY['aurora']='https://play.google.com/store/books/details?id=5eIoEgAAQBAJ'
GPLAY['back-to-life']='https://play.google.com/store/books/details?id=008pEgAAQBAJ'
GPLAY['bad-luck']='https://play.google.com/store/books/details?id=dJwoEgAAQBAJ'
GPLAY['beauty']='https://play.google.com/store/books/details?id=YKMoEgAAQBAJ'
GPLAY['beer']='https://play.google.com/store/books/details?id=4U8pEgAAQBAJ'
GPLAY['beyond-sky']='https://play.google.com/store/books/details?id=fDMtEgAAQBAJ'
GPLAY['black-water']='https://play.google.com/store/books/details?id=68UoEgAAQBAJ'
GPLAY['blood-asphalt']='https://play.google.com/store/books/details?id=cy8pEgAAQBAJ'
GPLAY['body-cult']='https://play.google.com/store/books/details?id=0sEoEgAAQBAJ'
GPLAY['catastrophe']='https://play.google.com/store/books/details?id=1U8pEgAAQBAJ'
GPLAY['china']='https://play.google.com/store/books/details?id=MRItEgAAQBAJ'
GPLAY['coffee']='https://play.google.com/store/books/details?id=YS0pEgAAQBAJ'
GPLAY['colombia']='https://play.google.com/store/books/details?id=rRItEgAAQBAJ'
GPLAY['crown']='https://play.google.com/store/books/details?id=308pEgAAQBAJ'
GPLAY['delegation']='https://play.google.com/store/books/details?id=CkMtEgAAQBAJ'
GPLAY['digital-exhaustion']='https://play.google.com/store/books/details?id=PsYoEgAAQBAJ'
GPLAY['drugs']='https://play.google.com/store/books/details?id=tb4oEgAAQBAJ'
GPLAY['ecuador']='https://play.google.com/store/books/details?id=aGItEgAAQBAJ'
GPLAY['emigrate']='https://play.google.com/store/books/details?id=Uy8pEgAAQBAJ'
GPLAY['fitness']='https://play.google.com/store/books/details?id=608pEgAAQBAJ'
GPLAY['game']='https://play.google.com/store/books/details?id=3mMoEgAAQBAJ'
GPLAY['gardeners']='https://play.google.com/store/books/details?id=bDMtEgAAQBAJ'
GPLAY['gardening']='https://play.google.com/store/books/details?id=xCspEgAAQBAJ'
GPLAY['gen-algorithm']='https://play.google.com/store/books/details?id=VjMtEgAAQBAJ'
GPLAY['grown-up']='https://play.google.com/store/books/details?id=FR8tEgAAQBAJ'
GPLAY['human']='https://play.google.com/store/books/details?id=6U8pEgAAQBAJ'
GPLAY['invisibility']='https://play.google.com/store/books/details?id=KCspEgAAQBAJ'
GPLAY['jabari']='https://play.google.com/store/books/details?id=HS4pEgAAQBAJ'
GPLAY['japan']='https://play.google.com/store/books/details?id=wQQtEgAAQBAJ'
GPLAY['karma']='https://play.google.com/store/books/details?id=03QoEgAAQBAJ'
GPLAY['kings']='https://play.google.com/store/books/details?id=p9coEgAAQBAJ'
GPLAY['light-shadow']='https://play.google.com/store/books/details?id=UOooEgAAQBAJ'
GPLAY['love']='https://play.google.com/store/books/details?id=2U8pEgAAQBAJ'
GPLAY['luck']='https://play.google.com/store/books/details?id=gJsoEgAAQBAJ'
GPLAY['manuscript']='https://play.google.com/store/books/details?id=8sUoEgAAQBAJ'
GPLAY['maps']='https://play.google.com/store/books/details?id=Yy8pEgAAQBAJ'
GPLAY['mexico']='https://play.google.com/store/books/details?id=QxItEgAAQBAJ'
GPLAY['nomen']='https://play.google.com/store/books/details?id=8VgyEgAAQBAJ'
GPLAY['optimized']='https://play.google.com/store/books/details?id=RS8pEgAAQBAJ'
GPLAY['order']='https://play.google.com/store/books/details?id=tqAoEgAAQBAJ'
GPLAY['peru']='https://play.google.com/store/books/details?id=BR8tEgAAQBAJ'
GPLAY['piercing']='https://play.google.com/store/books/details?id=6jMtEgAAQBAJ'
GPLAY['power-woman']='https://play.google.com/store/books/details?id=skQtEgAAQBAJ'
GPLAY['psych']='https://play.google.com/store/books/details?id=jb4oEgAAQBAJ'
GPLAY['second-emilia']='https://play.google.com/store/books/details?id=vx8tEgAAQBAJ'
GPLAY['see-nothing']='https://play.google.com/store/books/details?id=-1gyEgAAQBAJ'
GPLAY['shamanism']='https://play.google.com/store/books/details?id=Sy0pEgAAQBAJ'
GPLAY['sicily']='https://play.google.com/store/books/details?id=104pEgAAQBAJ'
GPLAY['soccer']='https://play.google.com/store/books/details?id=KEMtEgAAQBAJ'
GPLAY['spirit']='https://play.google.com/store/books/details?id=gb4oEgAAQBAJ'
GPLAY['superhuman']='https://play.google.com/store/books/details?id=20QtEgAAQBAJ'
GPLAY['thailand']='https://play.google.com/store/books/details?id=AwQtEgAAQBAJ'
GPLAY['theme-park']='https://play.google.com/store/books/details?id=njMtEgAAQBAJ'
GPLAY['tolerance']='https://play.google.com/store/books/details?id=nmEtEgAAQBAJ'
GPLAY['vietnam']='https://play.google.com/store/books/details?id=XgwtEgAAQBAJ'
# Draft2Digital (Apple Books, Kobo, Barnes & Noble, Bibliotheken …): Universal Book Link je Titel, sobald live.
# 19.12.2026: laut Partner Center (Verlagskonto) „Online bei Google Play“
GPLAY['usa']='https://play.google.com/store/books/details?id=nPJBEgAAQBAJ'
GPLAY['spain']='https://play.google.com/store/books/details?id=5eVBEgAAQBAJ'
GPLAY['italy']='https://play.google.com/store/books/details?id=leNBEgAAQBAJ'
GPLAY['lingering-doubt']='https://play.google.com/store/books/details?id=ITc9EgAAQBAJ'
GPLAY['door']='https://play.google.com/store/books/details?id=Ezc9EgAAQBAJ'
GPLAY['hidden-within']='https://play.google.com/store/books/details?id=0o05EgAAQBAJ'
GPLAY['rituals']='https://play.google.com/store/books/details?id=z3A5EgAAQBAJ'
GPLAY['gta']='https://play.google.com/store/books/details?id=Uh01EgAAQBAJ'
# Universal Book Links aus dem D2D-Konto, Stand 19.12.2026 (nur Titel, deren books2read-Seite schon live ist; SHAMANISM folgt).
D2D={'addiction':'https://books2read.com/u/zpDaJZ', 'astrology':'https://books2read.com/u/JKxEQe', 'bad-luck':'https://books2read.com/u/P16XKl', 'blood-asphalt':'https://books2read.com/u/WKjoO1', 'black-water':'https://books2read.com/u/gK96a6', 'crown':'https://books2read.com/u/5O2MA1', 'drugs':'https://books2read.com/u/neZWDe', 'karma':'https://books2read.com/u/AgkYYA', 'kings':'https://books2read.com/u/Or1aBW', 'luck':'https://books2read.com/u/P16K8Y', 'nomen':'https://books2read.com/u/dK56pO', 'order':'https://books2read.com/u/WKjdlW', 'aurora':'https://books2read.com/u/MG1xGv', 'psych':'https://books2read.com/u/GM8d7d', 'gardening':'https://books2read.com/u/XgBOD7', 'spirit':'https://books2read.com/u/DAXWJP', 'catastrophe':'https://books2read.com/u/YRBA6d', 'gardeners':'https://books2read.com/u/7kMgZg', 'manuscript':'https://books2read.com/u/5O2klw', 'piercing':'https://books2read.com/u/5O2JAp', 'second-emilia':'https://books2read.com/u/rgZXoz', 'see-nothing':'https://books2read.com/u/P16gqA', 'sicily':'https://books2read.com/u/K90OdE'}
# Laufband oben auf en/: keine Verkaufszahlen vorhanden, daher KEIN „Bestseller“/„popular“,
# sondern „Featured English Editions“. Sandro pflegt die Liste selbst (Schlüssel aus EN, gewünschte Reihenfolge).
EN_FEATURED=['karma','crown','coffee','sicily','jabari','astrology','drugs','manuscript','black-water','psych','beauty','luck','game','spirit','body-cult','ai','digital-exhaustion','order','bad-luck']  # z. B. GPLAY['karma']='https://play.google.com/store/books/details?id=...'
# Geprüft am 27.12.2026 (Titel, Autor und Preis auf der Google-Play-Seite).
GPLAY['brazil']='https://play.google.com/store/books/details?id=Xb9GEgAAQBAJ'
GPLAY['canada']='https://play.google.com/store/books/details?id=ub9GEgAAQBAJ'
GPLAY['greece']='https://play.google.com/store/books/details?id=EMBGEgAAQBAJ'
GPLAY['indonesia']='https://play.google.com/store/books/details?id=bsBGEgAAQBAJ'
GPLAY['turkey']='https://play.google.com/store/books/details?id=psBGEgAAQBAJ'
