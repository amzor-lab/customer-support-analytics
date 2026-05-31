import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta


# ---------------------
# KONFIG
# ---------------------

NUM_TICKETS = 10000
START_DATE = datetime(2025, 1, 1)

# ---------------------
# LISTEN
# ---------------------

categories = {
    "Vertrag": ["Kündigung", "Tarifänderung", "Neuvertrag"],
    "Schaden": ["Unfall", "Diebstahl", "Naturereignis"],
    "Rechnung": ["Reklamation", "Frage", "Mahnung"],
    "Technisches Problem": ["Login", "App", "Website"]
}

channels = ["Telefon", "E-Mail", "Chat"]
customer_types = ["Neu", "Bestand"]

locations = [
    "Baden-Württemberg", "Bayern", "Berlin", "Brandenburg", "Bremen",
    "Hamburg", "Hessen", "Mecklenburg-Vorpommern", "Niedersachsen",
    "Nordrhein-Westfalen", "Rheinland-Pfalz", "Saarland",
    "Sachsen", "Sachsen-Anhalt", "Schleswig-Holstein", "Thüringen"
]

status_list = ["Offen", "Gelöst", "Eskaliert"]
agent_experience_levels = ["Junior", "Senior"]

# ---------------------
# DATEN GENERIEREN
# ---------------------

data = []

for i in range(NUM_TICKETS):

    # ----- DATUM -----
    created_at = START_DATE + timedelta(
        days=random.randint(0, 365),
        hours=random.randint(7, 18),
        minutes=random.randint(0, 59)
    )

    # ----- BASISZEITEN -----
    waiting_time = np.random.randint(1, 60)
    handling_time = np.random.randint(5, 60)

    # ----- STATUS -----
    status = random.choices(
        status_list,
        weights=[0.3, 0.6, 0.1]
    )[0]

    # ----- AGENT EXPERIENCE -----
    if status == "Eskaliert":
        agent_experience = "Senior"
    else:
        agent_experience = random.choices(
            agent_experience_levels,
            weights=[0.6, 0.4]
        )[0]

    # ----- AGENT ID -----
    if agent_experience == "Junior":
        agent_id = random.randint(1, 12)
    else:
        agent_id = random.randint(13, 20)

    # Senior schneller, Eskalation komplexer
    if agent_experience == "Senior":
        handling_time = int(handling_time * 0.8)

    if status == "Eskaliert":
        handling_time = int(handling_time * 1.3)

    # ----- STATUS-LOGIK -----
    if status == "Gelöst":
        resolved_at = created_at + timedelta(
            minutes=int(waiting_time + handling_time)
        )
        kundenzufriedenheit = random.randint(1, 5)
    else:
        resolved_at = None
        kundenzufriedenheit = None

    # ----- KATEGORIEN -----
    kategorie = random.choice(list(categories.keys()))
    unterkategorie = random.choice(categories[kategorie])

    # ----- KANAL -----
    kanal = random.choice(channels)

    # ----- ROW -----
    row = {
        "ticket_id": f"T{i:06d}",
        "created_at": created_at,
        "resolved_at": resolved_at,
        "kategorie": kategorie,
        "unterkategorie": unterkategorie,
        "kanal": kanal,
        "kundentyp": random.choice(customer_types),
        "kundenalter": random.randint(18, 80),
        "kundenstandort": random.choice(locations),
        "agent_id": agent_id,
        "agent_experience": agent_experience,
        "status": status,
        "wartezeit_min": waiting_time,
        "bearbeitungszeit_min": handling_time,
        "kundenzufriedenheit": kundenzufriedenheit
    }

    data.append(row)

df = pd.DataFrame(data)

df.to_csv("data/raw/tickets_raw.csv", index=False)

print("✅ Daten erfolgreich generiert")