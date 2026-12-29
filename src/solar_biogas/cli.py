from __future__ import annotations

import argparse
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from solar_biogas.model import biogas_upgrading_tea


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--out-dir", default="results")
    out_dir = Path(p.parse_args().out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    shares = np.linspace(0.0, 0.9, 10)
    res = [biogas_upgrading_tea(solar_share=float(s)) for s in shares]
    plt.figure(figsize=(8.4, 4.3), dpi=180)
    plt.plot(shares * 100, [r["LCOB_USD_MWh"] for r in res], "o-", color="#0f766e", lw=2)
    plt.xlabel("Solar PV Electricity Share (%)")
    plt.ylabel("LCOB (USD/MWh)")
    plt.title(f"Solar-Assisted Biogas Upgrading LCOB (η_ex={res[0]['exergy_eff_pct']:.1f}%)")
    plt.grid(alpha=0.25)
    plt.tight_layout()
    plt.savefig(out_dir / "overview.png", dpi=180, bbox_inches="tight")
    plt.close()
    (out_dir / "summary.json").write_text(json.dumps({"project_id": "A-05", "data_origin": "literature_parameterized_tea", "sweep": res}, indent=2), encoding="utf-8")
    (out_dir / "VERIFICATION_REPORT.md").write_text(f"# A-05 Verification Report\n\n- **Exergy efficiency:** {res[0]['exergy_eff_pct']:.2f}%\n- **LCOB @ 0% solar:** ${res[0]['LCOB_USD_MWh']:.2f}/MWh vs @ 60% solar: ${res[6]['LCOB_USD_MWh']:.2f}/MWh\n", encoding="utf-8")


if __name__ == "__main__":
    main()
