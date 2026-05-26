from __future__ import annotations

import random
import sys
import textwrap
from dataclasses import dataclass, field


ASCII_TABLE = str.maketrans(
    {
        "ą": "a",
        "ć": "c",
        "ę": "e",
        "ł": "l",
        "ń": "n",
        "ó": "o",
        "ś": "s",
        "ż": "z",
        "ź": "z",
        "Ą": "A",
        "Ć": "C",
        "Ę": "E",
        "Ł": "L",
        "Ń": "N",
        "Ó": "O",
        "Ś": "S",
        "Ż": "Z",
        "Ź": "Z",
    }
)


def L(pl: str, en: str) -> dict[str, str]:
    return {"pl": pl, "en": en}


TEXTS = {
    "pl": {
        "app_title": "RETRO-TECH EXPEDITION // ASTRA ROVER",
        "language_prompt": "Wybierz język / Choose language [1-PL, 2-EN] (domyślnie 1): ",
        "language_invalid": "PL: Wpisz 1 albo 2. / EN: Type 1 or 2.",
        "language_changed": "Język przełączony.",
        "charset_changed": "Awaryjny tryb znaków został przełączony.",
        "intro_1": "Witaj w kabinie łazika. Przed tobą duże sektory Marsa, Europy i Wenus opisane współrzędnymi 2D.",
        "intro_2": "Nie ma mapy graficznej. Cała wyprawa jest opisana tekstowo w terminalu: pozycje, ruchy, zasoby i zdarzenia.",
        "intro_3": "Terminal pamięta SUNCOIN, ekwipunek, umiejętności, reputację i decyzje, które później trafią do raportu.",
        "rules_title": "ZASADY DLA NOWEGO GRACZA",
        "rule_1": "1. Masz dotrzeć do celu, zanim skończy się energia. Dłuższe misje mają też limit kroków.",
        "rule_2": "2. N/S/E/W to ostrożny ruch po jednym polu. DRIVE lub JEDZ pozwala przejechać łazikiem do znanej lokacji.",
        "rule_3": "3. HELP, SCAN i ATLAS mówią, co możesz zrobić teraz i dokąd warto jechać.",
        "rule_4": "4. Rozmawiaj z postaciami: część odpowiedzi pojawia się dopiero dzięki umiejętnościom, reputacji albo przedmiotom.",
        "rule_5": "5. Po pierwszym ruchu Erazm podpowie, gdzie szukać pomocy, sklepu i bezpiecznej trasy.",
        "review_title": "NA DOBRY POCZĄTEK",
        "review_1": "Pierwszy raz? Wybierz Trening Erazma (zalecany) i zostaw domyślne ustawienia Enterem.",
        "review_2": "Po starcie spróbuj: SHOP, 1, TALK, 1, 1, ATLAS, DRIVE, 1, SCAN, INV, SKILLS, QUIT.",
        "review_3": "W ten sposób szybko zobaczysz handel, dialog z efektem, sektor 2D, przejazd, skan, ekwipunek, umiejętności i raport.",
        "setup_title": "KONFIGURACJA MISJI",
        "setup_hint": "Ustaw sektor planety, start, zasoby, cel i poziom trudności. Enter zostawia polecane wartości. Domyślny sektor ma 100 x 100 pól.",
        "profile_title": "WYBÓR TYPU WYPRAWY",
        "profile_hint": "Wybierz scenariusz. Potem możesz poprawić wszystkie ważne parametry.",
        "prompt_profile": "Typ wyprawy [1-trening, 2-trzy planety, 3-Europa, 4-Wenus]",
        "prompt_name": "Nazwa wyprawy / łazika",
        "prompt_width": "Szerokość sektora planety",
        "prompt_height": "Wysokość sektora planety",
        "prompt_start_planet": "Planeta startowa [1-Mars, 2-Europa, 3-Wenus]",
        "prompt_goal_planet": "Planeta celu [1-Mars, 2-Europa, 3-Wenus]",
        "prompt_start_location": "Lokacja startowa",
        "prompt_goal_location": "Lokacja celu",
        "prompt_start_x": "Start X",
        "prompt_start_y": "Start Y",
        "prompt_goal_x": "Cel X",
        "prompt_goal_y": "Cel Y",
        "prompt_energy": "Początkowa energia",
        "prompt_difficulty": "Poziom trudności [1-łatwy zalecany, 2-normalny, 3-trudny]",
        "prompt_specialty": "Specjalizacja załogi [1-nawigator, 2-mechanik, 3-dyplomata, 4-zwiadowca]",
        "prompt_seed": "Seed losowości, pusty = losowy",
        "default_name": "Astra-7",
        "invalid_number": "To nie jest poprawna liczba całkowita. Spróbuj ponownie.",
        "invalid_range": "Wartość musi być w zakresie {min_value}..{max_value}.",
        "invalid_choice": "Nie rozpoznano wyboru. Wpisz jedną z opcji: {choices}.",
        "empty_text": "Pusta wartość zastąpiona domyślną: {default}.",
        "goal_same_as_start": "Cel nie może być taki sam jak start na tej samej planecie.",
        "mission_title": "START WYPRAWY",
        "mission_profile": "Typ wyprawy",
        "mission_name": "Nazwa",
        "world_size": "Sektor planety",
        "sector_units": "pól",
        "world_scale": "Skala fabularna",
        "world_scale_value": "jeden punkt to kilka kilometrów trasy",
        "world_bounds": "Granice",
        "start_position": "Start",
        "goal_position": "Cel",
        "start_location_hint": "Lokacja startowa",
        "start_actions": "Na starcie możesz wpisać",
        "difficulty": "Trudność",
        "specialty": "Specjalizacja",
        "energy": "Energia",
        "max_steps": "Limit kroków",
        "step_limit_note": "Limit kroków zależy od odległości do celu, rozmiaru sektora i poziomu trudności.",
        "seed": "Seed",
        "start_kit": "Pakiet startowy",
        "score_rules": "Wynik liczy sukces, energię, SUNCOIN, umiejętności, reputację i odwiedzone miejsca. Kroki oraz szkody obniżają wynik.",
        "commands_title": "KOMENDY",
        "commands": "HELP/POMOC podpowiedź, N/S/E/W ruch po jednym polu, DRIVE/JEDZ szybki przejazd, SCAN, ATLAS, INV, SKILLS, TALK, SHOP, REST, TRAVEL, LANG, ASCII, QUIT",
        "turn_prompt": "Co robimy w kroku {step}? ",
        "unknown_command": "Tego terminal nie rozumie. Wpisz HELP, N/S/E/W, DRIVE, SCAN, ATLAS, INV, SKILLS, TALK, SHOP, REST, TRAVEL, LANG, ASCII albo QUIT.",
        "none": "brak",
        "yes": "tak",
        "no": "nie",
        "back": "wróć",
        "action_N": "ruch na północ",
        "action_S": "ruch na południe",
        "action_E": "ruch na wschód",
        "action_W": "ruch na zachód",
        "action_SCAN": "skan otoczenia",
        "action_ATLAS": "atlas tekstowy",
        "action_INV": "sprawdzenie ekwipunku",
        "action_SKILLS": "sprawdzenie umiejętności",
        "action_TALK": "rozmowa z postacią",
        "action_SHOP": "handel lub usługi",
        "action_REST": "odpoczynek",
        "action_TRAVEL": "podróż międzyplanetarna",
        "action_DRIVE": "przejazd łazikiem",
        "action_LANG": "zmiana języka",
        "action_ASCII": "awaryjna zmiana znaków",
        "action_HELP": "sprawdzenie podpowiedzi",
        "action_QUIT": "przerwanie wyprawy",
        "step_title": "KROK {step}",
        "step_action": "Akcja",
        "step_position": "Pozycja",
        "step_energy": "Energia",
        "step_money": "SUNCOIN",
        "step_element": "Co napotkano",
        "step_event": "Co się wydarzyło",
        "step_explain": "Co to zmieniło",
        "planet": "Planeta",
        "location": "Lokacja",
        "money": "SUNCOIN",
        "inventory_title": "EKWIPUNEK ŁAZIKA",
        "skills_title": "UMIEJĘTNOŚCI ZAŁOGI",
        "reputation_title": "REPUTACJA",
        "atlas_title": "ATLAS TEKSTOWY",
        "atlas_blocked": "Cisza radiowa blokuje ATLAS w tej turze. Skanowanie 2+ potrafi obejść zakłócenia.",
        "atlas_here": "Jesteś na {planet} przy {position}. Najbliższa znana lokacja: {location}.",
        "atlas_line": "{name} {pos} | kierunek: {direction} | dystans: {distance} | usługi: {services} | ryzyko: {danger}",
        "atlas_advice": "Najbliższa pomoc: {help}. Najspokojniejszy postój: {safe}. Największe ryzyko w okolicy: {risk}.",
        "atlas_route": "Sugestia trasy do celu: {route}.",
        "help_title": "POMOC NA TERAZ",
        "help_here": "Jesteś na {planet} przy {position}. Najbliższa znana lokacja: {location}.",
        "help_location": "Stoisz w {location}. Tu możesz wpisać: {actions}.",
        "help_field": "Nie stoisz teraz w lokacji. Użyj DRIVE, żeby szybko pojechać do znanego miejsca, albo ATLAS, żeby zobaczyć kierunki.",
        "help_services": "Najbliżej: sklep - {shop}; rozmowa - {talk}; port - {port}.",
        "help_next": "Najprościej teraz wpisać: {command}.",
        "scan_distance": "SCAN łapie cel na {planet}: odległość po siatce współrzędnych {distance}. Najbliższy sygnał w sektorze: {nearest}.",
        "scan_other_planet": "SCAN potwierdza: cel jest na innej planecie ({planet}). Poszukaj portu i użyj TRAVEL.",
        "scan_tip": "Podpowiedź SCAN: najbliższy sklep to {shop}, rozmowa to {talk}, port to {port}. {here}",
        "scan_here": "Stoisz w {location}; możesz wpisać: {actions}.",
        "scan_field": "Nie stoisz w lokacji; użyj DRIVE albo ATLAS, żeby nie jechać na ślepo.",
        "scan_no_elements": "brak aktywnych sygnałów",
        "rest_station": "Załoga łapie oddech w bezpiecznej lokacji. Wraca {gain} energii.",
        "rest_field": "Krótki postój w terenie pomaga uspokoić systemy. Wraca {gain} energii.",
        "rest_food": "Mara przekazuje rację regeneracyjną. To drobiazg, ale daje +{gain} energii.",
        "move_cost": "Koła ruszyły. Trasa zabrała {cost} energii.",
        "border_hit": "Dalej jest granica sektora. Łazik wyhamował, ale manewr kosztował 1 energię.",
        "location_enter": "Wjeżdżasz do lokacji: {location}. Terminal rozpoznaje usługi i ludzi w pobliżu.",
        "achievement": "Osiągnięcie odblokowane: {name}.",
        "guide_title": "ERAZM // STARY STRAŻNIK SYGNAŁU",
        "guide_first": "Pierwszy ślad już za tobą. Nie jedź na ślepo: użyj ATLAS, znajdź najbliższy sklep albo stację, a ładunek dymny zachowaj na zasadzkę.",
        "guide_gift": "Erazm zostawił prezent dla początkującej wyprawy: +5 SUNCOIN i znacznik sygnału.",
        "dialog_title": "ROZMOWA",
        "dialog_choose_npc": "Wybierz rozmówcę",
        "dialog_choose_option": "Wybierz odpowiedź",
        "dialog_no_npc": "Nikogo ważnego tu nie ma. Radio łapie tylko szum i krótkie, obce sygnały.",
        "dialog_result": "Wynik rozmowy",
        "option_prompt": "Wybór [numer, 0=wróć]: ",
        "shop_title": "SKLEP / USŁUGI",
        "shop_no_service": "Tu nie ma sklepu ani warsztatu. ATLAS pomoże znaleźć miejsce z usługami.",
        "shop_empty": "Nic rozsądnego nie da się teraz kupić: brakuje SUNCOIN albo masz już dostępne moduły.",
        "shop_bought": "Do ładowni trafia: {name}.",
        "shop_repaired": "Mechanicy odświeżają układy. Wraca {gain} energii.",
        "shop_trained": "Krótki trening zostaje w rękach załogi: {skill} rośnie do poziomu {level}.",
        "travel_title": "PODRÓŻ MIĘDZYPLANETARNA",
        "travel_no_port": "Między planetami nie ruszysz z pustego pola. Potrzebny jest port albo stacja karawan.",
        "travel_method": "Jak lecimy dalej?",
        "travel_destination": "Dokąd ustawiamy kurs?",
        "travel_success": "Przelot zakończony: {planet}, lądowanie przy {position}.",
        "travel_risky": "Lot towarowy oszczędził SUNCOIN, ale potrząsnął łazikiem: {effect}.",
        "travel_no_option": "Na razie nie masz żadnej realnej drogi między planetami.",
        "drive_title": "PRZEJAZD ŁAZIKIEM",
        "drive_destination": "Wybierz znaną lokację na tej planecie",
        "drive_no_locations": "ATLAS nie ma tu jeszcze sensownej trasy do szybkiego przejazdu.",
        "drive_no_energy": "Łazik ma za mało energii na bezpieczny przejazd do znanej lokacji.",
        "drive_option": "{name} {pos} | dystans {distance} | koszt {cost} energii | usługi: {services}",
        "drive_result": "Łazik obrał kurs na {location}. Sektor minął szybciej, ale przejazd kosztował {cost} energii.",
        "event_meteor": "deszcz meteorytów",
        "event_dust": "burza pyłowa",
        "event_radio": "cisza radiowa",
        "event_sos": "sygnał SOS",
        "event_trader": "wędrowny handlarz",
        "event_ambush": "zasadzka patrolu",
        "event_acid": "opad kwaśnej mgły",
        "event_ice": "pęknięcie lodu",
        "event_capsule": "stara kapsuła danych",
        "event_solar": "słoneczny impuls",
        "event_meteor_detail": "Meteory uderzyły w kadłub: -{loss} energii.",
        "event_dust_detail": "Pył zasypał panele i czujniki: -{loss} energii.",
        "event_radio_detail": "Łączność zamilkła. ATLAS może być zablokowany przez 1 turę.",
        "event_sos_detail": "Pomoc kosztowała energię, ale wzrosła reputacja Kolonistów.",
        "event_trader_detail": "Spotkany handlarz zostawił okazję: {item}.",
        "event_ambush_detail": "Patrol wymusił decyzję. Skutek: {result}.",
        "event_acid_detail": "Kwaśna mgła Wenus osiadła na uszczelkach: -{loss} energii.",
        "event_ice_detail": "Lód Europy pękł pod kołami: -{loss} energii.",
        "event_capsule_detail": "Kapsuła danych dodała {bonus} punktów premii i wskazówkę do raportu.",
        "event_solar_detail": "Impuls słoneczny doładował panele: +{gain} energii.",
        "ambush_title": "ZASADZKA",
        "ambush_pay": "Zapłać myto",
        "ambush_negotiate": "Negocjuj przejazd",
        "ambush_smoke": "Użyj ładunku dymnego",
        "ambush_emp": "Odpal impuls EMP",
        "ambush_flee": "Uciekaj przez boczny jar",
        "merchant_title": "WĘDROWNY HANDLARZ",
        "merchant_buy": "Kup {item} za {price} SUNCOIN",
        "end_goal": "łazik dotarł do celu",
        "end_energy": "energia spadła do zera",
        "end_steps": "osiągnięto limit kroków",
        "end_quit": "gracz przerwał wyprawę",
        "status_success": "SUKCES",
        "status_failure": "PORAŻKA",
        "status_partial": "CZĘŚCIOWY SUKCES",
        "status_aborted": "PRZERWANO",
        "report_title": "RAPORT KOŃCOWY",
        "report_status": "Status",
        "report_reason": "Przyczyna zakończenia",
        "report_initial": "Parametry początkowe",
        "report_final_position": "Końcowa pozycja",
        "report_steps": "Liczba kroków",
        "report_energy": "Pozostała energia",
        "report_score": "Wynik końcowy",
        "report_distance": "Odległość od celu",
        "report_money": "Pozostałe SUNCOIN",
        "report_inventory": "Ekwipunek",
        "report_skills": "Umiejętności",
        "report_reputation": "Reputacja",
        "report_achievements": "Osiągnięcia",
        "report_visited": "Odwiedzone planety i lokacje",
        "report_highlights": "Najważniejsze decyzje i zdarzenia",
        "report_no_highlights": "Brak istotnych zdarzeń.",
        "again_prompt": "Nowa wyprawa? [R=ten sam język, L=wybór języka, Q=koniec]: ",
        "goodbye": "Koniec transmisji. Do zobaczenia na kolejnej wyprawie.",
        "aborted_setup": "Konfiguracja przerwana przez użytkownika.",
        "self_test_ok": "Self-test OK: struktury gry i lokalizacja są dostępne.",
        "easy": "łatwy (zalecany)",
        "normal": "normalny",
        "hard": "trudny",
        "navigator": "Nawigator",
        "mechanic": "Mechanik",
        "diplomat": "Dyplomata",
        "scout": "Zwiadowca",
    },
    "en": {
        "app_title": "RETRO-TECH EXPEDITION // ASTRA ROVER",
        "language_prompt": "Choose language / Wybierz język [1-PL, 2-EN] (default 2): ",
        "language_invalid": "EN: Type 1 or 2. / PL: Wpisz 1 albo 2.",
        "language_changed": "Language switched.",
        "charset_changed": "Emergency character mode has been switched.",
        "intro_1": "Welcome to the rover cabin. Ahead are wide 2D sectors of Mars, Europa and Venus.",
        "intro_2": "There is no graphic map. The whole expedition is described in the terminal: positions, moves, resources and events.",
        "intro_3": "The terminal remembers SUNCOIN, inventory, skills, reputation and decisions for the final report.",
        "rules_title": "RULES FOR A NEW PLAYER",
        "rule_1": "1. Reach the goal before energy runs out. Longer missions also have a step limit.",
        "rule_2": "2. N/S/E/W moves one careful coordinate. DRIVE lets the rover cross to a known location.",
        "rule_3": "3. HELP, SCAN and ATLAS tell you what you can do now and where to go next.",
        "rule_4": "4. Talk to characters: some answers appear only through skills, reputation or items.",
        "rule_5": "5. After your first move, Erasmus points you toward help, shops and safer routes.",
        "review_title": "QUICK START",
        "review_1": "First time here? Choose Erasmus Training (recommended) and keep the default settings with Enter.",
        "review_2": "After the start, try: SHOP, 1, TALK, 1, 1, ATLAS, DRIVE, 1, SCAN, INV, SKILLS, QUIT.",
        "review_3": "That quickly shows trade, dialogue with an effect, the 2D sector, rover drive, scan, inventory, skills and final report.",
        "setup_title": "MISSION CONFIGURATION",
        "setup_hint": "Set the planet sector, start, resources, goal and difficulty. Enter keeps the recommended values. The default sector is 100 x 100 fields.",
        "profile_title": "EXPEDITION TYPE",
        "profile_hint": "Choose a scenario. You can still adjust every important parameter.",
        "prompt_profile": "Expedition type [1-training, 2-three planets, 3-Europa, 4-Venus]",
        "prompt_name": "Expedition / rover name",
        "prompt_width": "Planet sector width",
        "prompt_height": "Planet sector height",
        "prompt_start_planet": "Starting planet [1-Mars, 2-Europa, 3-Venus]",
        "prompt_goal_planet": "Goal planet [1-Mars, 2-Europa, 3-Venus]",
        "prompt_start_location": "Starting location",
        "prompt_goal_location": "Goal location",
        "prompt_start_x": "Start X",
        "prompt_start_y": "Start Y",
        "prompt_goal_x": "Goal X",
        "prompt_goal_y": "Goal Y",
        "prompt_energy": "Initial energy",
        "prompt_difficulty": "Difficulty [1-easy recommended, 2-normal, 3-hard]",
        "prompt_specialty": "Crew specialty [1-navigator, 2-mechanic, 3-diplomat, 4-scout]",
        "prompt_seed": "Random seed, empty = random",
        "default_name": "Astra-7",
        "invalid_number": "That is not a valid integer. Try again.",
        "invalid_range": "Value must be in range {min_value}..{max_value}.",
        "invalid_choice": "Unknown choice. Type one of: {choices}.",
        "empty_text": "Empty value replaced with default: {default}.",
        "goal_same_as_start": "Goal cannot equal start on the same planet.",
        "mission_title": "EXPEDITION START",
        "mission_profile": "Expedition type",
        "mission_name": "Name",
        "world_size": "Planet sector",
        "sector_units": "fields",
        "world_scale": "Story scale",
        "world_scale_value": "one coordinate point represents several kilometers of route",
        "world_bounds": "Bounds",
        "start_position": "Start",
        "goal_position": "Goal",
        "start_location_hint": "Starting location",
        "start_actions": "At the start you can type",
        "difficulty": "Difficulty",
        "specialty": "Specialty",
        "energy": "Energy",
        "max_steps": "Step limit",
        "step_limit_note": "The step limit depends on goal distance, sector size and difficulty.",
        "seed": "Seed",
        "start_kit": "Starting kit",
        "score_rules": "Score counts success, energy, SUNCOIN, skills, reputation and visited places. Steps and damage lower it.",
        "commands_title": "COMMANDS",
        "commands": "HELP hint, N/S/E/W one-coordinate move, DRIVE fast local drive, SCAN, ATLAS, INV, SKILLS, TALK, SHOP, REST, TRAVEL, LANG, ASCII, QUIT",
        "turn_prompt": "What do we do on step {step}? ",
        "unknown_command": "The terminal does not understand that. Type HELP, N/S/E/W, DRIVE, SCAN, ATLAS, INV, SKILLS, TALK, SHOP, REST, TRAVEL, LANG, ASCII or QUIT.",
        "none": "none",
        "yes": "yes",
        "no": "no",
        "back": "back",
        "action_N": "move north",
        "action_S": "move south",
        "action_E": "move east",
        "action_W": "move west",
        "action_SCAN": "area scan",
        "action_ATLAS": "text atlas",
        "action_INV": "inventory check",
        "action_SKILLS": "skill check",
        "action_TALK": "character conversation",
        "action_SHOP": "trade or service",
        "action_REST": "rest",
        "action_TRAVEL": "interplanetary travel",
        "action_DRIVE": "rover drive",
        "action_LANG": "language change",
        "action_ASCII": "emergency character mode",
        "action_HELP": "hint check",
        "action_QUIT": "abort expedition",
        "step_title": "STEP {step}",
        "step_action": "Action",
        "step_position": "Position",
        "step_energy": "Energy",
        "step_money": "SUNCOIN",
        "step_element": "What was found",
        "step_event": "What happened",
        "step_explain": "What changed",
        "planet": "Planet",
        "location": "Location",
        "money": "SUNCOIN",
        "inventory_title": "ROVER INVENTORY",
        "skills_title": "CREW SKILLS",
        "reputation_title": "REPUTATION",
        "atlas_title": "TEXT ATLAS",
        "atlas_blocked": "Radio silence blocks ATLAS this turn. Scanning 2+ can bypass the interference.",
        "atlas_here": "You are on {planet} at {position}. Nearest known location: {location}.",
        "atlas_line": "{name} {pos} | direction: {direction} | distance: {distance} | services: {services} | risk: {danger}",
        "atlas_advice": "Nearest help: {help}. Safest stop: {safe}. Highest nearby risk: {risk}.",
        "atlas_route": "Suggested route to goal: {route}.",
        "help_title": "HELP FOR RIGHT NOW",
        "help_here": "You are on {planet} at {position}. Nearest known location: {location}.",
        "help_location": "You are in {location}. Here you can type: {actions}.",
        "help_field": "You are not in a location right now. Use DRIVE to reach a known place fast, or ATLAS to see directions.",
        "help_services": "Nearest: shop - {shop}; conversation - {talk}; port - {port}.",
        "help_next": "The simplest next command is: {command}.",
        "scan_distance": "SCAN catches the goal on {planet}: grid distance {distance}. Nearest sector signal: {nearest}.",
        "scan_other_planet": "SCAN confirms it: the goal is on another planet ({planet}). Find a port and use TRAVEL.",
        "scan_tip": "SCAN hint: nearest shop is {shop}, conversation is {talk}, port is {port}. {here}",
        "scan_here": "You are in {location}; you can type: {actions}.",
        "scan_field": "You are not in a location; use DRIVE or ATLAS instead of driving blind.",
        "scan_no_elements": "no active signals",
        "rest_station": "The crew breathes in a safe location. {gain} energy comes back.",
        "rest_field": "A short field stop settles the systems. {gain} energy comes back.",
        "rest_food": "Mara hands over a recovery ration. Small thing, useful thing: +{gain} energy.",
        "move_cost": "The wheels rolled. The route took {cost} energy.",
        "border_hit": "That is the sector border. The rover braked safely, but the maneuver cost 1 energy.",
        "location_enter": "You enter {location}. The terminal recognizes nearby services and people.",
        "achievement": "Achievement unlocked: {name}.",
        "guide_title": "ERASMUS // OLD SIGNAL KEEPER",
        "guide_first": "Your first trace is behind you. Do not drive blind: use ATLAS, find the nearest shop or station, and save smoke charges for ambushes.",
        "guide_gift": "Erasmus left a beginner gift: +5 SUNCOIN and a signal marker.",
        "dialog_title": "CONVERSATION",
        "dialog_choose_npc": "Choose who to talk to",
        "dialog_choose_option": "Choose your answer",
        "dialog_no_npc": "No important person is here. The radio catches only static and brief alien signals.",
        "dialog_result": "Conversation result",
        "option_prompt": "Choice [number, 0=back]: ",
        "shop_title": "SHOP / SERVICES",
        "shop_no_service": "There is no shop or workshop here. ATLAS can point you toward services.",
        "shop_empty": "There is nothing sensible to buy right now: not enough SUNCOIN or you already have the available modules.",
        "shop_bought": "Loaded into storage: {name}.",
        "shop_repaired": "Mechanics freshen the systems. {gain} energy returns.",
        "shop_trained": "A short training session sticks with the crew: {skill} rises to level {level}.",
        "travel_title": "INTERPLANETARY TRAVEL",
        "travel_no_port": "You cannot leave a planet from open ground. You need a port or caravan station.",
        "travel_method": "How do we fly from here?",
        "travel_destination": "Where do we set the course?",
        "travel_success": "Flight complete: {planet}, landing at {position}.",
        "travel_risky": "The cargo ride saved SUNCOIN, but shook the rover hard: {effect}.",
        "travel_no_option": "For now, you have no real way between planets.",
        "drive_title": "ROVER DRIVE",
        "drive_destination": "Choose a known location on this planet",
        "drive_no_locations": "ATLAS has no useful fast-drive route here yet.",
        "drive_no_energy": "The rover does not have enough energy for a safe drive to a known location.",
        "drive_option": "{name} {pos} | distance {distance} | cost {cost} energy | services: {services}",
        "drive_result": "The rover set course for {location}. The sector passed faster, but the drive cost {cost} energy.",
        "event_meteor": "meteor shower",
        "event_dust": "dust storm",
        "event_radio": "radio silence",
        "event_sos": "SOS signal",
        "event_trader": "wandering trader",
        "event_ambush": "patrol ambush",
        "event_acid": "acid mist",
        "event_ice": "ice fracture",
        "event_capsule": "old data capsule",
        "event_solar": "solar pulse",
        "event_meteor_detail": "Meteors hit the hull: -{loss} energy.",
        "event_dust_detail": "Dust buried panels and sensors: -{loss} energy.",
        "event_radio_detail": "Connection went silent. ATLAS may be blocked for 1 turn.",
        "event_sos_detail": "Helping cost energy, but Colonist reputation increased.",
        "event_trader_detail": "A trader left a bargain: {item}.",
        "event_ambush_detail": "A patrol forced a decision. Result: {result}.",
        "event_acid_detail": "Venus acid mist settled on seals: -{loss} energy.",
        "event_ice_detail": "Europa's ice cracked under the wheels: -{loss} energy.",
        "event_capsule_detail": "Data capsule added {bonus} bonus points and a report clue.",
        "event_solar_detail": "Solar pulse charged the panels: +{gain} energy.",
        "ambush_title": "AMBUSH",
        "ambush_pay": "Pay the toll",
        "ambush_negotiate": "Negotiate passage",
        "ambush_smoke": "Use a smoke charge",
        "ambush_emp": "Fire an EMP pulse",
        "ambush_flee": "Escape through a side ravine",
        "merchant_title": "WANDERING TRADER",
        "merchant_buy": "Buy {item} for {price} SUNCOIN",
        "end_goal": "the rover reached the goal",
        "end_energy": "energy dropped to zero",
        "end_steps": "step limit reached",
        "end_quit": "player aborted the expedition",
        "status_success": "SUCCESS",
        "status_failure": "FAILURE",
        "status_partial": "PARTIAL SUCCESS",
        "status_aborted": "ABORTED",
        "report_title": "FINAL REPORT",
        "report_status": "Status",
        "report_reason": "End reason",
        "report_initial": "Initial parameters",
        "report_final_position": "Final position",
        "report_steps": "Steps",
        "report_energy": "Remaining energy",
        "report_score": "Final score",
        "report_distance": "Distance to goal",
        "report_money": "Remaining SUNCOIN",
        "report_inventory": "Inventory",
        "report_skills": "Skills",
        "report_reputation": "Reputation",
        "report_achievements": "Achievements",
        "report_visited": "Visited planets and locations",
        "report_highlights": "Important decisions and events",
        "report_no_highlights": "No important events.",
        "again_prompt": "New expedition? [R=same language, L=language choice, Q=quit]: ",
        "goodbye": "Transmission closed. See you on the next expedition.",
        "aborted_setup": "Configuration aborted by user.",
        "self_test_ok": "Self-test OK: game structures and localization are available.",
        "easy": "easy (recommended)",
        "normal": "normal",
        "hard": "hard",
        "navigator": "Navigator",
        "mechanic": "Mechanic",
        "diplomat": "Diplomat",
        "scout": "Scout",
    },
}


