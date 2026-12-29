from solar_biogas.model import biogas_upgrading_tea


def test_exergy_bounded():
    r = biogas_upgrading_tea()
    assert 70.0 < r["exergy_eff_pct"] < 99.0
    assert r["LCOB_USD_MWh"] > 0.0
