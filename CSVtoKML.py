import pandas as pd
import simplekml
import os

# ======================================
# USER SETTINGS
# ======================================
BASE_DIR = r"D:PYTHON\PYTHON CODE FOR ALL TASKS\CSV_to_KML_python_code"
CSV_FILE = os.path.join(BASE_DIR, "CSVtoKML.csv")
OUTPUT_KML = os.path.join(BASE_DIR, "Tilt_sensors_points.kml")

# ======================================
# READ CSV FILE
# ======================================
try:
    df = pd.read_csv(CSV_FILE, encoding="latin1")
    print("CSV file loaded successfully.")
except Exception as e:
    print("Error reading CSV file:", e)
    exit()

# Normalize column names
df.columns = df.columns.str.strip().str.lower()

# Required columns
required_cols = {"no", "latitude", "longitude"}
if not required_cols.issubset(df.columns):
    print("CSV must contain columns: No, latitude, longitude")
    exit()

# ======================================
# CREATE KML OBJECT  ✅ REQUIRED
# ======================================
kml = simplekml.Kml()

# ======================================
# ADD POINTS (STABLE – NO MOVEMENT)
# ======================================
for _, row in df.iterrows():
    try:
        lat = float(row["latitude"])
        lon = float(row["longitude"])
    except (ValueError, TypeError):
        continue

    pnt = kml.newpoint(
        name=f"Tilt Sensor {row['no']}",
        coords=[(lon, lat)]
    )

    # 🔒 LOCK POINT TO GROUND
    pnt.altitudemode = simplekml.AltitudeMode.clamptoground
    pnt.extrude = 0

    # 🔒 ICON & LABEL STABILITY
    pnt.style.iconstyle.icon.href = (
        "http://maps.google.com/mapfiles/kml/shapes/placemark_circle.png"
    )
    pnt.style.iconstyle.scale = 1.6
    pnt.style.labelstyle.scale = 1.3

# ======================================
# SAVE KML
# ======================================
kml.save(OUTPUT_KML)

print("✅ KML created successfully:")
print(OUTPUT_KML)
