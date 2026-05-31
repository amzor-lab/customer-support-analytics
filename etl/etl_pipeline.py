import pandas as pd

# -------------------
# LOAD (Extract)
# -------------------

df = pd.read_csv("data/raw/tickets_raw.csv")

print("✅ Daten geladen")

# -------------------
# VALIDATE
# -------------------

required_columns = [
    "ticket_id",
    "created_at",
    "wartezeit_min",
    "bearbeitungszeit_min",
    "status"
]

for col in required_columns:
    if df[col].isnull().any():
        print(f"⚠️ Achtung: Fehlende Werte in {col}")

# ✅ Validierung nur für GELÖSTE Tickets
df_geloest = df[df["status"] == "Gelöst"]

# Prüfen ohne Null-Werte
assert df_geloest["kundenzufriedenheit"].dropna().between(1, 5).all()

print("✅ Validierung abgeschlossen")

# -------------------
# TRANSFORM
# -------------------

df["created_at"] = pd.to_datetime(df["created_at"])
df["resolved_at"] = pd.to_datetime(df["resolved_at"])

# Zeitfeatures
df["wochentag"] = df["created_at"].dt.day_name()
df["monat"] = df["created_at"].dt.month
df["woche"] = df["created_at"].dt.isocalendar().week
df["hour"] = df["created_at"].dt.hour

# Zeitfenster
def get_time_slot(hour):
    if 7 <= hour < 11:
        return "Morgen"
    elif 11 <= hour < 14:
        return "Mittag"
    else:
        return "Nachmittag"

df["zeitfenster"] = df["hour"].apply(get_time_slot)

# -------------------
# SLA
# -------------------

df["sla_verletzt"] = df["wartezeit_min"] > 30

print("✅ Transformation abgeschlossen")

# -------------------
# SAVE (Load)
# -------------------

df.to_csv("data/analytics_ready/tickets_final.csv", index=False)

print("✅ Finale Daten gespeichert")