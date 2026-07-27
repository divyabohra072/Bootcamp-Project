import pandas as pd
import unicodedata
import matplotlib.pyplot as plt

xl = pd.ExcelFile("/Users/divyabohra/Desktop/Social Mapping.xlsx")   # <-- your path

# small helper: finds a column by a keyword, so messy spaces don't break things
def col(d, kw): return [c for c in d.columns if kw in c][0]

# ============ CHART 1: THE DROPOUT CLIFF ============
ch = pd.read_excel(xl, "group_lk5su69")                    # the children/youth sheet
ch["age"]   = pd.to_numeric(ch[col(ch, "उम्र")], errors="coerce")
ch["study"] = (ch[col(ch, "अध्ययनरत")] == "YES")           # True if studying
band = ch[ch["age"].between(3, 25)]
pct  = band.groupby(band["age"].astype(int))["study"].mean() * 100   # % studying at each age

plt.figure(figsize=(9, 5))
plt.plot(pct.index, pct.values, marker="o", linewidth=2.5, color="#534AB7")
plt.axvspan(13, 25, color="#D85A30", alpha=0.08)           # shade the drop-off zone
plt.title("The Dropout Cliff: school participation collapses after age 13", weight="bold")
plt.xlabel("Age (years)"); plt.ylabel("% currently studying")
plt.ylim(0, 100); plt.grid(alpha=0.25)
plt.tight_layout(); plt.show()

# ============ CHART 2: VILLAGE DEPRIVATION RANKING ============
df = pd.read_excel(xl, "Social Mapping New")
def nfc(s): return unicodedata.normalize("NFC", str(s)).strip()   # cleans village names
# 1 point each for: no toilet, no farmland, below poverty line
df["depriv"] = ((df[col(df,"शौचालय")]=="NO").astype(int)
              + (df[col(df,"खेती")]=="NO").astype(int)
              + (df["BPL"]=="YES").astype(int))
tr = {nfc(k): v for k, v in {
    "फलोदी":"Phalodi","कानासर":"Kanasar","देदासरी":"Dedasari","जागरिया":"Jagariya",
    "गोदरली":"Godarli","बड़ी ढाणी":"Badi Dhani","बड़ी सिड्ड":"Badi Sidd","चारणाई":"Charnai",
    "देगावडी":"Degawadi","मेघवालों का बास बाप":"Meghwalon ka Bas","मालियों का बास बाप":"Maliyon ka Bas",
    "गाड़ना":"Gadna","बेलदारो की ढाणी":"Beldaron ki Dhani","शेखासर":"Shekhasar","रावारा":"Rawara"
}.items()}
vd = df.groupby(col(df,"दूसरा दशक"))["depriv"].mean().sort_values()
labels = [tr.get(nfc(v), v) for v in vd.index]             # English labels for the audience

plt.figure(figsize=(9, 6))
plt.barh(labels, vd.values, color="#D85A30")
plt.title("Which villages are most deprived? (no toilet + no land + BPL)", weight="bold")
plt.xlabel("Deprivation score (0 = best, 3 = worst)")
plt.tight_layout(); plt.show()

# ============ CHART 3: MATERNAL CARE GAPS ============
bi = pd.read_excel(xl, "group_bi9gf68")                    # pregnant women sheet
gaps = {
    "No iron tablets":            (bi[col(bi,"आयरन")]=="नहीं").sum(),
    "Not registered\nfor care":   (bi[col(bi,"नामांकन")]=="कही भी नही हुआ").sum(),
    "No checkup\nat all":         (bi[col(bi,"जाँच")]=="एक भी नहीं").sum(),
}
plt.figure(figsize=(8, 5))
plt.bar(gaps.keys(), gaps.values(), color="#1D9E75")
for i, v in enumerate(gaps.values()):                      # number on top of each bar
    plt.text(i, v + 0.4, str(v), ha="center", weight="bold")
plt.title("Care gaps among 71 pregnant women", weight="bold")
plt.ylabel("Number of women missing this service")
plt.tight_layout(); plt.show()