DIFFICULTY = {
    "easy": {"move_cost": 1, "event_chance": 12, "step_factor": 4.6},
    "normal": {"move_cost": 2, "event_chance": 18, "step_factor": 3.5},
    "hard": {"move_cost": 3, "event_chance": 25, "step_factor": 2.8},
}


PLANETS = {
    "mars": {
        "name": L("Mars", "Mars"),
        "desc": L("czerwony pył, kolonie i dawne laboratoria", "red dust, colonies and old laboratories"),
        "safe_port": "solar_bazaar",
    },
    "europa": {
        "name": L("Europa", "Europa"),
        "desc": L("lód, szczeliny i stacje głębinowe", "ice, fractures and deep stations"),
        "safe_port": "ice_port",
    },
    "venus": {
        "name": L("Wenus", "Venus"),
        "desc": L("miasta chmur, kwaśne mgły i dyplomacja", "cloud cities, acid mist and diplomacy"),
        "safe_port": "balloon_port",
    },
}


LOCATIONS = {
    "heliopolis": {
        "planet": "mars",
        "ratio": (0.12, 0.18),
        "name": L("Heliopolis", "Heliopolis"),
        "desc": L("pokojowe miasto kolonistów, dobre miejsce na start", "peaceful colonist city, a good starting place"),
        "services": ("shop", "rest", "repair", "talk"),
        "faction": "colonists",
        "danger": L("niski", "low"),
    },
    "rust_fort": {
        "planet": "mars",
        "ratio": (0.82, 0.25),
        "name": L("Rdzawy Fort", "Rust Fort"),
        "desc": L("fort patroli i czarnego rynku", "fort of patrols and black-market deals"),
        "services": ("shop", "talk"),
        "faction": "raiders",
        "danger": L("wysoki", "high"),
    },
    "ares_lab": {
        "planet": "mars",
        "ratio": (0.68, 0.72),
        "name": L("Ares-Lab", "Ares Lab"),
        "desc": L("laboratorium badań i skanowania", "research and scanning laboratory"),
        "services": ("shop", "train", "talk"),
        "faction": "scientists",
        "danger": L("średni", "medium"),
    },
    "solar_bazaar": {
        "planet": "mars",
        "ratio": (0.42, 0.45),
        "name": L("Bazar Solarny", "Solar Bazaar"),
        "desc": L("handel, naprawy, plotki i stacja karawan", "trade, repairs, rumors and caravan station"),
        "services": ("shop", "repair", "travel", "talk"),
        "faction": "traders",
        "danger": L("średni", "medium"),
    },
    "old_observatory": {
        "planet": "mars",
        "ratio": (0.22, 0.82),
        "name": L("Stare Obserwatorium", "Old Observatory"),
        "desc": L("miejsce Erazma i sekretów tras", "home of Erasmus and route secrets"),
        "services": ("train", "talk", "rest"),
        "faction": "scientists",
        "danger": L("niski", "low"),
    },
    "helium_mine": {
        "planet": "mars",
        "ratio": (0.08, 0.62),
        "name": L("Kopalnia Helu-3", "Helium-3 Mine"),
        "desc": L("głośna kopalnia paliwa, gdzie praca miesza się z polityką", "loud fuel mine where work mixes with politics"),
        "services": ("shop", "repair", "talk"),
        "faction": "colonists",
        "danger": L("średni", "medium"),
    },
    "rover_scrapyard": {
        "planet": "mars",
        "ratio": (0.92, 0.78),
        "name": L("Złomowisko Łazików", "Rover Scrapyard"),
        "desc": L("cmentarz starych maszyn, pełen części i fałszywych alarmów", "graveyard of old machines, full of parts and false alarms"),
        "services": ("shop", "train", "talk"),
        "faction": "traders",
        "danger": L("wysoki", "high"),
    },
    "ice_port": {
        "planet": "europa",
        "ratio": (0.15, 0.16),
        "name": L("Port Lodowy", "Ice Port"),
        "desc": L("dok orbitalny i naprawy kadłuba", "orbital dock and hull repairs"),
        "services": ("shop", "repair", "travel", "talk"),
        "faction": "traders",
        "danger": L("średni", "medium"),
    },
    "ice_cathedral": {
        "planet": "europa",
        "ratio": (0.48, 0.18),
        "name": L("Katedra Lodu", "Ice Cathedral"),
        "desc": L("lodowa komora, gdzie decyzje brzmią echem", "ice chamber where choices echo"),
        "services": ("talk", "rest"),
        "faction": "colonists",
        "danger": L("średni", "medium"),
    },
    "deep_lab": {
        "planet": "europa",
        "ratio": (0.78, 0.62),
        "name": L("Laboratorium Głębinowe", "Deep Laboratory"),
        "desc": L("naukowcy, skanowanie i ryzykowne eksperymenty", "scientists, scanning and risky experiments"),
        "services": ("shop", "train", "talk"),
        "faction": "scientists",
        "danger": L("wysoki", "high"),
    },
    "cracked_dome": {
        "planet": "europa",
        "ratio": (0.32, 0.70),
        "name": L("Pęknięta Kopuła", "Cracked Dome"),
        "desc": L("osada potrzebująca pomocy i tlenu", "settlement in need of help and oxygen"),
        "services": ("rest", "talk"),
        "faction": "colonists",
        "danger": L("średni", "medium"),
    },
    "black_fissure": {
        "planet": "europa",
        "ratio": (0.88, 0.88),
        "name": L("Czarna Szczelina", "Black Fissure"),
        "desc": L("niebezpieczny cel dla odważnych zwiadowców", "dangerous target for brave scouts"),
        "services": ("talk",),
        "faction": "scientists",
        "danger": L("bardzo wysoki", "very high"),
    },
    "aurelion": {
        "planet": "europa",
        "ratio": (0.58, 0.46),
        "name": L("Aurelion, Miasto Pod Kopułą", "Aurelion, Dome City"),
        "desc": L("bogate miasto pod złotą kopułą, pełne kontraktów, salonów i ukrytych długów", "wealthy city under a golden dome, full of contracts, salons and hidden debts"),
        "services": ("shop", "repair", "train", "rest", "talk", "travel"),
        "faction": "traders",
        "danger": L("niski publicznie, wysoki politycznie", "low in public, high politically"),
    },
    "mirror_gallery": {
        "planet": "europa",
        "ratio": (0.70, 0.28),
        "name": L("Galeria Lustrzanego Lodu", "Mirror-Ice Gallery"),
        "desc": L("ekskluzywny pasaż kupców i kolekcjonerów danych", "exclusive arcade of merchants and data collectors"),
        "services": ("shop", "train", "talk"),
        "faction": "traders",
        "danger": L("niski", "low"),
    },
    "cloud_city": {
        "planet": "venus",
        "ratio": (0.20, 0.22),
        "name": L("Miasto Chmur", "Cloud City"),
        "desc": L("dyplomacja, przepustki i bogate salony", "diplomacy, permits and rich salons"),
        "services": ("shop", "train", "talk"),
        "faction": "traders",
        "danger": L("niski", "low"),
    },
    "balloon_port": {
        "planet": "venus",
        "ratio": (0.48, 0.42),
        "name": L("Port Balonowy", "Balloon Port"),
        "desc": L("transport przez chmury i poza planetę", "transport through clouds and beyond the planet"),
        "services": ("shop", "travel", "talk"),
        "faction": "traders",
        "danger": L("średni", "medium"),
    },
    "glass_market": {
        "planet": "venus",
        "ratio": (0.76, 0.30),
        "name": L("Szklany Rynek", "Glass Market"),
        "desc": L("egzotyczne części, filtry i twarde negocjacje", "exotic parts, filters and hard negotiations"),
        "services": ("shop", "repair", "talk"),
        "faction": "traders",
        "danger": L("średni", "medium"),
    },
    "storm_archive": {
        "planet": "venus",
        "ratio": (0.62, 0.72),
        "name": L("Archiwum Burz", "Storm Archive"),
        "desc": L("wiedza, trasy i lekcje przetrwania w chmurach", "knowledge, routes and cloud survival lessons"),
        "services": ("train", "talk"),
        "faction": "scientists",
        "danger": L("średni", "medium"),
    },
    "steam_garden": {
        "planet": "venus",
        "ratio": (0.28, 0.82),
        "name": L("Ogród Parowy", "Steam Garden"),
        "desc": L("regeneracja, medycy i rozmowy o zaufaniu", "recovery, medics and talks about trust"),
        "services": ("rest", "talk"),
        "faction": "colonists",
        "danger": L("niski", "low"),
    },
    "mist_opera": {
        "planet": "venus",
        "ratio": (0.12, 0.58),
        "name": L("Opera Mgielna", "Mist Opera"),
        "desc": L("teatr dyplomatów, artystów i podsłuchiwanych sekretów", "theater of diplomats, artists and overheard secrets"),
        "services": ("train", "talk", "rest"),
        "faction": "traders",
        "danger": L("niski, jeśli umiesz milczeć", "low, if you know when to stay silent"),
    },
    "high_embassy": {
        "planet": "venus",
        "ratio": (0.86, 0.66),
        "name": L("Wysoka Ambasada", "High Embassy"),
        "desc": L("wieża rozmów międzyplanetarnych i trudnych przepustek", "tower of interplanetary talks and difficult permits"),
        "services": ("train", "travel", "talk"),
        "faction": "traders",
        "danger": L("średni", "medium"),
    },
}


SKILLS = {
    "navigation": (L("Nawigacja", "Navigation"), L("lepszy ATLAS i mniejsze straty w burzach", "better ATLAS and lower storm losses")),
    "mechanics": (L("Mechanika", "Mechanics"), L("mocniejsze naprawy i mniejsze awarie", "stronger repairs and fewer breakdown losses")),
    "negotiation": (L("Negocjacja", "Negotiation"), L("tańsze zakupy i lepsze rozmowy", "cheaper purchases and better talks")),
    "scanning": (L("Skanowanie", "Scanning"), L("wykrywa ukryte sygnały i bezpieczne trasy", "detects hidden signals and safer routes")),
    "survival": (L("Przetrwanie", "Survival"), L("mniejsze szkody od meteorytów, toksyn i lodu", "lower meteor, toxin and ice damage")),
    "diplomacy": (L("Dyplomacja", "Diplomacy"), L("większe bonusy reputacji i pokojowe przejścia", "bigger reputation gains and peaceful passage")),
    "trade": (L("Handel", "Trade"), L("lepsze ceny w sklepach", "better shop prices")),
    "calm": (L("Zimna Krew", "Calm Under Pressure"), L("lepsza ucieczka z zasadzek", "better ambush escape chances")),
}


FACTIONS = {
    "colonists": L("Koloniści", "Colonists"),
    "scientists": L("Naukowcy", "Scientists"),
    "traders": L("Handlarze", "Traders"),
    "raiders": L("Patrole Fortu", "Fort Patrols"),
}


ITEMS = {
    "smoke_charge": (L("ładunek dymny", "smoke charge"), L("pozwala uciec z zasadzki", "lets you escape an ambush"), "tool"),
    "decoy_beacon": (L("wabik sygnału", "decoy beacon"), L("odciąga drony i patrole", "lures drones and patrols away"), "tool"),
    "emp_pulse": (L("impuls EMP", "EMP pulse"), L("wyłącza wrogie maszyny kosztem energii", "disables hostile machines at energy cost"), "tool"),
    "signal_jammer": (L("zagłuszacz sygnału", "signal jammer"), L("utrudnia śledzenie łazika", "makes the rover harder to track"), "tool"),
    "sonic_emitter": (L("emiter soniczny", "sonic emitter"), L("odstrasza bez walki", "scares threats away without fighting"), "tool"),
    "mining_laser": (L("laser górniczy", "mining laser"), L("usuwa przeszkody i otwiera skróty", "removes obstacles and opens shortcuts"), "tool"),
    "negotiator_radio": (L("radio negocjacyjne", "negotiator radio"), L("odblokowuje spokojne opcje dialogowe", "unlocks peaceful dialogue options"), "tool"),
    "scout_drone": (L("dron zwiadowczy", "scout drone"), L("pomaga skanować i badać próbki", "helps scan and collect samples"), "tool"),
    "repair_kit": (L("zestaw naprawczy", "repair kit"), L("szybka naprawa w terenie", "quick field repair"), "tool"),
    "signal_marker": (L("znacznik sygnału", "signal marker"), L("ułatwia odnalezienie bezpiecznej trasy", "helps find a safe route"), "tool"),
    "colonist_pass": (L("glejt kolonistów", "colonist pass"), L("dowód zaufania kolonistów", "proof of colonist trust"), "tool"),
    "diplomatic_pass": (L("przepustka dyplomatyczna", "diplomatic pass"), L("otwiera najtańszą podróż między planetami", "opens the cheapest interplanetary passage"), "tool"),
    "thermal_armor": (L("pancerz termiczny", "thermal armor"), L("zmniejsza szkody od meteorytów i gorąca", "reduces meteor and heat damage"), "armor"),
    "toxic_filter": (L("filtr toksyn", "toxin filter"), L("chroni przed skażeniem", "protects against contamination"), "armor"),
    "ion_shield": (L("osłona jonowa", "ion shield"), L("chroni przed zakłóceniami", "protects against interference"), "armor"),
    "reinforced_suspension": (L("wzmocnione zawieszenie", "reinforced suspension"), L("obniża koszt trudnego ruchu", "lowers rough movement cost"), "armor"),
    "cloud_seals": (L("uszczelki chmurowe", "cloud seals"), L("chronią na Wenus", "protect on Venus"), "armor"),
    "cryo_armor": (L("pancerz kriogeniczny", "cryo armor"), L("chroni na Europie", "protects on Europa"), "armor"),
}


SHOP_PRICES = {
    "smoke_charge": 8,
    "repair_kit": 12,
    "decoy_beacon": 14,
    "emp_pulse": 18,
    "signal_jammer": 20,
    "sonic_emitter": 22,
    "scout_drone": 25,
    "negotiator_radio": 26,
    "toxic_filter": 28,
    "cryo_armor": 30,
    "reinforced_suspension": 32,
    "thermal_armor": 35,
    "mining_laser": 35,
    "ion_shield": 38,
    "cloud_seals": 26,
    "signal_marker": 10,
}


MISSION_PROFILES = {
    "training": {
        "name": L("Trening Erazma (zalecany)", "Erasmus Training (recommended)"),
        "desc": L("spokojny start na Marsie, dobry na pierwszą wyprawę", "calm Mars start, good for a first expedition"),
        "default_name": "Astra-Scout",
        "world": (100, 100),
        "energy": 80,
        "difficulty": "easy",
        "specialty": "navigator",
        "start_planet": "mars",
        "start_location": "heliopolis",
        "goal_planet": "mars",
        "goal_location": "old_observatory",
    },
    "three_planets": {
        "name": L("Szlak Trzech Planet", "Three-Planet Route"),
        "desc": L("dłuższa wyprawa z podróżą między planetami", "longer expedition with interplanetary travel"),
        "default_name": "Astra-Nomad",
        "world": (100, 100),
        "energy": 95,
        "difficulty": "normal",
        "specialty": "diplomat",
        "start_planet": "mars",
        "start_location": "solar_bazaar",
        "goal_planet": "venus",
        "goal_location": "storm_archive",
    },
    "europa": {
        "name": L("Lodowe Serce Europy", "Icy Heart of Europa"),
        "desc": L("trudniejsza misja w lodowych tunelach", "harder mission in ice tunnels"),
        "default_name": "Astra-Ice",
        "world": (100, 100),
        "energy": 90,
        "difficulty": "normal",
        "specialty": "scout",
        "start_planet": "europa",
        "start_location": "ice_port",
        "goal_planet": "europa",
        "goal_location": "black_fissure",
    },
    "venus": {
        "name": L("Dyplomacja Wenus", "Venus Diplomacy"),
        "desc": L("handel, przepustki i negocjacje w miastach chmur", "trade, permits and negotiation in cloud cities"),
        "default_name": "Astra-Pearl",
        "world": (100, 100),
        "energy": 85,
        "difficulty": "normal",
        "specialty": "diplomat",
        "start_planet": "venus",
        "start_location": "cloud_city",
        "goal_planet": "mars",
        "goal_location": "ares_lab",
    },
}


@dataclass
class Element:
    kind: str
    used: bool = False
    target: tuple[int, int] | None = None


