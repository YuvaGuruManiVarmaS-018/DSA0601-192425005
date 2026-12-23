# Set 1 — Question 4: Tableau Interactive Dashboard Guide

**Dataset:** `EV_Charging_Sessions.csv`

## Step 1: Import Data
1. Open **Tableau Desktop / Public**.
2. Click **Connect → Text File** and select `EV_Charging_Sessions.csv`.
3. Verify data types:
   - `Session_ID`, `Station_City`, `Charger_Type`: **String**
   - `Start_Hour`: **Number (whole)**
   - `Energy_kWh`: **Number (decimal)**
   - `Duration_min`, `Cost_Rs`: **Number (whole)**
   - `Session_Date`: **Date**

## Step 2: Sheet 1 — Highlight Table (`Station_City × Charger_Type`)
1. Rename Sheet 1 to **Energy Highlight Table**.
2. Drag **`Station_City`** to **Rows**.
3. Drag **`Charger_Type`** to **Columns**.
4. Drag **`Energy_kWh`** to **Text** and also to **Color** on the **Marks** card (aggregation: `SUM`).
5. Change the mark type dropdown from *Automatic* to **Square** (or click *Show Me → Highlight Tables*).
6. Expected totals:
   - Bengaluru: Fast `36.8`, Slow `18.2` kWh
   - Chennai: Fast `72.6` kWh
   - Hyderabad: Fast `28.4`, Slow `15.6` kWh

## Step 3: Sheet 2 — Line Chart (Monthly Energy Delivered)
1. Create a new sheet named **Monthly Energy Trend**.
2. Drag **`Session_Date`** to **Columns** and set it to continuous **Month** (`MONTH(Session_Date)`).
3. Drag **`Energy_kWh`** to **Rows** (`SUM(Energy_kWh)`).
4. Drag **`Energy_kWh`** to **Label** and enable **Markers** on the Line mark.
5. Expected totals:
   - Jan 2025: `50.7` kWh
   - Feb 2025: `55.7` kWh
   - Mar 2025: `65.2` kWh

## Step 4: Add Shared Filters
1. On Sheet 1, drag **`Charger_Type`** and **`Session_Date`** onto the **Filters** shelf.
2. Right-click each filter → **Apply to Worksheets → All Using This Data Source**.

## Step 5: Combine into an Interactive Dashboard
1. Click **New Dashboard** and name it **EV Charging Station Utilization**.
2. Place **Energy Highlight Table** and **Monthly Energy Trend** side by side.
3. Show both **`Charger_Type`** (multiple values dropdown/checkboxes) and **`Session_Date`** (range/list) filters in a side panel.
4. Click the **Energy Highlight Table** container → enable **Use as Filter** (funnel icon) so selecting a city or charger type dynamically updates the monthly trend line.
