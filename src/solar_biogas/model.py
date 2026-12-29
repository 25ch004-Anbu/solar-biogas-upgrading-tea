"""Solar-assisted membrane/PSA biogas upgrading exergy and LCOB."""
from __future__ import annotations


def biogas_upgrading_tea(raw_nm3_h: float = 500.0, ch4_frac: float = 0.60, solar_share: float = 0.65) -> dict[str, float]:
    lhv_ch4_kwh_nm3 = 9.97
    recovery = 0.96
    cbg_energy_kwh_yr = raw_nm3_h * ch4_frac * recovery * lhv_ch4_kwh_nm3 * 8000.0
    sec_kwh_nm3 = 0.28
    elec_kwh_yr = raw_nm3_h * sec_kwh_nm3 * 8000.0
    grid_cost = elec_kwh_yr * (1.0 - solar_share) * 0.095
    pv_kw = (raw_nm3_h * sec_kwh_nm3) * solar_share * 3.0
    crf = 0.08 * (1.08**20) / (1.08**20 - 1.0)
    capex = 1.4e6 * (raw_nm3_h / 500.0) ** 0.72 + pv_kw * 650.0
    opex = 0.045 * capex + grid_cost
    lcob_usd_mwh = (crf * capex + opex) / (cbg_energy_kwh_yr / 1000.0)
    # Exergy efficiency (chemical exergy ≈ 1.06 * LHV)
    ex_in = raw_nm3_h * ch4_frac * lhv_ch4_kwh_nm3 * 1.06 + raw_nm3_h * sec_kwh_nm3
    ex_out = raw_nm3_h * ch4_frac * recovery * lhv_ch4_kwh_nm3 * 1.06
    return {"solar_share": solar_share, "exergy_eff_pct": float(100.0 * ex_out / ex_in), "LCOB_USD_MWh": float(lcob_usd_mwh), "LCOB_USD_kg": float(lcob_usd_mwh * 13.89 / 1000.0), "CAPEX_USD": float(capex)}