@dataclass
class Config:
    lang: str
    ascii_mode: bool
    profile: str
    name: str
    width: int
    height: int
    start_planet: str
    start: tuple[int, int]
    goal_planet: str
    goal: tuple[int, int]
    energy: int
    difficulty: str
    specialty: str
    seed: int
    max_steps: int


@dataclass
class GameState:
    config: Config
    world: dict[tuple[str, int, int], Element]
    lang: str
    ascii_mode: bool
    planet: str
    position: tuple[int, int]
    energy: int
    max_energy: int
    money: int
    inventory: dict[str, int]
    skills: dict[str, int]
    reputation: dict[str, int]
    steps: int = 0
    score_bonus: int = 0
    bonus_count: int = 0
    damage_count: int = 0
    end_reason: str | None = None
    status: str | None = None
    flags: set[str] = field(default_factory=set)
    achievements: list[str] = field(default_factory=list)
    history: list[str] = field(default_factory=list)
    visited_locations: set[str] = field(default_factory=set)
    visited_planets: set[str] = field(default_factory=set)
    atlas_blocked: int = 0


class UserAbort(Exception):
    pass


def ascii_safe(text: str) -> str:
    return text.translate(ASCII_TABLE)


def t(lang: str, key: str, ascii_mode: bool = False, **kwargs: object) -> str:
    text = TEXTS.get(lang, TEXTS["en"]).get(key, TEXTS["en"].get(key, key))
    if kwargs:
        text = text.format(**kwargs)
    return ascii_safe(text) if ascii_mode else text


def pick(lang: str, value: dict[str, str] | str, ascii_mode: bool = False) -> str:
    if isinstance(value, dict):
        text = value.get(lang, value.get("en", ""))
    else:
        text = value
    return ascii_safe(text) if ascii_mode else text


def pos_text(position: tuple[int, int]) -> str:
    return f"({position[0]}, {position[1]})"


def box(title: str, lines: list[str], width: int = 78) -> str:
    title = f" {title} "
    top = "+" + title.center(width - 2, "-") + "+"
    bottom = "+" + "-" * (width - 2) + "+"
    body: list[str] = []
    for line in lines:
        wrapped = textwrap.wrap(str(line), width=width - 4) or [""]
        for part in wrapped:
            body.append("| " + part.ljust(width - 4) + " |")
    return "\n".join([top, *body, bottom])


def kv(label: str, value: object) -> str:
    return f"{label}: {value}"


def safe_input(prompt: str) -> str:
    try:
        return input(prompt)
    except (EOFError, KeyboardInterrupt) as exc:
        raise UserAbort from exc


def is_quit(value: str) -> bool:
    return value.strip().upper() in {"Q", "QUIT", "KONIEC", "WYJSCIE", "EXIT"}


def choose_language(default: str = "pl") -> str:
    while True:
        prompt = TEXTS["pl"]["language_prompt"] if default == "pl" else TEXTS["en"]["language_prompt"]
        raw = safe_input(prompt).strip()
        if not raw:
            return default
        if raw == "1" or raw.lower() in {"pl", "polski"}:
            return "pl"
        if raw == "2" or raw.lower() in {"en", "english"}:
            return "en"
        print(TEXTS["pl"]["language_invalid"])


def prompt_text(lang: str, ascii_mode: bool, label_key: str, default: str) -> str:
    raw = safe_input(f"{t(lang, label_key, ascii_mode)} [{default}]: ").strip()
    if is_quit(raw):
        raise UserAbort
    if not raw:
        print(t(lang, "empty_text", ascii_mode, default=default))
        return default
    return raw


def prompt_int(
    lang: str,
    ascii_mode: bool,
    label_key: str,
    default: int,
    min_value: int,
    max_value: int,
) -> int:
    while True:
        raw = safe_input(
            f"{t(lang, label_key, ascii_mode)} [{default}] ({min_value}..{max_value}): "
        ).strip()
        if is_quit(raw):
            raise UserAbort
        if not raw:
            return default
        try:
            value = int(raw)
        except ValueError:
            print(t(lang, "invalid_number", ascii_mode))
            continue
        if min_value <= value <= max_value:
            return value
        print(t(lang, "invalid_range", ascii_mode, min_value=min_value, max_value=max_value))


def prompt_choice(
    lang: str,
    ascii_mode: bool,
    label_key: str,
    choices: dict[str, str],
    default: str,
) -> str:
    while True:
        raw = safe_input(f"{t(lang, label_key, ascii_mode)} [{choices[default]}]: ").strip()
        if is_quit(raw):
            raise UserAbort
        if not raw:
            return default
        raw_upper = raw.upper()
        for key, shown in choices.items():
            if raw == key or raw_upper == shown.upper() or raw.lower() == shown.lower():
                return key
        print(t(lang, "invalid_choice", ascii_mode, choices=", ".join(choices.values())))


def choose_from_numbered(
    lang: str,
    ascii_mode: bool,
    title_key: str,
    options: list[tuple[str, str]],
    allow_back: bool = False,
) -> str | None:
    lines = [f"{idx}. {label}" for idx, (_, label) in enumerate(options, 1)]
    if allow_back:
        lines.append(f"0. {t(lang, 'back', ascii_mode)}")
    print(box(t(lang, title_key, ascii_mode), lines))
    while True:
        raw = safe_input(t(lang, "option_prompt", ascii_mode)).strip()
        if is_quit(raw):
            raise UserAbort
        if allow_back and raw == "0":
            return None
        try:
            number = int(raw)
        except ValueError:
            print(t(lang, "invalid_number", ascii_mode))
            continue
        if 1 <= number <= len(options):
            return options[number - 1][0]
        print(t(lang, "invalid_range", ascii_mode, min_value=1, max_value=len(options)))


def seed_from_text(text: str) -> int:
    if not text.strip():
        return random.randint(1000, 9999)
    total = 0
    for char in text:
        total = (total * 31 + ord(char)) % 100000
    return total or 1


def ratio_position(ratio: tuple[float, float], width: int, height: int) -> tuple[int, int]:
    x = min(width - 1, max(0, round((width - 1) * ratio[0])))
    y = min(height - 1, max(0, round((height - 1) * ratio[1])))
    return x, y


def location_position(location_id: str, config: Config | None, width: int | None = None, height: int | None = None) -> tuple[int, int]:
    loc = LOCATIONS[location_id]
    if config is not None:
        return ratio_position(loc["ratio"], config.width, config.height)
    assert width is not None and height is not None
    return ratio_position(loc["ratio"], width, height)


def location_name(location_id: str, lang: str, ascii_mode: bool) -> str:
    return pick(lang, LOCATIONS[location_id]["name"], ascii_mode)


def planet_name(planet: str, lang: str, ascii_mode: bool) -> str:
    return pick(lang, PLANETS[planet]["name"], ascii_mode)


def skill_name(skill: str, lang: str, ascii_mode: bool) -> str:
    return pick(lang, SKILLS[skill][0], ascii_mode)


def item_name(item: str, lang: str, ascii_mode: bool) -> str:
    return pick(lang, ITEMS[item][0], ascii_mode)


def faction_name(faction: str, lang: str, ascii_mode: bool) -> str:
    return pick(lang, FACTIONS[faction], ascii_mode)


def locations_on_planet(planet: str) -> list[str]:
    return [loc_id for loc_id, data in LOCATIONS.items() if data["planet"] == planet]


def nearest_location(state: GameState, planet: str | None = None, position: tuple[int, int] | None = None) -> str:
    planet = planet or state.planet
    position = position or state.position
    return min(
        locations_on_planet(planet),
        key=lambda loc_id: manhattan(position, location_position(loc_id, state.config)),
    )


def choose_profile(lang: str, ascii_mode: bool) -> str:
    options = []
    for idx, key in enumerate(MISSION_PROFILES, 1):
        profile = MISSION_PROFILES[key]
        options.append((key, f"{idx}. {pick(lang, profile['name'], ascii_mode)} - {pick(lang, profile['desc'], ascii_mode)}"))
    print(box(t(lang, "profile_title", ascii_mode), [t(lang, "profile_hint", ascii_mode), *[label for _, label in options]]))
    choices = {key: str(idx) for idx, key in enumerate(MISSION_PROFILES, 1)}
    return prompt_choice(lang, ascii_mode, "prompt_profile", choices, "training")


def choose_planet(lang: str, ascii_mode: bool, label_key: str, default: str) -> str:
    choices = {key: str(idx) for idx, key in enumerate(PLANETS, 1)}
    print(
        box(
            t(lang, label_key, ascii_mode),
            [
                f"{idx}. {planet_name(key, lang, ascii_mode)} - {pick(lang, PLANETS[key]['desc'], ascii_mode)}"
                for idx, key in enumerate(PLANETS, 1)
            ],
        )
    )
    return prompt_choice(lang, ascii_mode, label_key, choices, default)


def choose_location(lang: str, ascii_mode: bool, label_key: str, planet: str, default: str) -> str:
    ids = locations_on_planet(planet)
    choices = {loc_id: str(idx) for idx, loc_id in enumerate(ids, 1)}
    lines = [
        f"{idx}. {location_name(loc_id, lang, ascii_mode)} - {pick(lang, LOCATIONS[loc_id]['desc'], ascii_mode)}"
        for idx, loc_id in enumerate(ids, 1)
    ]
    print(box(t(lang, label_key, ascii_mode), lines))
    return prompt_choice(lang, ascii_mode, label_key, choices, default if default in choices else ids[0])


def ask_start_parameters(lang: str, ascii_mode: bool) -> Config:
    print(
        box(
            t(lang, "setup_title", ascii_mode),
            [
                t(lang, "setup_hint", ascii_mode),
                t(lang, "rule_1", ascii_mode),
                t(lang, "rule_2", ascii_mode),
                t(lang, "rule_3", ascii_mode),
            ],
        )
    )
    profile_key = choose_profile(lang, ascii_mode)
    profile = MISSION_PROFILES[profile_key]
    width_default, height_default = profile["world"]
    name = prompt_text(lang, ascii_mode, "prompt_name", profile["default_name"])
    width = prompt_int(lang, ascii_mode, "prompt_width", width_default, 100, 150)
    height = prompt_int(lang, ascii_mode, "prompt_height", height_default, 100, 150)
    start_planet = choose_planet(lang, ascii_mode, "prompt_start_planet", profile["start_planet"])
    start_location = choose_location(lang, ascii_mode, "prompt_start_location", start_planet, profile["start_location"])
    start_default = location_position(start_location, None, width, height)
    start_x = prompt_int(lang, ascii_mode, "prompt_start_x", start_default[0], 0, width - 1)
    start_y = prompt_int(lang, ascii_mode, "prompt_start_y", start_default[1], 0, height - 1)
    goal_planet = choose_planet(lang, ascii_mode, "prompt_goal_planet", profile["goal_planet"])
    default_goal_loc = profile["goal_location"] if LOCATIONS[profile["goal_location"]]["planet"] == goal_planet else locations_on_planet(goal_planet)[-1]
    goal_location = choose_location(lang, ascii_mode, "prompt_goal_location", goal_planet, default_goal_loc)
    goal_default = location_position(goal_location, None, width, height)
    while True:
        goal_x = prompt_int(lang, ascii_mode, "prompt_goal_x", goal_default[0], 0, width - 1)
        goal_y = prompt_int(lang, ascii_mode, "prompt_goal_y", goal_default[1], 0, height - 1)
        if start_planet != goal_planet or (goal_x, goal_y) != (start_x, start_y):
            break
        print(t(lang, "goal_same_as_start", ascii_mode))
    energy = prompt_int(lang, ascii_mode, "prompt_energy", profile["energy"], 20, 220)
    difficulty = prompt_choice(
        lang,
        ascii_mode,
        "prompt_difficulty",
        {"easy": "1", "normal": "2", "hard": "3"},
        profile["difficulty"],
    )
    specialty = prompt_choice(
        lang,
        ascii_mode,
        "prompt_specialty",
        {"navigator": "1", "mechanic": "2", "diplomat": "3", "scout": "4"},
        profile["specialty"],
    )
    seed_text = safe_input(f"{t(lang, 'prompt_seed', ascii_mode)}: ").strip()
    if is_quit(seed_text):
        raise UserAbort
    seed = seed_from_text(seed_text)
    base_distance = manhattan((start_x, start_y), (goal_x, goal_y))
    if start_planet != goal_planet:
        base_distance += width + height
    max_steps = max(30, int((base_distance + width + height) * DIFFICULTY[difficulty]["step_factor"]))
    return Config(
        lang=lang,
        ascii_mode=ascii_mode,
        profile=profile_key,
        name=name,
        width=width,
        height=height,
        start_planet=start_planet,
        start=(start_x, start_y),
        goal_planet=goal_planet,
        goal=(goal_x, goal_y),
        energy=energy,
        difficulty=difficulty,
        specialty=specialty,
        seed=seed,
        max_steps=max_steps,
    )


def manhattan(a: tuple[int, int], b: tuple[int, int]) -> int:
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def inside(config: Config, position: tuple[int, int]) -> bool:
    return 0 <= position[0] < config.width and 0 <= position[1] < config.height


