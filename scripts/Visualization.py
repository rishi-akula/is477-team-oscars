import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
import argparse
root = Path(__file__).resolve().parent.parent
parser = argparse.ArgumentParser()
parser.add_argument('--output-dir', type=Path, default=root / 'outputs')
output_dir = parser.parse_args().output_dir
df = pd.read_csv(output_dir / "analysis_sample.csv",
                 dtype={"fips": str})
print("Number of counties:", len(df))
output = output_dir / "figures"
output.mkdir(parents=True, exist_ok=True)
sns.set_theme(style="whitegrid")
r = df["unemployment_pct"].corr(df["mental_distress_pct"])
plt.figure(figsize=(9, 6))
sns.regplot(data=df,
            x="unemployment_pct",
            y="mental_distress_pct",
            scatter_kws={"alpha": 0.3, "s": 15},
            line_kws={"color": "red"},
            ci=None)
plt.title(f"Unemployment vs. Adult Mental Distress (r = {r:.3f})")
plt.xlabel("Unemployment Rate (%)")
plt.ylabel("Age-Adjusted Adult Mental Distress (%)")
plt.tight_layout()
plt.savefig(output / "unemployment.png", dpi=300)
plt.close()
print("Unemployment visualization saved successfully.")
