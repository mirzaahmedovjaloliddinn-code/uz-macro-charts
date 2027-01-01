import requests
import matplotlib.pyplot as plt

def get_data(code):
    url = f"https://api.worldbank.org/v2/country/UZB/indicator/{code}"
    r = requests.get(url, params={"format": "json", "per_page": 100}, timeout=30)
    r.raise_for_status()
    rows = [x for x in r.json()[1] if x["value"] is not None]
    rows.sort(key=lambda x: int(x["date"]))
    return [int(x["date"]) for x in rows], [x["value"] for x in rows]

charts = {
    "GDP growth (%)": "NY.GDP.MKTP.KD.ZG",
    "Inflation, CPI (%)": "FP.CPI.TOTL.ZG",
}

fig, axes = plt.subplots(2, 1, figsize=(9, 7))
for ax, (title, code) in zip(axes, charts.items()):
    years, values = get_data(code)
    ax.plot(years, values, marker="o")
    ax.set_title(f"Uzbekistan: {title}")
    ax.grid(True)

plt.tight_layout()
plt.savefig("uz_macro.png")
plt.show()