def generate_world(config: Config) -> dict[tuple[str, int, int], Element]:
    rng = random.Random(config.seed)
    world: dict[tuple[str, int, int], Element] = {}
    occupied = {(config.start_planet, *config.start), (config.goal_planet, *config.goal)}
    for loc_id in LOCATIONS:
        pos = location_position(loc_id, config)
        occupied.add((LOCATIONS[loc_id]["planet"], *pos))
    element_counts = {
        "supply": max(3, config.width * config.height // 55),
        "storm": max(3, config.width * config.height // 65),
        "station": max(2, config.width * config.height // 80),
        "toxic": max(2, config.width * config.height // 80),
        "tunnel": max(2, config.width * config.height // 95),
    }
    for planet in PLANETS:
        for kind, count in element_counts.items():
            placed = 0
            while placed < count:
                pos = (rng.randrange(config.width), rng.randrange(config.height))
                key = (planet, *pos)
                if key in occupied or key in world:
                    continue
                if kind == "tunnel":
                    target = (rng.randrange(config.width), rng.randrange(config.height))
                    world[key] = Element(kind, target=target)
                else:
                    world[key] = Element(kind)
                placed += 1
    return world


def start_kit(difficulty: str) -> tuple[int, dict[str, int]]:
    if difficulty == "easy":
        return 45, {"smoke_charge": 2, "repair_kit": 1, "negotiator_radio": 1}
    if difficulty == "normal":
        return 30, {"smoke_charge": 1, "repair_kit": 1}
    return 18, {}


def initial_skills(specialty: str) -> dict[str, int]:
    skills = {key: 0 for key in SKILLS}
    if specialty == "navigator":
        skills["navigation"] = 1
        skills["scanning"] = 1
    elif specialty == "mechanic":
        skills["mechanics"] = 2
    elif specialty == "diplomat":
        skills["diplomacy"] = 1
        skills["negotiation"] = 1
    elif specialty == "scout":
        skills["scanning"] = 1
        skills["survival"] = 1
    return skills


def create_state(config: Config, world: dict[tuple[str, int, int], Element]) -> GameState:
    money, inventory = start_kit(config.difficulty)
    state = GameState(
        config=config,
        world=world,
        lang=config.lang,
        ascii_mode=config.ascii_mode,
        planet=config.start_planet,
        position=config.start,
        energy=config.energy,
        max_energy=max(90, config.energy + 35),
        money=money,
        inventory=inventory,
        skills=initial_skills(config.specialty),
        reputation={key: 0 for key in FACTIONS},
    )
    state.visited_planets.add(config.start_planet)
    mark_location_visit(state)
    return state


def add_history(state: GameState, text: str) -> None:
    state.history.append(text)
    if len(state.history) > 80:
        state.history = state.history[-80:]


def add_item(state: GameState, item: str, amount: int = 1) -> None:
    state.inventory[item] = state.inventory.get(item, 0) + amount
    if state.inventory[item] <= 0:
        del state.inventory[item]


def has_item(state: GameState, item: str, amount: int = 1) -> bool:
    return state.inventory.get(item, 0) >= amount


def remove_item(state: GameState, item: str, amount: int = 1) -> bool:
    if not has_item(state, item, amount):
        return False
    state.inventory[item] -= amount
    if state.inventory[item] <= 0:
        del state.inventory[item]
    return True


def clamp_energy(state: GameState, value: int) -> int:
    return max(0, min(state.max_energy, value))


def add_reputation(state: GameState, faction: str, amount: int) -> None:
    state.reputation[faction] = max(-5, min(8, state.reputation.get(faction, 0) + amount))


def add_skill(state: GameState, skill: str, amount: int = 1) -> None:
    state.skills[skill] = max(0, min(3, state.skills.get(skill, 0) + amount))


def add_achievement(state: GameState, achievement: dict[str, str]) -> str | None:
    name = pick(state.lang, achievement, state.ascii_mode)
    if name in state.achievements:
        return None
    state.achievements.append(name)
    add_history(state, t(state.lang, "achievement", state.ascii_mode, name=name))
    return name


def unlock_achievement(state: GameState, flag: str, achievement: dict[str, str]) -> str | None:
    if flag in state.flags:
        return None
    state.flags.add(flag)
    return add_achievement(state, achievement)


def mark_location_visit(state: GameState) -> str | None:
    loc_id = current_location(state)
    if loc_id is None:
        return None
    state.visited_locations.add(loc_id)
    state.visited_planets.add(state.planet)
    return loc_id


def current_location(state: GameState) -> str | None:
    for loc_id in locations_on_planet(state.planet):
        if location_position(loc_id, state.config) == state.position:
            return loc_id
    return None


def direction_hint(current: tuple[int, int], target: tuple[int, int], lang: str, ascii_mode: bool) -> str:
    dx = target[0] - current[0]
    dy = target[1] - current[1]
    parts: list[str] = []
    if dx > 0:
        parts.append(f"E x{dx}")
    elif dx < 0:
        parts.append(f"W x{abs(dx)}")
    if dy > 0:
        parts.append(f"S x{dy}")
    elif dy < 0:
        parts.append(f"N x{abs(dy)}")
    if not parts:
        return pick(lang, L("jesteś na miejscu", "you are there"), ascii_mode)
    return ", ".join(parts)


def location_danger_score(location_id: str) -> int:
    danger = LOCATIONS[location_id]["danger"]["pl"].lower()
    if "bardzo" in danger:
        return 4
    if "wysoki" in danger:
        return 3
    if "średni" in danger:
        return 2
    return 1


def service_name(service: str, lang: str, ascii_mode: bool) -> str:
    names = {
        "shop": L("sklep", "shop"),
        "repair": L("naprawy", "repairs"),
        "train": L("trening", "training"),
        "travel": L("podróże", "travel"),
        "talk": L("rozmowy", "talk"),
        "rest": L("odpoczynek", "rest"),
    }
    return pick(lang, names.get(service, L(service, service)), ascii_mode)


def location_services(location_id: str, lang: str, ascii_mode: bool) -> str:
    return ", ".join(service_name(service, lang, ascii_mode) for service in LOCATIONS[location_id]["services"])


def nearest_location_with_service(state: GameState, services: set[str]) -> str:
    candidates = [
        loc_id
        for loc_id in locations_on_planet(state.planet)
        if services.intersection(LOCATIONS[loc_id]["services"])
    ]
    if not candidates:
        return nearest_location(state)
    return min(candidates, key=lambda loc_id: manhattan(state.position, location_position(loc_id, state.config)))


def command_list_for_services(services: tuple[str, ...]) -> str:
    commands: list[str] = []
    mapping = {
        "shop": "SHOP",
        "repair": "SHOP",
        "train": "SHOP",
        "talk": "TALK",
        "rest": "REST",
        "travel": "TRAVEL",
    }
    for service in services:
        command = mapping.get(service)
        if command and command not in commands:
            commands.append(command)
    for command in ("ATLAS", "DRIVE", "SCAN", "HELP"):
        if command not in commands:
            commands.append(command)
    return ", ".join(commands)


def location_at_position(planet: str, position: tuple[int, int], config: Config) -> str | None:
    for loc_id in locations_on_planet(planet):
        if location_position(loc_id, config) == position:
            return loc_id
    return None


def nearest_service_summary(state: GameState, service: str) -> str:
    loc_id = nearest_location_with_service(state, {service})
    distance = manhattan(state.position, location_position(loc_id, state.config))
    return f"{location_name(loc_id, state.lang, state.ascii_mode)} d={distance}"


def next_command_hint(state: GameState) -> str:
    loc_id = current_location(state)
    if loc_id:
        services = LOCATIONS[loc_id]["services"]
        if "shop" in services or "repair" in services or "train" in services:
            return "SHOP"
        if "talk" in services:
            return "TALK"
        if "rest" in services:
            return "REST"
        if "travel" in services:
            return "TRAVEL"
    return "DRIVE"


def show_intro(lang: str, ascii_mode: bool) -> None:
    print(
        box(
            t(lang, "app_title", ascii_mode),
            [t(lang, "intro_1", ascii_mode), t(lang, "intro_2", ascii_mode), t(lang, "intro_3", ascii_mode)],
        )
    )
    print(
        box(
            t(lang, "rules_title", ascii_mode),
            [
                t(lang, "rule_1", ascii_mode),
                t(lang, "rule_2", ascii_mode),
                t(lang, "rule_3", ascii_mode),
                t(lang, "rule_4", ascii_mode),
                t(lang, "rule_5", ascii_mode),
            ],
        )
    )
    print(
        box(
            t(lang, "review_title", ascii_mode),
            [
                t(lang, "review_1", ascii_mode),
                t(lang, "review_2", ascii_mode),
                t(lang, "review_3", ascii_mode),
            ],
        )
    )


def show_mission_summary(config: Config) -> None:
    lang = config.lang
    ascii_mode = config.ascii_mode
    money, kit = start_kit(config.difficulty)
    kit_text = [f"{money} SUNCOIN"] + [
        f"{amount} x {item_name(item, lang, ascii_mode)}" for item, amount in kit.items()
    ]
    start_loc = location_at_position(config.start_planet, config.start, config)
    if start_loc:
        start_loc_text = location_name(start_loc, lang, ascii_mode)
        start_actions = command_list_for_services(LOCATIONS[start_loc]["services"])
    else:
        start_loc_text = t(lang, "none", ascii_mode)
        start_actions = "ATLAS, DRIVE, SCAN, HELP"
    lines = [
        kv(t(lang, "mission_profile", ascii_mode), pick(lang, MISSION_PROFILES[config.profile]["name"], ascii_mode)),
        kv(t(lang, "mission_name", ascii_mode), config.name),
        kv(t(lang, "world_size", ascii_mode), f"{config.width} x {config.height} {t(lang, 'sector_units', ascii_mode)}"),
        kv(t(lang, "world_scale", ascii_mode), t(lang, "world_scale_value", ascii_mode)),
        kv(t(lang, "world_bounds", ascii_mode), f"x=0..{config.width - 1}, y=0..{config.height - 1}"),
        kv(
            t(lang, "start_position", ascii_mode),
            f"{planet_name(config.start_planet, lang, ascii_mode)} {pos_text(config.start)}",
        ),
        kv(
            t(lang, "goal_position", ascii_mode),
            f"{planet_name(config.goal_planet, lang, ascii_mode)} {pos_text(config.goal)}",
        ),
        kv(t(lang, "start_location_hint", ascii_mode), start_loc_text),
        kv(t(lang, "start_actions", ascii_mode), start_actions),
        kv(t(lang, "difficulty", ascii_mode), t(lang, config.difficulty, ascii_mode)),
        kv(t(lang, "specialty", ascii_mode), t(lang, config.specialty, ascii_mode)),
        kv(t(lang, "energy", ascii_mode), config.energy),
        kv(t(lang, "max_steps", ascii_mode), config.max_steps),
        t(lang, "step_limit_note", ascii_mode),
        kv(t(lang, "seed", ascii_mode), config.seed),
        kv(t(lang, "start_kit", ascii_mode), ", ".join(kit_text)),
        t(lang, "score_rules", ascii_mode),
    ]
    print(box(t(lang, "mission_title", ascii_mode), lines))
    print(box(t(lang, "commands_title", ascii_mode), [t(lang, "commands", ascii_mode)]))


def normalize_action(raw: str) -> str | None:
    value = raw.strip().upper()
    aliases = {
        "N": "N",
        "NORTH": "N",
        "P": "N",
        "POLNOC": "N",
        "PÓŁNOC": "N",
        "S": "S",
        "SOUTH": "S",
        "POLUDNIE": "S",
        "POŁUDNIE": "S",
        "E": "E",
        "EAST": "E",
        "WSCHOD": "E",
        "WSCHÓD": "E",
        "W": "W",
        "WEST": "W",
        "ZACHOD": "W",
        "ZACHÓD": "W",
        "SCAN": "SCAN",
        "SKAN": "SCAN",
        "ATLAS": "ATLAS",
        "RADAR": "ATLAS",
        "NAV": "ATLAS",
        "INV": "INV",
        "I": "INV",
        "EKWIPUNEK": "INV",
        "PLECAK": "INV",
        "SKILLS": "SKILLS",
        "UMIEJETNOSCI": "SKILLS",
        "UMIEJĘTNOŚCI": "SKILLS",
        "TALK": "TALK",
        "ROZMOWA": "TALK",
        "MOW": "TALK",
        "MÓW": "TALK",
        "SHOP": "SHOP",
        "SKLEP": "SHOP",
        "HANDEL": "SHOP",
        "REST": "REST",
        "ODPOCZYNEK": "REST",
        "DRIVE": "DRIVE",
        "JEDZ": "DRIVE",
        "JEDŹ": "DRIVE",
        "AUTO": "DRIVE",
        "PRZEJAZD": "DRIVE",
        "TRAVEL": "TRAVEL",
        "PODROZ": "TRAVEL",
        "PODRÓŻ": "TRAVEL",
        "LANG": "LANG",
        "JEZYK": "LANG",
        "JĘZYK": "LANG",
        "ASCII": "ASCII",
        "ZNAKI": "ASCII",
        "HELP": "HELP",
        "POMOC": "HELP",
        "H": "HELP",
        "QUIT": "QUIT",
        "Q": "QUIT",
        "KONIEC": "QUIT",
        "EXIT": "QUIT",
    }
    return aliases.get(value)


def movement_cost(state: GameState) -> int:
    cost = DIFFICULTY[state.config.difficulty]["move_cost"]
    if has_item(state, "reinforced_suspension") and cost > 1:
        cost -= 1
    return max(1, cost)


def damage_reduction(state: GameState, base: int, *items: str) -> int:
    reduction = state.skills.get("survival", 0)
    for item in items:
        if has_item(state, item):
            reduction += 2
    return max(0, base - reduction)


def nearest_element_text(state: GameState) -> str:
    candidates: list[tuple[int, str]] = []
    for (planet, x, y), element in state.world.items():
        if planet == state.planet and not element.used:
            candidates.append((manhattan(state.position, (x, y)), f"{element.kind} {pos_text((x, y))}"))
    if not candidates:
        return t(state.lang, "scan_no_elements", state.ascii_mode)
    distance, label = min(candidates, key=lambda item: item[0])
    return f"{label}, d={distance}"


def show_atlas(state: GameState) -> str:
    lang = state.lang
    ascii_mode = state.ascii_mode
    if state.atlas_blocked > state.steps and state.skills.get("scanning", 0) < 2:
        print(box(t(lang, "atlas_title", ascii_mode), [t(lang, "atlas_blocked", ascii_mode)]))
        return t(lang, "atlas_blocked", ascii_mode)
    loc_id = nearest_location(state)
    lines = [
        t(
            lang,
            "atlas_here",
            ascii_mode,
            planet=planet_name(state.planet, lang, ascii_mode),
            position=pos_text(state.position),
            location=location_name(loc_id, lang, ascii_mode),
        )
    ]
    ranked = sorted(
        locations_on_planet(state.planet),
        key=lambda loc: manhattan(state.position, location_position(loc, state.config)),
    )
    limit = 5 + min(3, state.skills.get("navigation", 0))
    for loc in ranked[:limit]:
        data = LOCATIONS[loc]
        pos = location_position(loc, state.config)
        services = location_services(loc, lang, ascii_mode)
        lines.append(
            t(
                lang,
                "atlas_line",
                ascii_mode,
                name=location_name(loc, lang, ascii_mode),
                pos=pos_text(pos),
                direction=direction_hint(state.position, pos, lang, ascii_mode),
                distance=manhattan(state.position, pos),
                services=services,
                danger=pick(lang, data["danger"], ascii_mode),
            )
        )
    help_loc = nearest_location_with_service(state, {"shop", "repair", "rest", "train"})
    safe_candidates = [loc for loc in locations_on_planet(state.planet) if location_danger_score(loc) <= 1]
    safe_loc = min(safe_candidates or ranked, key=lambda loc: manhattan(state.position, location_position(loc, state.config)))
    risk_loc = max(
        locations_on_planet(state.planet),
        key=lambda loc: (location_danger_score(loc), -manhattan(state.position, location_position(loc, state.config))),
    )
    lines.append(
        t(
            lang,
            "atlas_advice",
            ascii_mode,
            help=location_name(help_loc, lang, ascii_mode),
            safe=location_name(safe_loc, lang, ascii_mode),
            risk=location_name(risk_loc, lang, ascii_mode),
        )
    )
    if state.planet == state.config.goal_planet:
        route = direction_hint(state.position, state.config.goal, lang, ascii_mode)
    else:
        port = PLANETS[state.planet]["safe_port"]
        route = direction_hint(state.position, location_position(port, state.config), lang, ascii_mode)
        route += " -> TRAVEL"
    lines.append(t(lang, "atlas_route", ascii_mode, route=route))
    print(box(t(lang, "atlas_title", ascii_mode), lines))
    return lines[0]


def help_lines(state: GameState) -> list[str]:
    lang = state.lang
    ascii_mode = state.ascii_mode
    loc_id = current_location(state)
    nearest = nearest_location(state)
    lines = [
        t(
            lang,
            "help_here",
            ascii_mode,
            planet=planet_name(state.planet, lang, ascii_mode),
            position=pos_text(state.position),
            location=location_name(nearest, lang, ascii_mode),
        )
    ]
    if loc_id:
        lines.append(
            t(
                lang,
                "help_location",
                ascii_mode,
                location=location_name(loc_id, lang, ascii_mode),
                actions=command_list_for_services(LOCATIONS[loc_id]["services"]),
            )
        )
    else:
        lines.append(t(lang, "help_field", ascii_mode))
    lines.append(
        t(
            lang,
            "help_services",
            ascii_mode,
            shop=nearest_service_summary(state, "shop"),
            talk=nearest_service_summary(state, "talk"),
            port=nearest_service_summary(state, "travel"),
        )
    )
    lines.append(t(lang, "help_next", ascii_mode, command=next_command_hint(state)))
    return lines


def show_help(state: GameState) -> str:
    lines = help_lines(state)
    print(box(t(state.lang, "help_title", state.ascii_mode), lines))
    return " ".join(lines)


def show_inventory(state: GameState) -> str:
    lang = state.lang
    ascii_mode = state.ascii_mode
    lines = [kv(t(lang, "money", ascii_mode), state.money)]
    if not state.inventory:
        lines.append(t(lang, "none", ascii_mode))
    else:
        for item, amount in sorted(state.inventory.items()):
            desc = pick(lang, ITEMS[item][1], ascii_mode)
            lines.append(f"{amount} x {item_name(item, lang, ascii_mode)} - {desc}")
    print(box(t(lang, "inventory_title", ascii_mode), lines))
    return ", ".join(lines[:2])


def show_skills(state: GameState) -> str:
    lang = state.lang
    ascii_mode = state.ascii_mode
    lines = []
    for skill, level in state.skills.items():
        desc = pick(lang, SKILLS[skill][1], ascii_mode)
        lines.append(f"{skill_name(skill, lang, ascii_mode)}: {level}/3 - {desc}")
    print(box(t(lang, "skills_title", ascii_mode), lines))
    print(
        box(
            t(lang, "reputation_title", ascii_mode),
            [f"{faction_name(f, lang, ascii_mode)}: {value}" for f, value in state.reputation.items()],
        )
    )
    return lines[0] if lines else t(lang, "none", ascii_mode)


def scan_tip_text(state: GameState) -> str:
    lang = state.lang
    ascii_mode = state.ascii_mode
    loc_id = current_location(state)
    if loc_id:
        here = t(
            lang,
            "scan_here",
            ascii_mode,
            location=location_name(loc_id, lang, ascii_mode),
            actions=command_list_for_services(LOCATIONS[loc_id]["services"]),
        )
    else:
        here = t(lang, "scan_field", ascii_mode)
    return t(
        lang,
        "scan_tip",
        ascii_mode,
        shop=nearest_service_summary(state, "shop"),
        talk=nearest_service_summary(state, "talk"),
        port=nearest_service_summary(state, "travel"),
        here=here,
    )


def perform_scan(state: GameState) -> tuple[str, str]:
    if state.planet != state.config.goal_planet:
        return (
            t(state.lang, "scan_other_planet", state.ascii_mode, planet=planet_name(state.config.goal_planet, state.lang, state.ascii_mode)),
            f"{pick(state.lang, L('Cel jest na innej planecie. Szukaj portu.', 'Goal is on another planet. Look for a port.'), state.ascii_mode)} {scan_tip_text(state)}",
        )
    distance = manhattan(state.position, state.config.goal)
    nearest = nearest_element_text(state)
    return (
        t(
            state.lang,
            "scan_distance",
            state.ascii_mode,
            planet=planet_name(state.config.goal_planet, state.lang, state.ascii_mode),
            distance=distance,
            nearest=nearest,
        ),
        f"{pick(state.lang, L('Skan nie zużył energii, ale pomógł ocenić trasę.', 'Scan spent no energy but helped evaluate the route.'), state.ascii_mode)} {scan_tip_text(state)}",
    )


def apply_element(state: GameState, before_pos: tuple[int, int]) -> tuple[str | None, str | None]:
    key = (state.planet, *state.position)
    element = state.world.get(key)
    if element is None or element.used:
        loc_id = mark_location_visit(state)
        if loc_id:
            return location_name(loc_id, state.lang, state.ascii_mode), t(
                state.lang,
                "location_enter",
                state.ascii_mode,
                location=location_name(loc_id, state.lang, state.ascii_mode),
            )
        return None, None
    lang = state.lang
    ascii_mode = state.ascii_mode
    element.used = True
    if element.kind == "supply":
        gain = 13 + state.skills.get("scanning", 0) * 2
        money = 4 + state.skills.get("trade", 0)
        state.energy = clamp_energy(state, state.energy + gain)
        state.money += money
        state.bonus_count += 1
        msg = pick(lang, L(f"Magazyn energii: +{gain} energii, +{money} SUNCOIN.", f"Energy cache: +{gain} energy, +{money} SUNCOIN."), ascii_mode)
        add_history(state, msg)
        return pick(lang, L("magazyn energii", "energy cache"), ascii_mode), msg
    if element.kind == "storm":
        loss = damage_reduction(state, 9, "ion_shield", "thermal_armor")
        state.energy = clamp_energy(state, state.energy - loss)
        state.damage_count += 1
        msg = pick(lang, L(f"Pole burzy jonowej: -{loss} energii.", f"Ion storm field: -{loss} energy."), ascii_mode)
        add_history(state, msg)
        return pick(lang, L("pole burzy jonowej", "ion storm field"), ascii_mode), msg
    if element.kind == "station":
        gain = 18 + state.skills.get("mechanics", 0) * 4
        state.energy = clamp_energy(state, state.energy + gain)
        state.bonus_count += 1
        msg = pick(lang, L(f"Stacja serwisowa przywróciła {gain} energii.", f"Service station restored {gain} energy."), ascii_mode)
        add_history(state, msg)
        return pick(lang, L("stacja serwisowa", "service station"), ascii_mode), msg
    if element.kind == "toxic":
        loss = damage_reduction(state, 10, "toxic_filter")
        state.energy = clamp_energy(state, state.energy - loss)
        state.position = before_pos
        state.damage_count += 1
        msg = pick(lang, L(f"Skażona strefa odrzuciła łazik: -{loss} energii.", f"Toxic zone pushed the rover back: -{loss} energy."), ascii_mode)
        add_history(state, msg)
        return pick(lang, L("skażona strefa", "toxic zone"), ascii_mode), msg
    if element.kind == "tunnel" and element.target:
        loss = max(0, 4 - state.skills.get("navigation", 0))
        state.energy = clamp_energy(state, state.energy - loss)
        state.position = element.target
        state.bonus_count += 1
        msg = pick(lang, L(f"Tunel magnetyczny przeniósł łazik na {pos_text(element.target)}: -{loss} energii.", f"Magnetic tunnel moved the rover to {pos_text(element.target)}: -{loss} energy."), ascii_mode)
        add_history(state, msg)
        mark_location_visit(state)
        return pick(lang, L("tunel magnetyczny", "magnetic tunnel"), ascii_mode), msg
    return None, None


def maybe_first_move_reward(state: GameState) -> tuple[str | None, str | None]:
    if "first_move" in state.flags:
        return None, None
    state.flags.add("first_move")
    achievement = add_achievement(state, L("Pierwszy Ślad w Czerwonym Pyle", "First Trace in Red Dust"))
    lines = [t(state.lang, "guide_first", state.ascii_mode)]
    if state.config.difficulty == "easy":
        state.money += 5
        add_item(state, "signal_marker", 1)
        lines.append(t(state.lang, "guide_gift", state.ascii_mode))
    print(box(t(state.lang, "guide_title", state.ascii_mode), lines))
    event = t(state.lang, "achievement", state.ascii_mode, name=achievement) if achievement else None
    explain = " ".join(lines)
    add_history(state, explain)
    return event, explain


def perform_move(state: GameState, action: str) -> tuple[str | None, str | None, str]:
    deltas = {"N": (0, -1), "S": (0, 1), "E": (1, 0), "W": (-1, 0)}
    dx, dy = deltas[action]
    before = state.position
    target = (before[0] + dx, before[1] + dy)
    if not inside(state.config, target):
        state.energy = clamp_energy(state, state.energy - 1)
        state.damage_count += 1
        msg = t(state.lang, "border_hit", state.ascii_mode)
        add_history(state, msg)
        return None, None, msg
    cost = movement_cost(state)
    state.energy = clamp_energy(state, state.energy - cost)
    state.position = target
    event, guide = maybe_first_move_reward(state)
    element, explain = apply_element(state, before)
    explain_parts = [t(state.lang, "move_cost", state.ascii_mode, cost=cost)]
    if explain:
        explain_parts.append(explain)
    if guide and event:
        explain_parts.append(guide)
    return element, event, " ".join(explain_parts)


def perform_rest(state: GameState) -> tuple[str | None, str]:
    loc_id = current_location(state)
    if loc_id and "rest" in LOCATIONS[loc_id]["services"]:
        gain = 15 + state.skills.get("survival", 0) * 3 + state.skills.get("mechanics", 0) * 2
        if loc_id == "steam_garden":
            gain += 8
        state.energy = clamp_energy(state, state.energy + gain)
        msg = t(state.lang, "rest_station", state.ascii_mode, gain=gain)
        add_history(state, msg)
        return location_name(loc_id, state.lang, state.ascii_mode), msg
    gain = 4 + state.skills.get("survival", 0)
    state.energy = clamp_energy(state, state.energy + gain)
    msg = t(state.lang, "rest_field", state.ascii_mode, gain=gain)
    add_history(state, msg)
    return None, msg


def drive_cost(state: GameState, destination: tuple[int, int]) -> int:
    distance = manhattan(state.position, destination)
    divisor = 5 + min(3, state.skills.get("navigation", 0))
    return max(1, movement_cost(state) + (distance + divisor - 1) // divisor)


def perform_drive(state: GameState) -> tuple[str | None, str | None, str]:
    lang = state.lang
    ascii_mode = state.ascii_mode
    routes: list[tuple[str, str]] = []
    for loc_id in sorted(
        locations_on_planet(state.planet),
        key=lambda loc: manhattan(state.position, location_position(loc, state.config)),
    ):
        pos = location_position(loc_id, state.config)
        if pos == state.position:
            continue
        cost = drive_cost(state, pos)
        if cost > state.energy:
            continue
        routes.append(
            (
                loc_id,
                t(
                    lang,
                    "drive_option",
                    ascii_mode,
                    name=location_name(loc_id, lang, ascii_mode),
                    pos=pos_text(pos),
                    distance=manhattan(state.position, pos),
                    cost=cost,
                    services=location_services(loc_id, lang, ascii_mode),
                ),
            )
        )
    if not routes:
        message = t(lang, "drive_no_energy", ascii_mode)
        if len(locations_on_planet(state.planet)) <= 1:
            message = t(lang, "drive_no_locations", ascii_mode)
        print(box(t(lang, "drive_title", ascii_mode), [message]))
        return None, None, message
    choice = choose_from_numbered(lang, ascii_mode, "drive_destination", routes, allow_back=True)
    if choice is None:
        loc_id = current_location(state)
        loc_name = location_name(loc_id, lang, ascii_mode) if loc_id else None
        return loc_name, None, t(lang, "back", ascii_mode)
    before = state.position
    destination = location_position(choice, state.config)
    cost = drive_cost(state, destination)
    state.energy = clamp_energy(state, state.energy - cost)
    state.position = destination
    mark_location_visit(state)
    event, guide = maybe_first_move_reward(state)
    location = location_name(choice, lang, ascii_mode)
    message = t(lang, "drive_result", ascii_mode, location=location, cost=cost)
    _, location_message = apply_element(state, before)
    parts = [message]
    if location_message:
        parts.append(location_message)
    if guide and event:
        parts.append(guide)
    full = " ".join(parts)
    add_history(state, full)
    return location, event, full


def item_list_text(state: GameState) -> str:
    if not state.inventory:
        return t(state.lang, "none", state.ascii_mode)
    return ", ".join(
        f"{amount}x {item_name(item, state.lang, state.ascii_mode)}"
        for item, amount in sorted(state.inventory.items())
    )


def apply_effects(state: GameState, effects: dict[str, object]) -> str:
    lang = state.lang
    ascii_mode = state.ascii_mode
    parts: list[str] = []
    if "energy" in effects:
        change = int(effects["energy"])
        state.energy = clamp_energy(state, state.energy + change)
        parts.append(f"{t(lang, 'energy', ascii_mode)} {change:+d}")
    if "money" in effects:
        change = int(effects["money"])
        state.money = max(0, state.money + change)
        parts.append(f"SUNCOIN {change:+d}")
    for item, amount in dict(effects.get("items", {})).items():
        add_item(state, item, int(amount))
        parts.append(f"{item_name(item, lang, ascii_mode)} {int(amount):+d}")
    for item, amount in dict(effects.get("remove_items", {})).items():
        remove_item(state, item, int(amount))
        parts.append(f"{item_name(item, lang, ascii_mode)} {-int(amount):+d}")
    for faction, amount in dict(effects.get("rep", {})).items():
        add_reputation(state, faction, int(amount))
        parts.append(f"{faction_name(faction, lang, ascii_mode)} {int(amount):+d}")
    for skill, amount in dict(effects.get("skills", {})).items():
        before = state.skills.get(skill, 0)
        add_skill(state, skill, int(amount))
        after = state.skills.get(skill, 0)
        if after != before:
            parts.append(f"{skill_name(skill, lang, ascii_mode)} {before}->{after}")
    if "score" in effects:
        bonus = int(effects["score"])
        state.score_bonus += bonus
        parts.append(f"score {bonus:+d}")
    if effects.get("damage"):
        state.damage_count += int(effects["damage"])
    if effects.get("bonus"):
        state.bonus_count += int(effects["bonus"])
    if "flag" in effects:
        state.flags.add(str(effects["flag"]))
    return ", ".join(parts) if parts else t(lang, "none", ascii_mode)


NPCS = {
    "erazm": {
        "planet": "mars",
        "locations": ("old_observatory", "heliopolis", "solar_bazaar"),
        "name": L("Erazm, Stary Strażnik Sygnału", "Erasmus, the Old Signal Keeper"),
        "role": L("przewodnik i filozof bezpiecznej wyprawy", "guide and philosopher of safe expeditions"),
        "intro": L(
            "Erazm mówi powoli, jakby każde słowo musiało przejść przez stare radio. Uczy, że najkrótsza droga nie zawsze jest najtańsza.",
            "Erasmus speaks slowly, as if every word must pass through an old radio. He teaches that the shortest route is not always the cheapest.",
        ),
        "options": (
            {
                "text": L("Zapytaj, jak przeżyć pierwsze kroki.", "Ask how to survive the first steps."),
                "result": L("Erazm radzi: ATLAS, sklep, odpoczynek. Daje ci znacznik sygnału.", "Erasmus advises: ATLAS, shop, rest. He gives you a signal marker."),
                "effects": {"items": {"signal_marker": 1}, "skills": {"navigation": 1}, "flag": "erazm_basic"},
                "not_flag": "erazm_basic",
            },
            {
                "text": L("Poproś o głębszą lekcję o zaufaniu.", "Ask for a deeper lesson about trust."),
                "result": L("Strażnik tłumaczy, że reputacja jest paliwem społecznym. Zyskujesz Dyplomację.", "The keeper explains reputation as social fuel. You gain Diplomacy."),
                "effects": {"skills": {"diplomacy": 1}, "rep": {"colonists": 1}},
                "requires": {"skill_min": {"navigation": 1}},
            },
            {
                "text": L("Pokaż radio negocjacyjne i poproś o kalibrację.", "Show the negotiator radio and ask for calibration."),
                "result": L("Radio zaczyna łapać spokojniejsze częstotliwości. Negocjacja rośnie.", "The radio catches calmer frequencies. Negotiation improves."),
                "effects": {"skills": {"negotiation": 1}, "score": 15},
                "requires": {"items": {"negotiator_radio": 1}},
            },
        ),
    },
    "mira": {
        "planet": "mars",
        "locations": ("heliopolis",),
        "name": L("Mira Nowak", "Mira Nowak"),
        "role": L("liderka Heliopolis", "leader of Heliopolis"),
        "intro": L("Mira zna imię każdego kolonisty i każdą dziurę w filtrach miasta. Nie ufa obietnicom, ale szanuje czyny.", "Mira knows every colonist and every leak in the city's filters. She distrusts promises but respects deeds."),
        "options": (
            {
                "text": L("Pomóż naprawić mały nadajnik miasta.", "Help repair the town's small transmitter."),
                "result": L("Nadajnik wraca do życia. Koloniści zapamiętają pomoc.", "The transmitter returns to life. The colonists will remember your help."),
                "effects": {"energy": -4, "rep": {"colonists": 2}, "money": 8, "score": 20},
            },
            {
                "text": L("Poproś o glejt kolonistów.", "Ask for a colonist pass."),
                "result": L("Mira daje glejt. Teraz część patroli potraktuje cię spokojniej.", "Mira gives you a pass. Some patrols will treat you more calmly now."),
                "effects": {"items": {"colonist_pass": 1}},
                "requires": {"rep_min": {"colonists": 2}},
            },
            {
                "text": L("Kup rację energetyczną dla załogi.", "Buy an energy ration for the crew."),
                "result": L("Racja jest prosta, ale działa.", "The ration is simple, but it works."),
                "effects": {"money": -7, "energy": 14},
                "requires": {"money": 7},
            },
        ),
    },
    "janek": {
        "planet": "mars",
        "locations": ("heliopolis", "solar_bazaar"),
        "name": L("Marek Sadowski", "Marek Sadowski"),
        "role": L("mechanik od rzeczy niemożliwych", "mechanic of impossible fixes"),
        "intro": L("Marek puka w pancerz łazika i słyszy więcej niż komputer diagnostyczny.", "Marek taps the rover hull and hears more than a diagnostic computer."),
        "options": (
            {
                "text": L("Zapłać za porządną naprawę.", "Pay for a solid repair."),
                "result": L("Marek wzmacnia przewody i zostawia zapasową obejmę.", "Marek reinforces the wiring and leaves a spare clamp."),
                "effects": {"money": -14, "energy": 28, "rep": {"traders": 1}},
                "requires": {"money": 14},
            },
            {
                "text": L("Poproś o lekcję mechaniki.", "Ask for a mechanics lesson."),
                "result": L("Po godzinie z kluczem rozumiesz, co brzmi źle zanim się zepsuje.", "After an hour with a wrench you know what sounds wrong before it breaks."),
                "effects": {"money": -18, "skills": {"mechanics": 1}},
                "requires": {"money": 18},
            },
            {
                "text": L("Oddaj zestaw naprawczy, żeby pomógł kolonistom.", "Donate a repair kit to help the colonists."),
                "result": L("Marek milczy chwilę, potem dopisuje twoje imię do tablicy zaufanych.", "Marek is silent for a moment, then adds your name to the trusted board."),
                "effects": {"remove_items": {"repair_kit": 1}, "rep": {"colonists": 2, "traders": 1}, "score": 25},
                "requires": {"items": {"repair_kit": 1}},
            },
        ),
    },
    "lena": {
        "planet": "mars",
        "locations": ("ares_lab",),
        "name": L("Doktor Helena Król", "Doctor Helena Krol"),
        "role": L("badaczka starych próbek", "researcher of old samples"),
        "intro": L("Helena mówi szybko, ale słucha uważnie. Dla niej każda skała jest listem z przeszłości.", "Helena speaks quickly but listens carefully. To her every rock is a letter from the past."),
        "options": (
            {
                "text": L("Zbierz próbkę ręcznie w strefie ryzyka.", "Collect a sample manually in a risky zone."),
                "result": L("Próbka jest cenna, choć kosztowała trochę energii.", "The sample is valuable, though it cost energy."),
                "effects": {"energy": -8, "money": 18, "rep": {"scientists": 2}, "skills": {"survival": 1}},
            },
            {
                "text": L("Wyślij drona zwiadowczego po próbkę.", "Send a scout drone for the sample."),
                "result": L("Dron wraca z czystą próbką. Helena jest zachwycona.", "The drone returns with a clean sample. Helena is delighted."),
                "effects": {"money": 22, "rep": {"scientists": 3}, "skills": {"scanning": 1}, "score": 30},
                "requires": {"items": {"scout_drone": 1}},
            },
            {
                "text": L("Poproś o szkolenie skanowania.", "Ask for scanning training."),
                "result": L("Helena pokazuje, jak odróżnić echo skały od echa maszyny.", "Helena shows how to tell a rock echo from a machine echo."),
                "effects": {"money": -20, "skills": {"scanning": 1}},
                "requires": {"money": 20},
            },
        ),
    },
    "selim": {
        "planet": "mars",
        "locations": ("solar_bazaar",),
        "name": L("Selim Demir z Istanbulu", "Selim Demir from Istanbul"),
        "role": L("wędrowny kupiec i kolekcjoner opowieści", "wandering trader and collector of stories"),
        "intro": L("Selim pachnie kawą, ozonem i rozgrzanym metalem. Sprzedaje części, ale naprawdę handluje informacją.", "Selim smells of coffee, ozone and warm metal. He sells parts, but truly trades information."),
        "options": (
            {
                "text": L("Kup filtr toksyn po normalnej cenie.", "Buy a toxin filter at normal price."),
                "result": L("Filtr jest sprawdzony, z pieczęcią bazaru.", "The filter is tested, bearing the bazaar seal."),
                "effects": {"money": -22, "items": {"toxic_filter": 1}, "rep": {"traders": 1}},
                "requires": {"money": 22},
            },
            {
                "text": L("Targuj się o cenę filtra.", "Haggle over the filter price."),
                "result": L("Selim śmieje się i schodzi z ceny, bo lubi dobrą rozmowę.", "Selim laughs and lowers the price because he enjoys good talk."),
                "effects": {"money": -16, "items": {"toxic_filter": 1}, "rep": {"traders": 1}},
                "requires": {"money": 16, "skill_min": {"negotiation": 1}},
            },
            {
                "text": L("Wymień znacznik sygnału za sekret trasy.", "Trade a signal marker for a route secret."),
                "result": L("Selim rysuje trasę bez rysowania mapy: dwa kroki wschód, potem szukaj portu.", "Selim describes a route without drawing a map: two east, then look for the port."),
                "effects": {"remove_items": {"signal_marker": 1}, "skills": {"navigation": 1}, "score": 20},
                "requires": {"items": {"signal_marker": 1}},
            },
        ),
    },
    "wera": {
        "planet": "mars",
        "locations": ("rust_fort",),
        "name": L("Wera Rdzawa", "Vera Rust"),
        "role": L("strażniczka Fortu", "keeper of the Fort gate"),
        "intro": L("Wera nie krzyczy. Wystarczy, że opiera rękę na terminalu bramy.", "Vera does not shout. Her hand resting on the gate terminal is enough."),
        "options": (
            {
                "text": L("Zapłać myto i jedź dalej.", "Pay the toll and move on."),
                "result": L("Fort pamięta, że nie robiłeś problemów.", "The Fort remembers you did not cause trouble."),
                "effects": {"money": -10, "rep": {"raiders": 1}},
                "requires": {"money": 10},
            },
            {
                "text": L("Negocjuj układ bez przemocy.", "Negotiate a non-violent deal."),
                "result": L("Wera przepuszcza cię, bo szanuje spokojną odwagę.", "Vera lets you pass because she respects calm courage."),
                "effects": {"rep": {"raiders": 2}, "skills": {"calm": 1}},
                "requires": {"skill_min": {"negotiation": 1}},
            },
            {
                "text": L("Pokaż glejt kolonistów i poproś o zawieszenie sporu.", "Show the colonist pass and ask for a truce."),
                "result": L("Wera nie lubi kolonistów, ale rozumie wagę pieczęci. Przejście otwarte.", "Vera dislikes colonists, but understands the seal. Passage opens."),
                "effects": {"rep": {"colonists": 1, "raiders": 1}, "score": 20},
                "requires": {"items": {"colonist_pass": 1}},
            },
        ),
    },
    "nela": {
        "planet": "europa",
        "locations": ("ice_port",),
        "name": L("Nela Voss", "Nela Voss"),
        "role": L("pilotka Portu Lodowego", "pilot of Ice Port"),
        "intro": L("Nela ma głos spokojny jak lód, który jeszcze nie pękł. Wie, które przeloty kończą się legendą.", "Nela's voice is calm like ice before it cracks. She knows which flights become legends."),
        "options": (
            {
                "text": L("Zapłać za bezpieczną poradę nawigacyjną.", "Pay for safe navigation advice."),
                "result": L("Nela zaznacza bezpieczne szczeliny i uczy słuchać lodu.", "Nela marks safe cracks and teaches you to listen to ice."),
                "effects": {"money": -12, "skills": {"navigation": 1}},
                "requires": {"money": 12},
            },
            {
                "text": L("Poproś o tani, ryzykowny kontakt transportowy.", "Ask for a cheap risky transport contact."),
                "result": L("Dostajesz kod do lotu towarowego, ale Nela ostrzega: tanio znaczy nerwowo.", "You get a cargo flight code, but Nela warns: cheap means tense."),
                "effects": {"items": {"signal_marker": 1}, "score": 10},
            },
            {
                "text": L("Pokaż pancerz kriogeniczny i poproś o trasę pod lodem.", "Show cryo armor and ask for an under-ice route."),
                "result": L("Nela zdradza skrót pod błękitną płytą.", "Nela reveals a shortcut under the blue plate."),
                "effects": {"score": 30, "skills": {"survival": 1}},
                "requires": {"items": {"cryo_armor": 1}},
            },
        ),
    },
    "oskar": {
        "planet": "europa",
        "locations": ("deep_lab",),
        "name": L("Profesor Oskar Rej", "Professor Oskar Rej"),
        "role": L("badacz oceanu pod lodem", "researcher of the ocean under ice"),
        "intro": L("Oskar mówi o lodzie jak o bibliotece, w której każda rysa jest zdaniem.", "Oskar speaks of ice as a library where every crack is a sentence."),
        "options": (
            {
                "text": L("Oddaj dane ze skanera do analizy.", "Give scanner data for analysis."),
                "result": L("Oskar znajduje wzór w szumie. Twoje Skanowanie rośnie.", "Oskar finds a pattern in the noise. Your Scanning improves."),
                "effects": {"skills": {"scanning": 1}, "rep": {"scientists": 1}},
                "requires": {"skill_min": {"scanning": 1}},
            },
            {
                "text": L("Zgódź się na ryzykowny eksperyment lodowy.", "Agree to a risky ice experiment."),
                "result": L("Łazik drży, ale eksperyment działa. Zyskujesz wiedzę i premię.", "The rover trembles, but the experiment works. You gain knowledge and bonus."),
                "effects": {"energy": -10, "score": 45, "skills": {"survival": 1}, "rep": {"scientists": 2}},
            },
            {
                "text": L("Kup pancerz kriogeniczny z magazynu laboratorium.", "Buy cryo armor from the lab storage."),
                "result": L("Pancerz wygląda ciężko, ale Europa przestaje gryźć tak mocno.", "The armor looks heavy, but Europa bites less."),
                "effects": {"money": -24, "items": {"cryo_armor": 1}},
                "requires": {"money": 24},
            },
        ),
    },
    "inka": {
        "planet": "europa",
        "locations": ("ice_cathedral", "black_fissure"),
        "name": L("Inka Szept", "Inka Whisper"),
        "role": L("przewodniczka po pęknięciach", "guide through fractures"),
        "intro": L("Inka czasem odpowiada ciszą. Na Europie cisza bywa dokładniejsza od radaru.", "Inka sometimes answers with silence. On Europa silence can be more precise than radar."),
        "options": (
            {
                "text": L("Poproś o naukę czytania lodu.", "Ask to learn ice-reading."),
                "result": L("Uczysz się, że trasa ma dźwięk, zanim ma kształt.", "You learn that a route has sound before it has shape."),
                "effects": {"money": -15, "skills": {"navigation": 1}},
                "requires": {"money": 15},
            },
            {
                "text": L("Zaufaj jej i pojedź przez cichy tunel.", "Trust her and drive through the silent tunnel."),
                "result": L("Tunel skraca drogę i zostawia w pamięci niepokojące echo.", "The tunnel shortens the route and leaves an uneasy echo."),
                "effects": {"energy": -4, "score": 35, "rep": {"colonists": 1}},
            },
            {
                "text": L("Użyj znacznika sygnału, żeby oznaczyć bezpieczny powrót.", "Use a signal marker to mark a safe return."),
                "result": L("Inka kiwa głową. To była decyzja kogoś, kto chce wrócić żywy.", "Inka nods. That was the choice of someone who wants to return alive."),
                "effects": {"remove_items": {"signal_marker": 1}, "rep": {"colonists": 2}, "skills": {"survival": 1}},
                "requires": {"items": {"signal_marker": 1}},
            },
        ),
    },
    "bruno": {
        "planet": "europa",
        "locations": ("ice_port", "cracked_dome"),
        "name": L("Bruno Kaldera", "Bruno Caldera"),
        "role": L("przemytnik tlenu", "oxygen smuggler"),
        "intro": L("Bruno sprzedaje powietrze tak, jak inni sprzedają plotki: z uśmiechem i ukrytym haczykiem.", "Bruno sells air like others sell rumors: with a smile and a hidden hook."),
        "options": (
            {
                "text": L("Kup tani zapas tlenu i energii.", "Buy a cheap oxygen and energy reserve."),
                "result": L("Towar działa, ale nie pytasz, skąd pochodzi.", "The goods work, but you do not ask where they came from."),
                "effects": {"money": -9, "energy": 16, "rep": {"raiders": 1}},
                "requires": {"money": 9},
            },
            {
                "text": L("Przyłap go na kłamstwie i negocjuj uczciwą cenę.", "Catch his lie and negotiate a fair price."),
                "result": L("Bruno traci pewność siebie. Cena spada.", "Bruno loses confidence. The price drops."),
                "effects": {"money": -6, "energy": 16, "skills": {"negotiation": 1}},
                "requires": {"skill_min": {"negotiation": 1}, "money": 6},
            },
            {
                "text": L("Odmów i zgłoś sprawę Siostrze Marze.", "Refuse and report it to Sister Mara."),
                "result": L("Bruno znika, ale Kopuła oddycha spokojniej.", "Bruno disappears, but the Dome breathes easier."),
                "effects": {"rep": {"colonists": 2, "raiders": -1}, "score": 25},
            },
        ),
    },
    "mara": {
        "planet": "europa",
        "locations": ("cracked_dome", "ice_cathedral"),
        "name": L("Siostra Mara", "Sister Mara"),
        "role": L("opiekunka Pękniętej Kopuły", "caretaker of the Cracked Dome"),
        "intro": L("Mara nie pyta, czy zasługujesz na pomoc. Pyta tylko, czy potem pomożesz komuś dalej.", "Mara does not ask if you deserve help. She only asks whether you will help someone after."),
        "options": (
            {
                "text": L("Pomóż przy ewakuacji chorych.", "Help evacuate the sick."),
                "result": L("Tracisz czas i energię, ale zyskujesz zaufanie ludzi.", "You lose time and energy, but gain people's trust."),
                "effects": {"energy": -6, "rep": {"colonists": 3}, "score": 35},
            },
            {
                "text": L("Poproś o regenerację załogi.", "Ask for crew recovery."),
                "result": L("Mara dzieli zapasy bez targowania.", "Mara shares supplies without bargaining."),
                "effects": {"energy": 20},
                "requires": {"rep_min": {"colonists": 1}},
            },
            {
                "text": L("Przekaż 10 SUNCOIN na filtr kopuły.", "Donate 10 SUNCOIN for the dome filter."),
                "result": L("Filtr zaskakuje. W raportach Kopuły twoje imię świeci krótko i jasno.", "The filter starts. In the Dome reports your name glows briefly and clearly."),
                "effects": {"money": -10, "rep": {"colonists": 2}, "score": 20},
                "requires": {"money": 10},
            },
        ),
    },
    "livia": {
        "planet": "venus",
        "locations": ("cloud_city",),
        "name": L("Ambasadorka Livia Sorn", "Ambassador Livia Sorn"),
        "role": L("mistrzyni przepustek i trudnych rozmów", "mistress of permits and difficult talks"),
        "intro": L("Livia prowadzi rozmowę jak lot balonem: lekko, ale każdy ruch ma wysokość.", "Livia conducts conversation like a balloon flight: light, but every movement has altitude."),
        "options": (
            {
                "text": L("Poproś o lekcję dyplomacji.", "Ask for a diplomacy lesson."),
                "result": L("Uczysz się mówić tak, żeby druga strona usłyszała własną godność.", "You learn to speak so the other side hears its own dignity."),
                "effects": {"money": -18, "skills": {"diplomacy": 1}},
                "requires": {"money": 18},
            },
            {
                "text": L("Poproś o przepustkę dyplomatyczną.", "Ask for a diplomatic pass."),
                "result": L("Livia podpisuje przepustkę. Nie jest darmowa: wymagała reputacji.", "Livia signs the pass. It is not free: it required reputation."),
                "effects": {"items": {"diplomatic_pass": 1}, "rep": {"traders": 1}, "score": 30},
                "requires": {"skill_min": {"diplomacy": 2, "negotiation": 1}, "rep_min": {"traders": 1}},
            },
            {
                "text": L("Użyj radia negocjacyjnego, by wyciszyć spór kupców.", "Use the negotiator radio to calm a merchant dispute."),
                "result": L("Kanał milknie, potem wraca spokojniejszy. Kupcy są pod wrażeniem.", "The channel goes silent, then returns calmer. Merchants are impressed."),
                "effects": {"rep": {"traders": 2}, "skills": {"negotiation": 1}},
                "requires": {"items": {"negotiator_radio": 1}},
            },
        ),
    },
    "kaja": {
        "planet": "venus",
        "locations": ("glass_market",),
        "name": L("Karolina Madej", "Karolina Madej"),
        "role": L("właścicielka sklepu w Szklanym Rynku", "owner of a Glass Market shop"),
        "intro": L("Karolina pakuje części w papier cienki jak mgła. Ceny ma wysokie, ale jakość jeszcze wyższą.", "Karolina wraps parts in paper thin as mist. Her prices are high, but quality higher."),
        "options": (
            {
                "text": L("Kup uszczelki chmurowe.", "Buy cloud seals."),
                "result": L("Uszczelki trzymają nawet kwaśną mgłę.", "The seals hold even against acid mist."),
                "effects": {"money": -24, "items": {"cloud_seals": 1}},
                "requires": {"money": 24},
            },
            {
                "text": L("Negocjuj pakiet osłon.", "Negotiate a shield package."),
                "result": L("Karolina docenia styl rozmowy i dorzuca tanią baterię osłony.", "Karolina appreciates your style and adds a cheap shield battery."),
                "effects": {"money": -30, "items": {"cloud_seals": 1, "ion_shield": 1}},
                "requires": {"money": 30, "skill_min": {"trade": 1}},
            },
            {
                "text": L("Oddaj dane z Archiwum Burz za rabat.", "Trade Storm Archive data for a discount."),
                "result": L("Dane są warte więcej niż monety. Karolina zaczyna cię szanować.", "Data is worth more than coins. Karolina begins to respect you."),
                "effects": {"items": {"cloud_seals": 1}, "rep": {"traders": 2}},
                "requires": {"flags": ("storm_archive_data",)},
            },
        ),
    },
    "tymon": {
        "planet": "venus",
        "locations": ("balloon_port",),
        "name": L("Tomasz Baran", "Tomasz Baran"),
        "role": L("pilot balonowy", "balloon pilot"),
        "intro": L("Tomasz twierdzi, że nie istnieją złe lądowania, tylko zbyt nudne opowieści.", "Tomasz claims there are no bad landings, only boring stories."),
        "options": (
            {
                "text": L("Kup lekcję lotu przez burzę.", "Buy a lesson in flying through storms."),
                "result": L("Po lekcji rozumiesz, że panika waży więcej niż balast.", "After the lesson you know panic weighs more than ballast."),
                "effects": {"money": -14, "skills": {"calm": 1}},
                "requires": {"money": 14},
            },
            {
                "text": L("Zaproponuj spokojny kontrakt transportowy.", "Offer a calm transport contract."),
                "result": L("Tomasz obiecuje lepszą cenę przy kolejnej podróży.", "Tomasz promises a better price on the next journey."),
                "effects": {"rep": {"traders": 1}, "score": 15},
                "requires": {"skill_min": {"negotiation": 1}},
            },
            {
                "text": L("Poproś o ryzykowny skrót przez chmury.", "Ask for a risky shortcut through the clouds."),
                "result": L("Skrót działa, ale łazik zapamięta turbulencje.", "The shortcut works, but the rover will remember the turbulence."),
                "effects": {"energy": -7, "score": 35},
            },
        ),
    },
    "noemi": {
        "planet": "venus",
        "locations": ("storm_archive",),
        "name": L("Archiwistka Noemi", "Archivist Noemi"),
        "role": L("strażniczka tras zapisanych w burzach", "keeper of routes written in storms"),
        "intro": L("Noemi nie przechowuje map. Przechowuje pytania, które prowadzą dalej niż mapy.", "Noemi does not store maps. She stores questions that lead farther than maps."),
        "options": (
            {
                "text": L("Studiuj archiwum tras.", "Study the route archive."),
                "result": L("Dostajesz dane Archiwum Burz i lepsze rozumienie kierunków.", "You receive Storm Archive data and a better grasp of directions."),
                "effects": {"skills": {"navigation": 1}, "flag": "storm_archive_data", "score": 25},
            },
            {
                "text": L("Zapłać za trening handlu informacją.", "Pay for training in information trade."),
                "result": L("Uczysz się, kiedy milczenie jest walutą.", "You learn when silence is a currency."),
                "effects": {"money": -16, "skills": {"trade": 1}},
                "requires": {"money": 16},
            },
            {
                "text": L("Pokaż skaner i poproś o ukryte sygnały.", "Show the scanner and ask for hidden signals."),
                "result": L("Noemi znajduje echo starej kapsuły danych.", "Noemi finds the echo of an old data capsule."),
                "effects": {"skills": {"scanning": 1}, "score": 20},
                "requires": {"skill_min": {"scanning": 1}},
            },
        ),
    },
    "rafiq": {
        "planet": "venus",
        "locations": ("glass_market", "cloud_city"),
        "name": L("Rafiq Almaz", "Rafiq Almaz"),
        "role": L("kolekcjoner modułów", "module collector"),
        "intro": L("Rafiq nie pyta, ile coś kosztuje. Pyta, jaką historię niesie.", "Rafiq does not ask what something costs. He asks what story it carries."),
        "options": (
            {
                "text": L("Wymień wabik sygnału na emiter soniczny.", "Trade a decoy beacon for a sonic emitter."),
                "result": L("Rafiq lubi wymiany, które ratują życie bez hałasu.", "Rafiq likes trades that save lives without noise."),
                "effects": {"remove_items": {"decoy_beacon": 1}, "items": {"sonic_emitter": 1}},
                "requires": {"items": {"decoy_beacon": 1}},
            },
            {
                "text": L("Kup laser górniczy.", "Buy a mining laser."),
                "result": L("Laser jest narzędziem, nie bronią. Rafiq powtarza to dwa razy.", "The laser is a tool, not a weapon. Rafiq repeats this twice."),
                "effects": {"money": -35, "items": {"mining_laser": 1}},
                "requires": {"money": 35},
            },
            {
                "text": L("Opowiedz mu historię wyprawy za mały moduł.", "Tell him your expedition story for a small module."),
                "result": L("Historia wystarcza. Dostajesz wabik sygnału.", "The story is enough. You receive a decoy beacon."),
                "effects": {"items": {"decoy_beacon": 1}, "rep": {"traders": 1}},
                "requires": {"rep_min": {"traders": 1}},
            },
        ),
    },
    "alicja_grom": {
        "planet": "mars",
        "locations": ("helium_mine",),
        "name": L("Alicja Grom", "Alicja Grom"),
        "role": L("kierowniczka Kopalni Helu-3", "chief of the Helium-3 Mine"),
        "intro": L("Alicja mówi krótko, bo pod ziemią każda minuta kosztuje tlen. Szanuje tych, którzy rozumieją cenę paliwa.", "Alicja speaks briefly because underground every minute costs oxygen. She respects those who understand the price of fuel."),
        "options": (
            {
                "text": L("Pomóż ustabilizować pompę helu.", "Help stabilize the helium pump."),
                "result": L("Pompa wraca do rytmu. Górnicy płacą uczciwie, choć nikt nie bije braw.", "The pump returns to rhythm. The miners pay fairly, though nobody applauds."),
                "effects": {"energy": -5, "money": 20, "rep": {"colonists": 2}, "skills": {"mechanics": 1}},
            },
            {
                "text": L("Poproś o paliwo dla łazika.", "Ask for fuel for the rover."),
                "result": L("Alicja wydaje małą kapsułę paliwową i ostrzega, żeby nie marnować trasy.", "Alicja hands over a small fuel capsule and warns you not to waste the route."),
                "effects": {"energy": 22, "rep": {"colonists": -1}},
                "requires": {"rep_min": {"colonists": 2}},
            },
            {
                "text": L("Użyj mechaniki, by wykryć niebezpieczny zawór.", "Use mechanics to detect a dangerous valve."),
                "result": L("Zawór zostaje zamknięty przed awarią. Kopalnia zapamięta twoje opanowanie.", "The valve is closed before failure. The mine remembers your composure."),
                "effects": {"score": 30, "rep": {"colonists": 2}, "skills": {"calm": 1}},
                "requires": {"skill_min": {"mechanics": 1}},
            },
        ),
    },
    "piotr_wolski": {
        "planet": "mars",
        "locations": ("rover_scrapyard",),
        "name": L("Piotr Wolski", "Piotr Wolski"),
        "role": L("archiwista ze Złomowiska Łazików", "archivist of the Rover Scrapyard"),
        "intro": L("Piotr zna numery seryjne maszyn, których nikt już nie opłakuje. Twierdzi, że złomowisko pamięta lepiej niż ludzie.", "Piotr knows serial numbers of machines nobody mourns. He says the scrapyard remembers better than people."),
        "options": (
            {
                "text": L("Kup części z odzysku.", "Buy recovered parts."),
                "result": L("Części są brzydkie, ale działają. To na Marsie wystarcza.", "The parts are ugly, but they work. On Mars that is enough."),
                "effects": {"money": -12, "items": {"repair_kit": 1, "decoy_beacon": 1}},
                "requires": {"money": 12},
            },
            {
                "text": L("Poproś o lekcję słuchania starych maszyn.", "Ask for a lesson in listening to old machines."),
                "result": L("Piotr uczy, że awaria najpierw zmienia ton, dopiero potem zapala lampkę.", "Piotr teaches that a failure changes tone before it lights a warning lamp."),
                "effects": {"skills": {"mechanics": 1}, "score": 20},
                "requires": {"skill_min": {"scanning": 1}},
            },
            {
                "text": L("Użyj lasera górniczego, aby otworzyć bezpieczną ścieżkę w złomie.", "Use the mining laser to open a safe path through scrap."),
                "result": L("Przejście otwarte. Piotr znajduje dla ciebie osłonę jonową.", "The passage opens. Piotr finds an ion shield for you."),
                "effects": {"energy": -4, "items": {"ion_shield": 1}, "score": 35},
                "requires": {"items": {"mining_laser": 1}},
            },
        ),
    },
    "leon_bielski": {
        "planet": "europa",
        "locations": ("aurelion",),
        "name": L("Leon Bielski", "Leon Bielski"),
        "role": L("burmistrz Aurelionu i człowiek od pięknych obietnic", "mayor of Aurelion and man of beautiful promises"),
        "intro": L("Leon wita cię w salonie, gdzie podłoga jest przezroczysta, a pod nią widać ciemny lód. Bogactwo miasta ma cienką szybę.", "Leon welcomes you in a hall where the floor is transparent and dark ice shows below. The city's wealth has a thin glass floor."),
        "options": (
            {
                "text": L("Poproś o oficjalny kontrakt ochrony trasy.", "Ask for an official route protection contract."),
                "result": L("Leon podpisuje kontrakt, ale każde zdanie ma drobny druk.", "Leon signs the contract, but every sentence has fine print."),
                "effects": {"money": 24, "rep": {"traders": 1}, "score": 20},
                "requires": {"skill_min": {"diplomacy": 1}},
            },
            {
                "text": L("Powiedz mu, że bogate miasto też ma obowiązki.", "Tell him that a wealthy city also has duties."),
                "result": L("Na sali robi się cicho. Leon nie lubi tej prawdy, ale słyszy ją.", "The room goes quiet. Leon dislikes this truth, but hears it."),
                "effects": {"rep": {"colonists": 2, "traders": -1}, "skills": {"diplomacy": 1}, "score": 30},
                "requires": {"skill_min": {"calm": 1}},
            },
            {
                "text": L("Wynegocjuj zniżkę na karawanę orbitalną.", "Negotiate a discount for the orbital caravan."),
                "result": L("Leon daje srebrny voucher. Bogaci nazywają to gestem, ty nazywasz to paliwem.", "Leon gives a silver voucher. The rich call it a gesture; you call it fuel."),
                "effects": {"items": {"diplomatic_pass": 1}, "rep": {"traders": 1}},
                "requires": {"skill_min": {"negotiation": 2}},
            },
        ),
    },
    "celina_ostrowska": {
        "planet": "europa",
        "locations": ("aurelion", "mirror_gallery"),
        "name": L("Celina Ostrowska", "Celina Ostrowska"),
        "role": L("kuratorka Galerii Lustrzanego Lodu", "curator of the Mirror-Ice Gallery"),
        "intro": L("Celina mówi, że kolekcjonerzy nie kupują rzeczy, tylko możliwość powiedzenia: to ja ocaliłem tę historię.", "Celina says collectors do not buy things, only the right to say: I saved this story."),
        "options": (
            {
                "text": L("Sprzedaj kapsułę danych jako eksponat.", "Sell a data capsule as an exhibit."),
                "result": L("Celina płaci dużo, ale prosi, by w raporcie napisać prawdę o pochodzeniu danych.", "Celina pays well, but asks you to report the truth about the data's origin."),
                "effects": {"money": 26, "rep": {"traders": 1}, "score": 10},
                "requires": {"items": {"signal_marker": 1}},
            },
            {
                "text": L("Poproś o prywatną lekcję handlu reputacją.", "Ask for a private lesson in reputation trade."),
                "result": L("Celina pokazuje, że czasem cena jest liczbą, a czasem czyimś milczeniem.", "Celina shows that sometimes price is a number, and sometimes someone's silence."),
                "effects": {"money": -20, "skills": {"trade": 1, "diplomacy": 1}},
                "requires": {"money": 20},
            },
            {
                "text": L("Odmów sprzedaży danych i oddaj je naukowcom.", "Refuse to sell data and give it to scientists."),
                "result": L("Celina jest rozczarowana, ale naukowcy zyskują materiał bez długu wobec bogaczy.", "Celina is disappointed, but scientists receive material without debt to the wealthy."),
                "effects": {"rep": {"scientists": 2, "traders": -1}, "score": 35},
                "requires": {"skill_min": {"diplomacy": 1}},
            },
        ),
    },
    "igor_went": {
        "planet": "europa",
        "locations": ("aurelion",),
        "name": L("Igor Went", "Igor Went"),
        "role": L("ochroniarz prywatnych doków Aurelionu", "guard of Aurelion's private docks"),
        "intro": L("Igor nie jest wrogi. Jest drzwiami, które nauczyły się mówić.", "Igor is not an enemy. He is a door that learned to speak."),
        "options": (
            {
                "text": L("Zapłać za wejście do prywatnego doku.", "Pay for access to the private dock."),
                "result": L("Dok otwiera się bez pytań. Pieniądze czasem brzmią jak hasło.", "The dock opens without questions. Money sometimes sounds like a password."),
                "effects": {"money": -18, "score": 15},
                "requires": {"money": 18},
            },
            {
                "text": L("Pokaż przepustkę dyplomatyczną.", "Show the diplomatic pass."),
                "result": L("Igor prostuje się i otwiera przejście jak w ceremonii.", "Igor straightens and opens the passage like a ceremony."),
                "effects": {"rep": {"traders": 1}, "score": 25},
                "requires": {"items": {"diplomatic_pass": 1}},
            },
            {
                "text": L("Spróbuj spokojnie przekonać go bez opłaty.", "Try to calmly convince him without payment."),
                "result": L("Igor przepuszcza cię, bo dobrze rozpoznaje ludzi, którzy nie blefują.", "Igor lets you pass because he recognizes people who are not bluffing."),
                "effects": {"skills": {"calm": 1}, "score": 20},
                "requires": {"skill_min": {"negotiation": 2, "calm": 1}},
            },
        ),
    },
    "weronika_lis": {
        "planet": "venus",
        "locations": ("mist_opera",),
        "name": L("Weronika Lis", "Weronika Lis"),
        "role": L("reżyserka Opery Mgielnej", "director of the Mist Opera"),
        "intro": L("Weronika twierdzi, że każda misja jest spektaklem: ktoś patrzy, ktoś płaci, ktoś ryzykuje naprawdę.", "Weronika claims every mission is a performance: someone watches, someone pays, someone truly risks."),
        "options": (
            {
                "text": L("Wysłuchaj spektaklu o starych wyprawach.", "Listen to a performance about old expeditions."),
                "result": L("Historia działa jak trening Zimnej Krwi. Bohaterowie też bali się próżni.", "The story trains Calm Under Pressure. Heroes feared vacuum too."),
                "effects": {"money": -10, "skills": {"calm": 1}},
                "requires": {"money": 10},
            },
            {
                "text": L("Zaoferuj dane z podróży jako materiał do opery.", "Offer travel data as material for the opera."),
                "result": L("Weronika płaci i obiecuje, że twoja wyprawa zabrzmi w chmurach.", "Weronika pays and promises your expedition will sound in the clouds."),
                "effects": {"money": 16, "rep": {"traders": 1}, "score": 20},
                "requires": {"skill_min": {"scanning": 1}},
            },
            {
                "text": L("Poproś o wejście na bankiet dyplomatów.", "Ask for entry to the diplomats' banquet."),
                "result": L("Dostajesz zaproszenie, ale tylko dlatego, że potrafisz słuchać.", "You receive an invitation, but only because you know how to listen."),
                "effects": {"skills": {"diplomacy": 1}, "rep": {"traders": 1}},
                "requires": {"skill_min": {"diplomacy": 1}},
            },
        ),
    },
    "konrad_maj": {
        "planet": "venus",
        "locations": ("high_embassy",),
        "name": L("Konrad Maj", "Konrad Maj"),
        "role": L("urzędnik Wysokiej Ambasady", "official of the High Embassy"),
        "intro": L("Konrad ma biurko tak czyste, jakby decyzje nigdy nie brudziły rąk. Ale w oczach ma zmęczenie człowieka, który zna zbyt wiele odmów.", "Konrad's desk is so clean it seems decisions never dirty hands. But his eyes carry the fatigue of too many refusals."),
        "options": (
            {
                "text": L("Złóż formalny wniosek o przelot międzyplanetarny.", "File a formal interplanetary passage request."),
                "result": L("Wniosek przechodzi. To nudne zwycięstwo, ale bardzo użyteczne.", "The request passes. A boring victory, but a very useful one."),
                "effects": {"items": {"diplomatic_pass": 1}, "money": -12},
                "requires": {"money": 12, "skill_min": {"diplomacy": 1}},
            },
            {
                "text": L("Wynegocjuj tryb pilny bez dodatkowej opłaty.", "Negotiate urgent mode without extra fee."),
                "result": L("Konrad wzdycha i wbija pieczęć. Czasem dobre zdanie oszczędza więcej niż monety.", "Konrad sighs and stamps the seal. Sometimes a good sentence saves more than coins."),
                "effects": {"items": {"diplomatic_pass": 1}, "skills": {"negotiation": 1}},
                "requires": {"skill_min": {"negotiation": 2, "diplomacy": 1}},
            },
            {
                "text": L("Zgłoś nadużycia bogaczy z Aurelionu.", "Report abuses by Aurelion elites."),
                "result": L("Konrad nie obiecuje cudu, ale przesyła raport dalej. Ktoś wreszcie nazwał rzecz po imieniu.", "Konrad promises no miracle, but forwards the report. Someone finally named the matter plainly."),
                "effects": {"rep": {"colonists": 2, "traders": -1}, "score": 35},
                "requires": {"rep_min": {"colonists": 2}},
            },
        ),
    },
    "barbara_kowal": {
        "planet": "mars",
        "locations": ("ares_lab", "rover_scrapyard"),
        "name": L("Aris", "Aris"),
        "role": L("inżynier etycznych badań terenowych", "engineer of ethical field research"),
        "intro": L("Aris nie ufa odkryciom, które zbyt łatwo mieszczą się w raporcie. Najpierw pyta, kto zapłacił za ciszę.", "Aris distrusts discoveries that fit too neatly into a report. First he asks who paid for the silence."),
        "options": (
            {
                "text": L("Zapłać za analizę starych zapisów z łazików.", "Pay for analysis of old rover logs."),
                "result": L("Aris znajduje powtarzalny błąd w trasach. Skanowanie rośnie.", "Aris finds a repeating error in routes. Scanning improves."),
                "effects": {"money": -12, "skills": {"scanning": 1}},
                "requires": {"money": 12},
            },
            {
                "text": L("Pomóż mu pobrać próbkę bez niszczenia stanowiska.", "Help him take a sample without damaging the site."),
                "result": L("Próbka jest czysta, a laboratorium zapisuje twoją ostrożność.", "The sample is clean, and the lab records your care."),
                "effects": {"energy": -5, "rep": {"scientists": 2}, "score": 20},
            },
            {
                "text": L("Poproś o krótką lekcję etyki wypraw.", "Ask for a short lesson in expedition ethics."),
                "result": L("Aris mówi, że dobry raport nie ukrywa kosztów. Dyplomacja rośnie.", "Aris says a good report does not hide costs. Diplomacy improves."),
                "effects": {"skills": {"diplomacy": 1}, "score": 15},
                "requires": {"rep_min": {"scientists": 1}},
            },
            {
                "text": L("Kup drona zwiadowczego z magazynu Ares-Lab.", "Buy a scout drone from Ares Lab storage."),
                "result": L("Dron jest mały, cichy i bardzo ciekawski.", "The drone is small, quiet and very curious."),
                "effects": {"money": -26, "items": {"scout_drone": 1}},
                "requires": {"money": 26},
            },
            {
                "text": L("Pokaż osłonę jonową i poproś o kalibrację.", "Show the ion shield and ask for calibration."),
                "result": L("Osłona przestaje buczeć. Aris zapisuje poprawkę na marginesie.", "The shield stops humming. Aris notes the fix in the margin."),
                "effects": {"skills": {"survival": 1}, "score": 15},
                "requires": {"items": {"ion_shield": 1}},
            },
            {
                "text": L("Oddaj znacznik sygnału na potrzeby badań.", "Donate a signal marker for research."),
                "result": L("Znacznik trafia do sieci pomiarowej, a ty dostajesz lepszy schemat trasy.", "The marker joins the sensor net, and you receive a better route pattern."),
                "effects": {"remove_items": {"signal_marker": 1}, "rep": {"scientists": 1}, "skills": {"navigation": 1}},
                "requires": {"items": {"signal_marker": 1}},
            },
            {
                "text": L("Poproś o trasę przez bezpieczniejsze echo radarowe.", "Ask for a route through safer radar echo."),
                "result": L("Aris nie rysuje mapy. Podaje trzy punkty, których warto słuchać.", "Aris draws no map. He gives three points worth listening to."),
                "effects": {"score": 25, "skills": {"navigation": 1}},
                "requires": {"skill_min": {"scanning": 2}},
            },
        ),
    },
    "adrian_mostek": {
        "planet": "mars",
        "locations": ("rust_fort", "solar_bazaar"),
        "name": L("Orion", "Orion"),
        "role": L("pośrednik karawan i człowiek od trudnych przejazdów", "caravan broker and man of difficult passages"),
        "intro": L("Orion zna ludzi, których lepiej nie znać zbyt dobrze. Mówi półszeptem, ale każde zdanie ma cenę.", "Orion knows people best not known too well. He speaks softly, but every sentence has a price."),
        "options": (
            {
                "text": L("Zapłać za hasło do spokojnego przejazdu.", "Pay for a password for a quiet passage."),
                "result": L("Hasło brzmi głupio, ale brama Fortu potraktuje je poważnie.", "The password sounds silly, but the Fort gate will take it seriously."),
                "effects": {"money": -8, "rep": {"raiders": 1}, "score": 10},
                "requires": {"money": 8},
            },
            {
                "text": L("Użyj radia negocjacyjnego i poproś o lepszy układ.", "Use the negotiator radio and ask for a better deal."),
                "result": L("Radio wygładza ton rozmowy. Orion przyznaje, że nie musi być drogo.", "The radio smooths the tone. Orion admits it does not have to be expensive."),
                "effects": {"skills": {"negotiation": 1}, "rep": {"traders": 1}},
                "requires": {"items": {"negotiator_radio": 1}},
            },
            {
                "text": L("Wymień ładunek dymny na ostrzeżenie o zasadzkach.", "Trade a smoke charge for an ambush warning."),
                "result": L("Orion wskazuje dwie cisze, których trzeba unikać.", "Orion points out two silences to avoid."),
                "effects": {"remove_items": {"smoke_charge": 1}, "skills": {"calm": 1}, "score": 20},
                "requires": {"items": {"smoke_charge": 1}},
            },
            {
                "text": L("Kup impuls EMP z legalnego, prawie legalnego pudełka.", "Buy an EMP pulse from a legal, almost legal box."),
                "result": L("Pudełko nie ma instrukcji. Orion twierdzi, że to zaleta.", "The box has no manual. Orion claims that is a feature."),
                "effects": {"money": -18, "items": {"emp_pulse": 1}},
                "requires": {"money": 18},
            },
            {
                "text": L("Zgłoś mu, że Fort przesadza z mytem.", "Tell him the Fort is pushing tolls too far."),
                "result": L("Orion nie obiecuje zmian, ale zanosi wiadomość dalej.", "Orion promises no change, but carries the message onward."),
                "effects": {"rep": {"colonists": 1, "raiders": -1}, "score": 15},
                "requires": {"skill_min": {"diplomacy": 1}},
            },
            {
                "text": L("Podziel się energią z karawaną, która utknęła w pyle.", "Share energy with a caravan stuck in dust."),
                "result": L("Karawana rusza. Ktoś zapamięta numer twojego łazika.", "The caravan moves. Someone will remember your rover number."),
                "effects": {"energy": -4, "rep": {"traders": 2}, "score": 20},
            },
            {
                "text": L("Poproś o lekcję rozpoznawania blefu.", "Ask for a lesson in reading bluffs."),
                "result": L("Orion pokazuje trzy uśmiechy: tani, drogi i niebezpieczny.", "Orion shows three smiles: cheap, expensive and dangerous."),
                "effects": {"money": -10, "skills": {"negotiation": 1}},
                "requires": {"money": 10},
            },
        ),
    },
    "julia_karas": {
        "planet": "europa",
        "locations": ("aurelion", "mirror_gallery"),
        "name": L("Nyx", "Nyx"),
        "role": L("reporterka z notesem odpornym na mróz", "reporter with a frostproof notebook"),
        "intro": L("Nyx nie szuka sensacji. Szuka zdania, którego wszyscy unikają, bo jest zbyt prawdziwe.", "Nyx does not hunt sensation. Nyx hunts the sentence everyone avoids because it is too true."),
        "options": (
            {
                "text": L("Opowiedz anonimowo, co widziałeś na trasie.", "Tell her anonymously what you saw on the route."),
                "result": L("Nyx zapisuje bez nazwisk. Czasem prawda najpierw potrzebuje cienia.", "Nyx writes without names. Sometimes truth first needs shade."),
                "effects": {"skills": {"diplomacy": 1}, "score": 20},
            },
            {
                "text": L("Sprzedaj notatki ze skanera do jej śledztwa.", "Sell scanner notes for her investigation."),
                "result": L("Notatki pasują do brakującego fragmentu. Nyx płaci od razu.", "The notes fit a missing fragment. Nyx pays at once."),
                "effects": {"money": 14, "rep": {"traders": 1}},
                "requires": {"skill_min": {"scanning": 1}},
            },
            {
                "text": L("Chroń źródło z Pękniętej Kopuły.", "Protect a source from the Cracked Dome."),
                "result": L("Nyx rozumie. Nie każda dobra decyzja wygląda dobrze na pierwszej stronie.", "Nyx understands. Not every good choice looks good on the front page."),
                "effects": {"rep": {"colonists": 2}, "score": 25},
                "requires": {"skill_min": {"calm": 1}},
            },
            {
                "text": L("Zapłać za lekcję czytania kontraktów Aurelionu.", "Pay for a lesson in reading Aurelion contracts."),
                "result": L("Po lekcji widzisz, gdzie eleganckie słowa chowają dług.", "After the lesson you see where elegant words hide debt."),
                "effects": {"money": -15, "skills": {"trade": 1}},
                "requires": {"money": 15},
            },
            {
                "text": L("Pomóż jej ujawnić fałszywą aukcję danych.", "Help her expose a fake data auction."),
                "result": L("Aukcja gaśnie. Kilku bogaczy udaje, że nigdy nie licytowało.", "The auction dies. Several wealthy people pretend they never bid."),
                "effects": {"rep": {"traders": -1, "scientists": 1}, "score": 30},
                "requires": {"skill_min": {"diplomacy": 1}},
            },
            {
                "text": L("Pokaż przepustkę dyplomatyczną i poproś o dojście do salonu.", "Show a diplomatic pass and ask for access to the salon."),
                "result": L("Nyx wprowadza cię bocznym wejściem. Nie wygląda to oficjalnie, więc działa.", "Nyx brings you through a side door. It looks unofficial, so it works."),
                "effects": {"rep": {"traders": 1}, "score": 15},
                "requires": {"items": {"diplomatic_pass": 1}},
            },
            {
                "text": L("Kup od niej znacznik do oznaczania źródeł.", "Buy a marker for protecting sources."),
                "result": L("Znacznik ma mały napis: nie zgub człowieka w danych.", "The marker bears a small note: do not lose a person in data."),
                "effects": {"money": -9, "items": {"signal_marker": 1}},
                "requires": {"money": 9},
            },
        ),
    },
    "tadeusz_baran": {
        "planet": "europa",
        "locations": ("black_fissure", "deep_lab"),
        "name": L("Gian", "Gian"),
        "role": L("ratownik szczelinowy z liną starszą od portu", "fissure rescuer with a rope older than the port"),
        "intro": L("Gian ma twarz człowieka, który wiele razy słyszał lód pękający za plecami. Dlatego mówi krótko i konkretnie.", "Gian has the face of a man who heard ice crack behind him many times. That is why he speaks briefly and plainly."),
        "options": (
            {
                "text": L("Pomóż oznaczyć świeże pęknięcia lodu.", "Help mark fresh ice fractures."),
                "result": L("Zimno wchodzi pod pancerz, ale trasa staje się czytelniejsza.", "Cold slips under the hull, but the route becomes clearer."),
                "effects": {"energy": -6, "skills": {"survival": 1}, "rep": {"colonists": 1}},
            },
            {
                "text": L("Kup pancerz kriogeniczny od ekipy ratunkowej.", "Buy cryo armor from the rescue crew."),
                "result": L("Pancerz nie jest nowy, ale każda rysa ma dobrą historię.", "The armor is not new, but every scratch has a good story."),
                "effects": {"money": -24, "items": {"cryo_armor": 1}},
                "requires": {"money": 24},
            },
            {
                "text": L("Użyj lasera górniczego, żeby oczyścić przejście.", "Use the mining laser to clear a passage."),
                "result": L("Lód ustępuje. Gian mówi tylko: dobrze, bez popisu.", "The ice gives way. Gian only says: good, no showing off."),
                "effects": {"energy": -5, "score": 40, "rep": {"colonists": 1}},
                "requires": {"items": {"mining_laser": 1}},
            },
            {
                "text": L("Poproś o naukę słuchania szczeliny.", "Ask to learn how to listen to a fissure."),
                "result": L("Uczysz się, że najgorszy trzask przychodzi po zbyt idealnej ciszy.", "You learn that the worst crack comes after too perfect a silence."),
                "effects": {"skills": {"navigation": 1}, "score": 15},
                "requires": {"skill_min": {"survival": 1}},
            },
            {
                "text": L("Oddaj zestaw naprawczy ekipie ratunkowej.", "Give a repair kit to the rescue crew."),
                "result": L("Nie dziękują długo. W ratownictwie wdzięczność ma postać gotowego sprzętu.", "They do not thank you long. In rescue work gratitude looks like ready gear."),
                "effects": {"remove_items": {"repair_kit": 1}, "rep": {"colonists": 2, "scientists": 1}, "score": 25},
                "requires": {"items": {"repair_kit": 1}},
            },
            {
                "text": L("Poproś o awaryjne doładowanie baterii.", "Ask for an emergency battery charge."),
                "result": L("Gian daje energię bez wykładu. To rzadki luksus.", "Gian gives energy without a lecture. A rare luxury."),
                "effects": {"energy": 18},
                "requires": {"rep_min": {"colonists": 1}},
            },
            {
                "text": L("Zachowaj zimną krew podczas fałszywego alarmu.", "Keep calm during a false alarm."),
                "result": L("Nikt nie panikuje, bo ty nie panikujesz. To też jest narzędzie.", "Nobody panics because you do not panic. That is also a tool."),
                "effects": {"skills": {"calm": 1}, "score": 20},
                "requires": {"skill_min": {"calm": 1}},
            },
        ),
    },
    "natalia_sobol": {
        "planet": "venus",
        "locations": ("cloud_city", "high_embassy", "storm_archive"),
        "name": L("Noar", "Noar"),
        "role": L("osoba od negocjacji tras przez chmury", "negotiator of routes through the clouds"),
        "intro": L("Noar mówi miękko, ale nie myli miękkości ze słabością. Na Wenus przetrwał każdy, kto zna różnicę.", "Noar speaks softly, but never mistakes softness for weakness. On Venus, survivors know the difference."),
        "options": (
            {
                "text": L("Negocjuj niższą opłatę lądowania.", "Negotiate a lower landing fee."),
                "result": L("Noar pokazuje, gdzie opłata jest zasadą, a gdzie tylko przyzwyczajeniem.", "Noar shows where a fee is a rule and where it is only habit."),
                "effects": {"money": -12, "skills": {"negotiation": 1}},
                "requires": {"money": 12},
            },
            {
                "text": L("Poproś o lekcję etykiety salonów Wenus.", "Ask for a lesson in Venus salon etiquette."),
                "result": L("Uczysz się, kiedy odpowiedzieć, a kiedy pozwolić ciszy pracować.", "You learn when to answer and when to let silence work."),
                "effects": {"money": -14, "skills": {"diplomacy": 1}},
                "requires": {"money": 14},
            },
            {
                "text": L("Kup uszczelki chmurowe z ambasadzkiej listy.", "Buy cloud seals from the embassy list."),
                "result": L("Uszczelki pachną ozonem i drogą decyzją.", "The seals smell of ozone and an expensive decision."),
                "effects": {"money": -24, "items": {"cloud_seals": 1}},
                "requires": {"money": 24},
            },
            {
                "text": L("Pokaż radio negocjacyjne i poproś o ćwiczenie rozmowy.", "Show the negotiator radio and ask for conversation practice."),
                "result": L("Noar kalibruje radio na ton, który nie przeprasza za spokój.", "Noar tunes the radio to a tone that does not apologize for calm."),
                "effects": {"skills": {"diplomacy": 1}, "rep": {"traders": 1}},
                "requires": {"items": {"negotiator_radio": 1}},
            },
            {
                "text": L("Przekaż dane z Archiwum Burz do siatki pilotów.", "Pass Storm Archive data to the pilot network."),
                "result": L("Piloci dostają czystsze trasy, a ty lepsze wyczucie kierunku.", "Pilots get cleaner routes, and you gain a better sense of direction."),
                "effects": {"skills": {"navigation": 1}, "rep": {"scientists": 1}, "score": 20},
                "requires": {"flags": ("storm_archive_data",)},
            },
            {
                "text": L("Poproś o przepustkę dyplomatyczną dla spokojnej wyprawy.", "Ask for a diplomatic pass for a peaceful expedition."),
                "result": L("Noar podpisuje przepustkę dopiero wtedy, gdy widzi, że umiesz rozmawiać bez nacisku.", "Noar signs the pass only after seeing you can speak without pressure."),
                "effects": {"items": {"diplomatic_pass": 1}, "score": 30},
                "requires": {"skill_min": {"diplomacy": 2, "negotiation": 1}, "rep_min": {"traders": 1}},
            },
            {
                "text": L("Odmów łapówki za milczenie o złej trasie.", "Refuse a bribe to stay silent about a bad route."),
                "result": L("Noar patrzy długo, potem kiwa głową. Nie każdy zysk mieści się w portfelu.", "Noar looks for a long moment, then nods. Not every profit fits in a wallet."),
                "effects": {"rep": {"traders": -1, "colonists": 2}, "skills": {"calm": 1}, "score": 35},
                "requires": {"skill_min": {"calm": 1}},
            },
        ),
    },
}


RANDOM_NPCS = [
    (
        L("wędrowny handlarz map bez map", "wandering trader of mapless routes"),
        L("Sprzedaje wskazówkę: najbliższa bezpieczna lokacja jest bliżej, niż myślisz.", "Sells a hint: the nearest safe place is closer than you think."),
        {"money": -4, "skills": {"navigation": 1}},
        {"money": 4},
    ),
    (
        L("medyk polowy", "field medic"),
        L("Naprawia opatrunki załogi i prosi, żebyś pomógł następnym.", "Fixes crew bandages and asks you to help the next ones."),
        {"energy": 12, "rep": {"colonists": 1}},
        {},
    ),
    (
        L("kurier z uszkodzonym pojazdem", "courier with a damaged vehicle"),
        L("Potrzebuje zestawu naprawczego. W zamian daje SUNCOIN i wiadomości.", "Needs a repair kit. In return gives SUNCOIN and news."),
        {"remove_items": {"repair_kit": 1}, "money": 18, "score": 15},
        {"items": {"repair_kit": 1}},
    ),
    (
        L("cichy przemytnik", "quiet smuggler"),
        L("Oferuje tani moduł. Oferta jest podejrzana, ale działa.", "Offers a cheap module. The deal is suspicious but works."),
        {"money": -10, "items": {"signal_jammer": 1}, "rep": {"raiders": 1}},
        {"money": 10},
    ),
    (
        L("turysta z Ziemi", "tourist from Earth"),
        L("Zgubił się, ale ma aparat pełen zdjęć chmur. Pomagasz mu wrócić do portu.", "Lost, but carries a camera full of cloud photos. You help them return to port."),
        {"energy": -3, "money": 9, "rep": {"traders": 1}},
        {},
    ),
]


LOCAL_NPCS = [
    {
        "name": L("starszy technik lokacji", "senior local technician"),
        "line": L("Sprawdza ciśnienie w kołach i mówi, że prawdziwa awaria zaczyna się od ignorowanego dźwięku.", "Checks wheel pressure and says a real failure begins with an ignored sound."),
        "effects": {"energy": 6, "skills": {"mechanics": 1}},
        "requires": {},
    },
    {
        "name": L("dziecko z notesem tras", "child with a route notebook"),
        "line": L("Pokazuje ci własny spis skrótów. Nie jest mapą, tylko pamięcią kroków ludzi, którzy wrócili.", "Shows you a personal list of shortcuts. It is not a map, only memory of steps taken by those who returned."),
        "effects": {"skills": {"navigation": 1}, "score": 10},
        "requires": {},
    },
    {
        "name": L("milczący handlarz filtrów", "silent filter trader"),
        "line": L("Nie mówi wiele. Kładzie na stole część i czeka, aż sam zrozumiesz, czy jest ci potrzebna.", "Says little. Places a part on the table and waits until you understand whether you need it."),
        "effects": {"money": -9, "items": {"repair_kit": 1}},
        "requires": {"money": 9},
    },
    {
        "name": L("strażniczka bramy", "gate guard"),
        "line": L("Pyta, czy wieziesz coś groźnego. Dobra odpowiedź brzmi: tylko odpowiedzialność.", "Asks whether you carry anything dangerous. The good answer is: only responsibility."),
        "effects": {"skills": {"diplomacy": 1}, "rep": {"colonists": 1}},
        "requires": {"skill_min": {"diplomacy": 1}},
    },
    {
        "name": L("młody kurier", "young courier"),
        "line": L("Prosi o dowiezienie krótkiej wiadomości do następnego portu. Wiadomość waży mniej niż wdzięczność.", "Asks you to carry a short message to the next port. The message weighs less than gratitude."),
        "effects": {"items": {"signal_marker": 1}, "rep": {"traders": 1}},
        "requires": {},
    },
    {
        "name": L("bogata pasażerka w srebrnym płaszczu", "wealthy passenger in a silver coat"),
        "line": L("Proponuje pieniądze za dyskrecję. Możesz wziąć zapłatę, ale raport zapamięta milczenie.", "Offers money for discretion. You may take payment, but the report will remember the silence."),
        "effects": {"money": 14, "rep": {"traders": 1}, "score": -5},
        "requires": {},
    },
    {
        "name": L("naukowiec od drobnych pomiarów", "scientist of small measurements"),
        "line": L("Mierzy pył na twoich kołach i znajduje w nim coś, czego nie powinno tam być.", "Measures dust on your wheels and finds something that should not be there."),
        "effects": {"skills": {"scanning": 1}, "rep": {"scientists": 1}},
        "requires": {"skill_min": {"scanning": 1}},
    },
    {
        "name": L("były patrolowiec", "former patrol member"),
        "line": L("Uczy cię, jak rozpoznać zasadzkę po zbyt czystej ciszy.", "Teaches you how to recognize an ambush by silence that is too clean."),
        "effects": {"skills": {"calm": 1}, "rep": {"raiders": 1}},
        "requires": {"skill_min": {"calm": 1}},
    },
    {
        "name": L("sprzedawczyni gorącej herbaty", "seller of hot tea"),
        "line": L("Herbata nie naprawia łazika, ale naprawia decyzje. Załoga oddycha spokojniej.", "Tea does not repair the rover, but it repairs decisions. The crew breathes more calmly."),
        "effects": {"money": -3, "energy": 8},
        "requires": {"money": 3},
    },
    {
        "name": L("lokalny kronikarz", "local chronicler"),
        "line": L("Zapisuje twoje imię w kronice lokacji. Nie daje części, daje powód, by wrócić.", "Writes your name in the local chronicle. Gives no parts, but gives a reason to return."),
        "effects": {"score": 18, "rep": {"colonists": 1}},
        "requires": {},
    },
]


def option_visible(state: GameState, option: dict[str, object]) -> bool:
    if option.get("not_flag") and str(option["not_flag"]) in state.flags:
        return False
    req = dict(option.get("requires", {}))
    if state.money < int(req.get("money", 0)):
        return False
    for item, amount in dict(req.get("items", {})).items():
        if not has_item(state, item, int(amount)):
            return False
    for skill, level in dict(req.get("skill_min", {})).items():
        if state.skills.get(skill, 0) < int(level):
            return False
    for faction, level in dict(req.get("rep_min", {})).items():
        if state.reputation.get(faction, 0) < int(level):
            return False
    for flag in tuple(req.get("flags", ())):
        if flag not in state.flags:
            return False
    return True


def npc_available(state: GameState, npc_id: str) -> bool:
    npc = NPCS[npc_id]
    loc_id = current_location(state)
    return npc["planet"] == state.planet and loc_id in npc["locations"]


def run_dialogue(state: GameState, rng: random.Random) -> tuple[str | None, str]:
    lang = state.lang
    ascii_mode = state.ascii_mode
    loc_id = current_location(state)
    available = [
        (npc_id, f"{pick(lang, NPCS[npc_id]['name'], ascii_mode)} - {pick(lang, NPCS[npc_id]['role'], ascii_mode)}")
        for npc_id in NPCS
        if npc_available(state, npc_id)
    ]
    if loc_id is not None:
        available.append(("local", pick(lang, L("Mieszkaniec tej lokacji (10 wariantów)", "Local resident (10 variants)"), ascii_mode)))
    available.append(("random", pick(lang, L("Losowy podróżnik radiowy", "Random radio traveler"), ascii_mode)))
    npc_id = choose_from_numbered(lang, ascii_mode, "dialog_choose_npc", available, allow_back=True)
    if npc_id is None:
        return None, t(lang, "back", ascii_mode)
    if npc_id == "random":
        return run_random_npc(state, rng)
    if npc_id == "local":
        return run_local_npc(state, rng)
    npc = NPCS[npc_id]
    lines = [
        pick(lang, npc["name"], ascii_mode),
        pick(lang, npc["role"], ascii_mode),
        pick(lang, npc["intro"], ascii_mode),
    ]
    visible = [
        (str(visible_idx), pick(lang, option["text"], ascii_mode), option)
        for visible_idx, option in enumerate(
            [option for option in npc["options"] if option_visible(state, option)],
            1,
        )
    ]
    if not visible:
        lines.append(pick(lang, L("Nie masz teraz odpowiednich zasobów ani reputacji, by rozwinąć tę rozmowę.", "You do not currently have the resources or reputation to deepen this conversation."), ascii_mode))
        print(box(t(lang, "dialog_title", ascii_mode), lines))
        return pick(lang, npc["name"], ascii_mode), lines[-1]
    print(box(t(lang, "dialog_title", ascii_mode), lines))
    choice = choose_from_numbered(
        lang,
        ascii_mode,
        "dialog_choose_option",
        [(key, label) for key, label, _ in visible],
        allow_back=True,
    )
    if choice is None:
        return pick(lang, npc["name"], ascii_mode), t(lang, "back", ascii_mode)
    option = next(option for key, _, option in visible if key == choice)
    result = pick(lang, option["result"], ascii_mode)
    effect_text = apply_effects(state, dict(option.get("effects", {})))
    full = f"{result} ({effect_text})"
    add_history(state, f"{pick(lang, npc['name'], ascii_mode)}: {result}")
    print(box(t(lang, "dialog_result", ascii_mode), [full]))
    return pick(lang, npc["name"], ascii_mode), full


def run_random_npc(state: GameState, rng: random.Random) -> tuple[str | None, str]:
    lang = state.lang
    ascii_mode = state.ascii_mode
    name, result, effects, requirements = rng.choice(RANDOM_NPCS)
    pseudo_option = {"requires": requirements}
    if not option_visible(state, pseudo_option):
        msg = pick(lang, L("Spotykasz podróżnika, ale nie masz tego, czego potrzebuje. Rozstajecie się spokojnie.", "You meet a traveler, but lack what they need. You part peacefully."), ascii_mode)
        print(box(t(lang, "dialog_title", ascii_mode), [msg]))
        return pick(lang, name, ascii_mode), msg
    effect_text = apply_effects(state, effects)
    msg = f"{pick(lang, result, ascii_mode)} ({effect_text})"
    add_history(state, msg)
    print(box(t(lang, "dialog_title", ascii_mode), [pick(lang, name, ascii_mode), msg]))
    return pick(lang, name, ascii_mode), msg


def run_local_npc(state: GameState, rng: random.Random) -> tuple[str | None, str]:
    lang = state.lang
    ascii_mode = state.ascii_mode
    loc_id = current_location(state)
    loc_name = location_name(loc_id, lang, ascii_mode) if loc_id else pick(lang, L("teren", "field"), ascii_mode)
    candidates = [npc for npc in LOCAL_NPCS if option_visible(state, {"requires": npc["requires"]})]
    if not candidates:
        candidates = [npc for npc in LOCAL_NPCS if not npc["requires"]]
    npc = rng.choice(candidates)
    effects = dict(npc["effects"])
    loc_data = LOCATIONS.get(loc_id or "", {})
    faction = loc_data.get("faction")
    if faction and "rep" not in effects and rng.randint(1, 100) <= 45:
        effects["rep"] = {faction: 1}
    effect_text = apply_effects(state, effects)
    name = pick(lang, npc["name"], ascii_mode)
    line = pick(lang, npc["line"], ascii_mode)
    msg = f"{loc_name}: {line} ({effect_text})"
    add_history(state, f"{name}: {line}")
    print(box(t(lang, "dialog_title", ascii_mode), [name, msg]))
    return name, msg


def shop_price(state: GameState, item: str, base: int) -> int:
    discount = state.skills.get("trade", 0) * 2
    discount += max(0, state.reputation.get("traders", 0))
    return max(2, base - discount)


def available_shop_options(state: GameState) -> list[tuple[str, str, dict[str, object]]]:
    loc_id = current_location(state)
    if loc_id is None:
        return []
    services = LOCATIONS[loc_id]["services"]
    options: list[tuple[str, str, dict[str, object]]] = []
    stock_by_location = {
        "heliopolis": ("smoke_charge", "repair_kit"),
        "rust_fort": ("decoy_beacon", "emp_pulse", "signal_jammer", "sonic_emitter"),
        "ares_lab": ("scout_drone", "toxic_filter", "ion_shield"),
        "solar_bazaar": ("smoke_charge", "repair_kit", "decoy_beacon", "negotiator_radio", "reinforced_suspension"),
        "helium_mine": ("repair_kit", "thermal_armor", "emp_pulse"),
        "rover_scrapyard": ("repair_kit", "decoy_beacon", "signal_jammer", "mining_laser"),
        "ice_port": ("repair_kit", "cryo_armor", "signal_marker"),
        "deep_lab": ("scout_drone", "cryo_armor", "ion_shield"),
        "aurelion": ("negotiator_radio", "ion_shield", "repair_kit"),
        "mirror_gallery": ("signal_marker", "scout_drone", "sonic_emitter"),
        "cloud_city": ("negotiator_radio", "cloud_seals"),
        "balloon_port": ("smoke_charge", "cloud_seals", "signal_marker"),
        "glass_market": ("cloud_seals", "mining_laser", "thermal_armor", "ion_shield"),
        "mist_opera": ("negotiator_radio", "sonic_emitter", "signal_marker"),
        "high_embassy": ("signal_jammer", "ion_shield"),
    }
    if "shop" in services:
        for item in stock_by_location.get(loc_id, ("smoke_charge", "repair_kit")):
            if item in {"colonist_pass", "diplomatic_pass"} and has_item(state, item):
                continue
            if ITEMS[item][2] == "armor" and has_item(state, item):
                continue
            price = shop_price(state, item, SHOP_PRICES.get(item, 20))
            if state.money >= price:
                label = f"{item_name(item, state.lang, state.ascii_mode)} - {price} SUNCOIN"
                options.append((f"buy:{item}", label, {"money": -price, "items": {item: 1}}))
    if "repair" in services and state.energy < state.max_energy:
        price = shop_price(state, "repair_kit", 16)
        if state.money >= price:
            options.append(("repair", f"{pick(state.lang, L('naprawa +30 energii', 'repair +30 energy'), state.ascii_mode)} - {price} SUNCOIN", {"money": -price, "energy": 30}))
    if "train" in services:
        trainable = {
            "old_observatory": ("navigation", "scanning"),
            "rover_scrapyard": ("mechanics", "scanning"),
            "ares_lab": ("scanning", "mechanics"),
            "deep_lab": ("scanning", "survival"),
            "aurelion": ("diplomacy", "trade"),
            "mirror_gallery": ("trade", "diplomacy"),
            "cloud_city": ("diplomacy", "negotiation"),
            "storm_archive": ("navigation", "trade"),
            "mist_opera": ("calm", "diplomacy"),
            "high_embassy": ("negotiation", "diplomacy"),
        }.get(loc_id, ("navigation",))
        for skill in trainable:
            if state.skills.get(skill, 0) >= 3:
                continue
            price = 18 + state.skills.get(skill, 0) * 9
            if state.money >= price:
                label = f"{pick(state.lang, L('trening', 'training'), state.ascii_mode)} {skill_name(skill, state.lang, state.ascii_mode)} - {price} SUNCOIN"
                options.append((f"train:{skill}", label, {"money": -price, "skills": {skill: 1}}))
    return options


def perform_shop(state: GameState) -> tuple[str | None, str]:
    lang = state.lang
    ascii_mode = state.ascii_mode
    loc_id = current_location(state)
    if loc_id is None or not any(service in LOCATIONS[loc_id]["services"] for service in ("shop", "repair", "train")):
        msg = t(lang, "shop_no_service", ascii_mode)
        print(box(t(lang, "shop_title", ascii_mode), [msg]))
        return None, msg
    options = available_shop_options(state)
    if not options:
        msg = t(lang, "shop_empty", ascii_mode)
        print(box(t(lang, "shop_title", ascii_mode), [kv("SUNCOIN", state.money), msg]))
        return location_name(loc_id, lang, ascii_mode), msg
    choice = choose_from_numbered(lang, ascii_mode, "shop_title", [(key, label) for key, label, _ in options], allow_back=True)
    if choice is None:
        return location_name(loc_id, lang, ascii_mode), t(lang, "back", ascii_mode)
    effects = next(eff for key, _, eff in options if key == choice)
    before_energy = state.energy
    before_skills = dict(state.skills)
    effect_text = apply_effects(state, effects)
    if choice.startswith("buy:"):
        item = choice.split(":", 1)[1]
        msg = t(lang, "shop_bought", ascii_mode, name=item_name(item, lang, ascii_mode))
    elif choice == "repair":
        msg = t(lang, "shop_repaired", ascii_mode, gain=state.energy - before_energy)
    else:
        skill = choice.split(":", 1)[1]
        msg = t(lang, "shop_trained", ascii_mode, skill=skill_name(skill, lang, ascii_mode), level=state.skills[skill])
        if state.skills == before_skills:
            msg = effect_text
    achievement = unlock_achievement(state, "ach_shop", L("Mechaniczny Instynkt", "Mechanical Instinct"))
    if achievement:
        msg = f"{msg} {t(lang, 'achievement', ascii_mode, name=achievement)}"
    add_history(state, msg)
    print(box(t(lang, "shop_title", ascii_mode), [msg, effect_text]))
    return location_name(loc_id, lang, ascii_mode), msg


def travel_options(state: GameState) -> list[tuple[str, str]]:
    options: list[tuple[str, str]] = []
    if state.money >= 32:
        options.append(("caravan", pick(state.lang, L("Karawana orbitalna - 32 SUNCOIN, bezpieczna", "Orbital caravan - 32 SUNCOIN, safe"), state.ascii_mode)))
    if state.money >= 12:
        options.append(("cargo", pick(state.lang, L("Lot towarowy na gapę - 12 SUNCOIN, ryzykowny", "Cargo ride - 12 SUNCOIN, risky"), state.ascii_mode)))
    if has_item(state, "diplomatic_pass") or (
        state.skills.get("negotiation", 0) >= 2 and state.skills.get("diplomacy", 0) >= 2 and state.reputation.get("traders", 0) >= 1
    ):
        options.append(("diplomatic", pick(state.lang, L("Przepustka dyplomatyczna - wymaga zaufania", "Diplomatic passage - requires trust"), state.ascii_mode)))
    return options


def perform_travel(state: GameState, rng: random.Random) -> tuple[str | None, str]:
    lang = state.lang
    ascii_mode = state.ascii_mode
    loc_id = current_location(state)
    if loc_id is None or "travel" not in LOCATIONS[loc_id]["services"]:
        msg = t(lang, "travel_no_port", ascii_mode)
        print(box(t(lang, "travel_title", ascii_mode), [msg]))
        return None, msg
    methods = travel_options(state)
    if not methods:
        msg = t(lang, "travel_no_option", ascii_mode)
        print(box(t(lang, "travel_title", ascii_mode), [msg]))
        return location_name(loc_id, lang, ascii_mode), msg
    method = choose_from_numbered(lang, ascii_mode, "travel_method", methods, allow_back=True)
    if method is None:
        return location_name(loc_id, lang, ascii_mode), t(lang, "back", ascii_mode)
    destinations = [
        (planet, planet_name(planet, lang, ascii_mode))
        for planet in PLANETS
        if planet != state.planet
    ]
    destination = choose_from_numbered(lang, ascii_mode, "travel_destination", destinations, allow_back=True)
    if destination is None:
        return location_name(loc_id, lang, ascii_mode), t(lang, "back", ascii_mode)
    old_planet = state.planet
    if method == "caravan":
        state.money -= 32
        effect = pick(lang, L("bezpieczny przelot", "safe flight"), ascii_mode)
    elif method == "cargo":
        state.money -= 12
        loss = damage_reduction(state, rng.randint(4, 12), "ion_shield")
        state.energy = clamp_energy(state, state.energy - loss)
        effect = t(lang, "travel_risky", ascii_mode, effect=f"-{loss} {t(lang, 'energy', ascii_mode)}")
    else:
        if has_item(state, "diplomatic_pass"):
            remove_item(state, "diplomatic_pass", 1)
        add_reputation(state, "traders", 1)
        effect = pick(lang, L("przejście dyplomatyczne bez opłaty", "free diplomatic passage"), ascii_mode)
    state.planet = destination
    port = PLANETS[destination]["safe_port"]
    state.position = location_position(port, state.config)
    state.visited_planets.add(destination)
    mark_location_visit(state)
    msg = t(lang, "travel_success", ascii_mode, planet=planet_name(destination, lang, ascii_mode), position=pos_text(state.position))
    full = f"{planet_name(old_planet, lang, ascii_mode)} -> {planet_name(destination, lang, ascii_mode)}. {msg}. {effect}"
    achievement = unlock_achievement(state, "ach_travel", L("Paszport Gwiazd", "Star Passport"))
    if achievement:
        full = f"{full} {t(lang, 'achievement', ascii_mode, name=achievement)}"
    add_history(state, full)
    print(box(t(lang, "travel_title", ascii_mode), [full]))
    return location_name(port, lang, ascii_mode), full


def handle_ambush(state: GameState, rng: random.Random) -> str:
    lang = state.lang
    ascii_mode = state.ascii_mode
    options: list[tuple[str, str, dict[str, object]]] = []
    if state.money >= 9:
        options.append(("pay", t(lang, "ambush_pay", ascii_mode), {"money": -9, "rep": {"raiders": 1}}))
    if state.skills.get("negotiation", 0) >= 1 or has_item(state, "negotiator_radio"):
        options.append(("negotiate", t(lang, "ambush_negotiate", ascii_mode), {"rep": {"raiders": 1}, "skills": {"calm": 1}}))
    if has_item(state, "smoke_charge"):
        options.append(("smoke", t(lang, "ambush_smoke", ascii_mode), {"remove_items": {"smoke_charge": 1}, "score": 10}))
    if has_item(state, "emp_pulse"):
        options.append(("emp", t(lang, "ambush_emp", ascii_mode), {"remove_items": {"emp_pulse": 1}, "energy": -4, "score": 15}))
    options.append(("flee", t(lang, "ambush_flee", ascii_mode), {"energy": -(7 - min(3, state.skills.get("calm", 0))), "damage": 1}))
    choice = choose_from_numbered(lang, ascii_mode, "ambush_title", [(k, label) for k, label, _ in options])
    effects = next(eff for key, _, eff in options if key == choice)
    if choice == "negotiate":
        chance = 45 + state.skills.get("negotiation", 0) * 15 + state.reputation.get("raiders", 0) * 4
        if rng.randint(1, 100) > chance:
            effects = {"energy": -6, "money": -min(state.money, 5), "damage": 1}
    result = apply_effects(state, effects)
    add_history(state, f"{t(lang, 'event_ambush', ascii_mode)}: {result}")
    return result


def handle_merchant_event(state: GameState, rng: random.Random) -> str:
    item = rng.choice(["smoke_charge", "repair_kit", "decoy_beacon", "signal_marker"])
    price = shop_price(state, item, max(4, SHOP_PRICES[item] - 3))
    if state.money < price:
        return pick(state.lang, L("handlarz pojawił się, ale zabrakło SUNCOIN", "a trader appeared, but you lacked SUNCOIN"), state.ascii_mode)
    label = t(state.lang, "merchant_buy", state.ascii_mode, item=item_name(item, state.lang, state.ascii_mode), price=price)
    choice = choose_from_numbered(state.lang, state.ascii_mode, "merchant_title", [("buy", label), ("skip", pick(state.lang, L("Podziękuj i jedź dalej", "Thank them and move on"), state.ascii_mode))])
    if choice == "buy":
        state.money -= price
        add_item(state, item, 1)
        result = t(state.lang, "event_trader_detail", state.ascii_mode, item=item_name(item, state.lang, state.ascii_mode))
    else:
        result = pick(state.lang, L("Nie kupiono niczego.", "Nothing was bought."), state.ascii_mode)
    add_history(state, result)
    return result


def apply_random_event(state: GameState, rng: random.Random) -> tuple[str | None, str | None]:
    chance = DIFFICULTY[state.config.difficulty]["event_chance"]
    if rng.randint(1, 100) > chance:
        return None, None
    lang = state.lang
    ascii_mode = state.ascii_mode
    planet_events = {
        "mars": ["meteor", "dust", "radio", "sos", "trader", "ambush", "capsule", "solar"],
        "europa": ["meteor", "ice", "radio", "sos", "trader", "ambush", "capsule", "solar"],
        "venus": ["acid", "radio", "sos", "trader", "ambush", "capsule", "solar"],
    }
    event = rng.choice(planet_events[state.planet])
    if event == "meteor":
        loss = damage_reduction(state, rng.randint(6, 14), "thermal_armor")
        state.energy = clamp_energy(state, state.energy - loss)
        state.damage_count += 1
        detail = t(lang, "event_meteor_detail", ascii_mode, loss=loss)
    elif event == "dust":
        loss = max(0, rng.randint(4, 9) - state.skills.get("navigation", 0))
        state.energy = clamp_energy(state, state.energy - loss)
        detail = t(lang, "event_dust_detail", ascii_mode, loss=loss)
    elif event == "radio":
        state.atlas_blocked = state.steps + 2
        detail = t(lang, "event_radio_detail", ascii_mode)
    elif event == "sos":
        loss = max(1, 7 - state.skills.get("diplomacy", 0))
        state.energy = clamp_energy(state, state.energy - loss)
        add_reputation(state, "colonists", 1)
        state.score_bonus += 15
        detail = t(lang, "event_sos_detail", ascii_mode)
    elif event == "trader":
        detail = handle_merchant_event(state, rng)
    elif event == "ambush":
        result = handle_ambush(state, rng)
        detail = t(lang, "event_ambush_detail", ascii_mode, result=result)
    elif event == "acid":
        loss = damage_reduction(state, rng.randint(5, 12), "cloud_seals", "toxic_filter")
        state.energy = clamp_energy(state, state.energy - loss)
        state.damage_count += 1
        detail = t(lang, "event_acid_detail", ascii_mode, loss=loss)
    elif event == "ice":
        loss = damage_reduction(state, rng.randint(5, 12), "cryo_armor")
        state.energy = clamp_energy(state, state.energy - loss)
        state.damage_count += 1
        detail = t(lang, "event_ice_detail", ascii_mode, loss=loss)
    elif event == "capsule":
        bonus = 25 + state.skills.get("scanning", 0) * 5
        state.score_bonus += bonus
        add_item(state, "signal_marker", 1)
        detail = t(lang, "event_capsule_detail", ascii_mode, bonus=bonus)
    else:
        gain = 8 + state.skills.get("mechanics", 0) * 2
        state.energy = clamp_energy(state, state.energy + gain)
        detail = t(lang, "event_solar_detail", ascii_mode, gain=gain)
    name = t(lang, f"event_{event}", ascii_mode)
    if event in {"meteor", "dust", "radio", "ambush", "acid", "ice"}:
        achievement = unlock_achievement(state, "ach_danger", L("Spokój Pod Ciśnieniem", "Calm Under Pressure"))
        if achievement:
            detail = f"{detail} {t(lang, 'achievement', ascii_mode, name=achievement)}"
    add_history(state, f"{name}: {detail}")
    return name, detail


def print_step_report(
    state: GameState,
    action: str,
    before_planet: str,
    before_pos: tuple[int, int],
    before_energy: int,
    before_money: int,
    element: str | None,
    event: str | None,
    explanation: str,
) -> None:
    lang = state.lang
    ascii_mode = state.ascii_mode
    lines = [
        kv(t(lang, "step_action", ascii_mode), t(lang, f"action_{action}", ascii_mode)),
        kv(
            t(lang, "step_position", ascii_mode),
            f"{planet_name(before_planet, lang, ascii_mode)} {pos_text(before_pos)} -> {planet_name(state.planet, lang, ascii_mode)} {pos_text(state.position)}",
        ),
        kv(t(lang, "step_energy", ascii_mode), f"{before_energy} -> {state.energy}"),
        kv(t(lang, "step_money", ascii_mode), f"{before_money} -> {state.money}"),
        kv(t(lang, "step_element", ascii_mode), element or t(lang, "none", ascii_mode)),
        kv(t(lang, "step_event", ascii_mode), event or t(lang, "none", ascii_mode)),
        kv(t(lang, "step_explain", ascii_mode), explanation),
    ]
    print(box(t(lang, "step_title", ascii_mode, step=state.steps), lines))


def check_end_conditions(state: GameState) -> bool:
    if state.planet == state.config.goal_planet and state.position == state.config.goal:
        state.end_reason = "end_goal"
        state.status = "status_success"
        return True
    if state.energy <= 0:
        state.end_reason = "end_energy"
        state.status = "status_failure"
        return True
    if state.steps >= state.config.max_steps:
        state.end_reason = "end_steps"
        state.status = "status_partial"
        return True
    return False


def run_game(config: Config, world: dict[tuple[str, int, int], Element]) -> GameState:
    rng = random.Random(config.seed + 17)
    state = create_state(config, world)
    show_mission_summary(config)
    while True:
        if check_end_conditions(state):
            break
        raw = safe_input(t(state.lang, "turn_prompt", state.ascii_mode, step=state.steps + 1))
        action = normalize_action(raw)
        if action is None:
            print(t(state.lang, "unknown_command", state.ascii_mode))
            continue
        before_planet = state.planet
        before_pos = state.position
        before_energy = state.energy
        before_money = state.money
        element: str | None = None
        event: str | None = None
        explanation = ""
        if action == "QUIT":
            state.steps += 1
            state.end_reason = "end_quit"
            state.status = "status_aborted"
            explanation = t(state.lang, "end_quit", state.ascii_mode)
            print_step_report(state, action, before_planet, before_pos, before_energy, before_money, element, event, explanation)
            break
        if action == "LANG":
            state.lang = "en" if state.lang == "pl" else "pl"
            state.config.lang = state.lang
            explanation = t(state.lang, "language_changed", state.ascii_mode)
        elif action == "ASCII":
            state.ascii_mode = not state.ascii_mode
            state.config.ascii_mode = state.ascii_mode
            explanation = t(state.lang, "charset_changed", state.ascii_mode)
        elif action == "HELP":
            explanation = show_help(state)
        elif action in {"N", "S", "E", "W"}:
            element, event, explanation = perform_move(state, action)
            random_event, random_detail = apply_random_event(state, rng)
            if random_event:
                event = f"{event}; {random_event}" if event else random_event
                explanation = f"{explanation} {random_detail}"
        elif action == "SCAN":
            element, explanation = perform_scan(state)
        elif action == "ATLAS":
            explanation = show_atlas(state)
            achievement = unlock_achievement(state, "ach_atlas", L("Kartograf Bez Mapy", "Mapless Cartographer"))
            if achievement:
                event = t(state.lang, "achievement", state.ascii_mode, name=achievement)
                explanation = f"{explanation} {event}"
        elif action == "INV":
            explanation = show_inventory(state)
        elif action == "SKILLS":
            explanation = show_skills(state)
        elif action == "TALK":
            event, explanation = run_dialogue(state, rng)
            if event and explanation != t(state.lang, "back", state.ascii_mode):
                achievement = unlock_achievement(state, "ach_talk", L("Głos w Eterze", "Voice in the Ether"))
                if achievement:
                    event = f"{event}; {t(state.lang, 'achievement', state.ascii_mode, name=achievement)}"
                    explanation = f"{explanation} {t(state.lang, 'achievement', state.ascii_mode, name=achievement)}"
        elif action == "SHOP":
            element, explanation = perform_shop(state)
        elif action == "REST":
            element, explanation = perform_rest(state)
        elif action == "DRIVE":
            element, event, explanation = perform_drive(state)
            if (state.planet, state.position) != (before_planet, before_pos):
                random_event, random_detail = apply_random_event(state, rng)
                if random_event:
                    event = f"{event}; {random_event}" if event else random_event
                    explanation = f"{explanation} {random_detail}"
        elif action == "TRAVEL":
            element, explanation = perform_travel(state, rng)
        state.steps += 1
        print_step_report(state, action, before_planet, before_pos, before_energy, before_money, element, event, explanation)
    return state


def calculate_score(state: GameState) -> int:
    score = state.score_bonus
    if state.status == "status_success":
        score += 1000
    elif state.status == "status_aborted":
        score -= 80
    else:
        if state.planet == state.config.goal_planet:
            distance = manhattan(state.position, state.config.goal)
            max_distance = state.config.width + state.config.height
            score += max(0, 300 - distance * (300 // max(1, max_distance)))
        else:
            score += 90 * len(state.visited_planets)
    score += state.energy * 10
    score += state.money * 2
    score -= state.steps * 5
    score += state.bonus_count * 40
    score -= state.damage_count * 30
    score += sum(state.skills.values()) * 22
    score += sum(state.reputation.values()) * 8
    score += len(state.achievements) * 25
    score += len(state.visited_locations) * 8
    return max(0, score)


def compact_list(values: list[str], empty: str) -> str:
    return ", ".join(values) if values else empty


def expedition_style(state: GameState) -> str:
    lang = state.lang
    ascii_mode = state.ascii_mode
    if state.damage_count >= 2:
        return pick(lang, L("Ryzykant - załoga przetrwała pod presją.", "Risk Taker - the crew held under pressure."), ascii_mode)
    if sum(max(0, value) for value in state.reputation.values()) >= 4:
        return pick(lang, L("Dyplomata - rozmowy ważyły tyle co paliwo.", "Diplomat - words mattered as much as fuel."), ascii_mode)
    if len(state.visited_planets) >= 2 or len(state.visited_locations) >= 5:
        return pick(lang, L("Odkrywca - trasa zostawiła szeroki ślad.", "Explorer - the route left a wide trace."), ascii_mode)
    if state.skills.get("mechanics", 0) + state.skills.get("scanning", 0) >= 2:
        return pick(lang, L("Technik - czujniki i narzędzia prowadziły wyprawę.", "Technician - sensors and tools led the expedition."), ascii_mode)
    return pick(lang, L("Nawigator - decyzje były ostrożne i czytelne.", "Navigator - decisions stayed careful and clear."), ascii_mode)


def report_epilogue(state: GameState) -> str:
    lang = state.lang
    ascii_mode = state.ascii_mode
    messages = {
        "status_success": L("Na końcu trasy zostaje sygnał, do którego inni mogą bezpiecznie wrócić.", "At the end of the route remains a signal others can safely follow."),
        "status_failure": L("Ostatni pakiet danych nie ginie: terminal zapisuje go dla następnej załogi.", "The last data packet is not lost: the terminal saves it for the next crew."),
        "status_partial": L("Nie wszystko się udało, ale zebrane dane skracają drogę następnym.", "Not everything worked, but the gathered data shortens the next route."),
        "status_aborted": L("Wyprawę przerwano, lecz dziennik zachował decyzje i ślady przejazdu.", "The expedition stopped, but the log kept the choices and wheel traces."),
    }
    return pick(lang, messages.get(state.status or "status_aborted", messages["status_aborted"]), ascii_mode)


def show_report(state: GameState) -> None:
    lang = state.lang
    ascii_mode = state.ascii_mode
    config = state.config
    if state.end_reason is None:
        state.end_reason = "end_quit"
    if state.status is None:
        state.status = "status_aborted"
    distance = (
        manhattan(state.position, config.goal)
        if state.planet == config.goal_planet
        else f"{planet_name(config.goal_planet, lang, ascii_mode)}"
    )
    initial = (
        f"{pick(lang, MISSION_PROFILES[config.profile]['name'], ascii_mode)}; "
        f"{planet_name(config.start_planet, lang, ascii_mode)} {pos_text(config.start)} -> "
        f"{planet_name(config.goal_planet, lang, ascii_mode)} {pos_text(config.goal)}; "
        f"{t(lang, config.difficulty, ascii_mode)}; {t(lang, config.specialty, ascii_mode)}"
    )
    inventory = item_list_text(state)
    skills = ", ".join(
        f"{skill_name(skill, lang, ascii_mode)} {level}/3" for skill, level in state.skills.items() if level > 0
    ) or t(lang, "none", ascii_mode)
    reputation = ", ".join(
        f"{faction_name(f, lang, ascii_mode)} {value}" for f, value in state.reputation.items()
    )
    visited = ", ".join(
        [planet_name(p, lang, ascii_mode) for p in sorted(state.visited_planets)]
        + [location_name(loc, lang, ascii_mode) for loc in sorted(state.visited_locations)]
    )
    highlights = state.history[-14:] or [t(lang, "report_no_highlights", ascii_mode)]
    lines = [
        kv(t(lang, "report_status", ascii_mode), t(lang, state.status, ascii_mode)),
        kv(t(lang, "report_reason", ascii_mode), t(lang, state.end_reason, ascii_mode)),
        kv(t(lang, "report_initial", ascii_mode), initial),
        kv(t(lang, "world_size", ascii_mode), f"{config.width} x {config.height} {t(lang, 'sector_units', ascii_mode)}"),
        kv(t(lang, "world_scale", ascii_mode), t(lang, "world_scale_value", ascii_mode)),
        kv(
            t(lang, "report_final_position", ascii_mode),
            f"{planet_name(state.planet, lang, ascii_mode)} {pos_text(state.position)}",
        ),
        kv(t(lang, "report_steps", ascii_mode), state.steps),
        kv(t(lang, "report_energy", ascii_mode), state.energy),
        kv(t(lang, "report_money", ascii_mode), state.money),
        kv(t(lang, "report_distance", ascii_mode), distance),
        kv(t(lang, "report_score", ascii_mode), calculate_score(state)),
        kv(pick(lang, L("Styl wyprawy", "Expedition style"), ascii_mode), expedition_style(state)),
        kv(
            pick(lang, L("Co pokazuje projekt", "Project checklist"), ascii_mode),
            pick(
                lang,
                L(
                    "świat 2D, granice, zasoby, kroki, zdarzenia, dialogi, raport",
                    "2D world, bounds, resources, steps, events, dialogues, report",
                ),
                ascii_mode,
            ),
        ),
        kv(pick(lang, L("Epilog", "Epilogue"), ascii_mode), report_epilogue(state)),
        kv(t(lang, "report_inventory", ascii_mode), inventory),
        kv(t(lang, "report_skills", ascii_mode), skills),
        kv(t(lang, "report_reputation", ascii_mode), reputation),
        kv(t(lang, "report_achievements", ascii_mode), compact_list(state.achievements, t(lang, "none", ascii_mode))),
        kv(t(lang, "report_visited", ascii_mode), visited or t(lang, "none", ascii_mode)),
        t(lang, "report_highlights", ascii_mode) + ":",
        *[f"- {entry}" for entry in highlights],
    ]
    print(box(t(lang, "report_title", ascii_mode), lines))


def main() -> None:
    if "--self-test" in sys.argv:
        missing = set(TEXTS["pl"]) ^ set(TEXTS["en"])
        if missing:
            raise SystemExit(f"Missing localization keys: {sorted(missing)}")
        print(TEXTS["pl"]["self_test_ok"])
        return
    lang = "pl"
    ascii_mode = False
    while True:
        try:
            lang = choose_language(lang)
            show_intro(lang, ascii_mode)
            config = ask_start_parameters(lang, ascii_mode)
            world = generate_world(config)
            state = run_game(config, world)
            show_report(state)
            again = safe_input(t(state.lang, "again_prompt", state.ascii_mode)).strip().upper()
            if again == "L":
                lang = "pl"
                ascii_mode = False
                continue
            if again == "R":
                lang = state.lang
                ascii_mode = state.ascii_mode
                continue
            print(t(state.lang, "goodbye", state.ascii_mode))
            break
        except UserAbort:
            print(t(lang, "aborted_setup", ascii_mode))
            break


if __name__ == "__main__":
    main()
