import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import junction_lab as J


def test_reduction_exact():
    assert J.reduction() == Fraction(398, 615)
    assert abs(float(J.reduction()) - 0.6472) < 5e-5  # rounds to 65%


def test_remaining_and_per_part():
    assert J.remaining() == Fraction(217, 615)
    assert J.per_part(615) == Fraction(615, 112)
    assert J.per_part(217) == Fraction(31, 16)
    assert J.saved_per_part() == Fraction(199, 56)


def test_runtime_breakeven():
    assert J.runtime_breakeven() == Fraction(615, 217)
    assert 2.83 < float(J.runtime_breakeven()) < 2.84


def test_rounding_inversion_112():
    assert J.clean_counts() == ([84], [96], [1])


def test_rounding_inversion_other_n():
    assert J.counts_for_rounded_percent(75, 50) == []
    assert J.counts_for_rounded_percent(86, 50) == [43]
    assert J.counts_for_rounded_percent(75, 200) == [149, 150]
    assert J.counts_for_rounded_percent(86, 224) == [192, 193]


def test_clean_gain_exact_pp():
    assert Fraction(96 - 84, 112) == Fraction(3, 28)  # 10.71 pp, not 11


def test_dirty_and_severity():
    assert J.dirty_models(84) == 28
    assert J.dirty_models(96) == 16
    assert J.errors_per_dirty(615, 84) == Fraction(615, 28)
    assert J.errors_per_dirty(217, 96) == Fraction(217, 16)


def test_decomposition_multiplies_back():
    fewer_dirty = Fraction(16, 28)
    less_severe = J.errors_per_dirty(217, 96) / J.errors_per_dirty(615, 84)
    assert fewer_dirty * less_severe == J.remaining()


def test_concentration_bounds():
    assert J.max_model_lower_bound(615, 84) == 22
    assert J.max_model_upper_bound(615, 84) == 588
    assert J.max_model_lower_bound(217, 96) == 14
    assert J.max_model_upper_bound(217, 96) == 202
    lo, hi = J.top_share_bounds(615, 84)
    assert lo == Fraction(22, 615) and hi == Fraction(588, 615)


def test_mcnemar_range():
    lo, hi, max_lost = J.mcnemar_chi2_range()
    assert hi == 12
    assert lo == Fraction(144, 44)
    assert max_lost == 12  # 13 regressions would break p<0.05


def test_poisson_clean_far_below_observed():
    assert J.poisson_clean(J.per_part(615)) < 0.005
    assert 0.14 < J.poisson_clean(J.per_part(217)) < 0.15


def test_zip_mu_matches_dirty_severity():
    mu_base = J.zip_mu(J.per_part(615), 0.75)
    assert abs(mu_base - 615 / 28) < 0.01
    mu_agent = J.zip_mu(J.per_part(217), 96 / 112)
    assert abs(mu_agent - 217 / 16) < 0.01


def test_zip_immune_share():
    assert abs(J.zip_immune_share(J.per_part(615), 0.75) - 0.75) < 0.001


def test_fix_rate_algebra():
    assert J.fix_rate_needed(Fraction(0)) == J.reduction()
    assert J.fix_rate_needed(Fraction(1, 5)) == Fraction(398, 615) / Fraction(4, 5)
    assert J.fix_rate_needed(Fraction(3, 10)) > Fraction(9, 10)


def test_max_undecidable():
    assert J.max_undecidable_share() == Fraction(217, 615)
    assert J.fix_rate_needed(J.max_undecidable_share()) == 1


def test_min_junctions():
    assert J.min_avg_junctions() == 6
    assert J.junction_error_rate(615, 5) > 1  # impossible at <=1 error/junction
    assert J.junction_error_rate(615, 6) == Fraction(615, 672)


def test_junction_rate_census():
    assert J.junction_error_rate(615, 20) == Fraction(615, 2240)
    assert J.junction_error_rate(217, 50) == Fraction(217, 5600)


def test_odds_ratios():
    assert J.odds_ratio(Fraction(3, 4), Fraction(1, 100)) == 297
    assert J.odds_ratio(Fraction(43, 50), Fraction(1, 100)) == Fraction(4257, 7)


def test_wilson_intervals():
    lo, hi = J.wilson(84, 112)
    assert 0.66 < lo < 0.67 and 0.82 < hi < 0.83
    lo, hi = J.wilson(96, 112)
    assert 0.78 < lo < 0.79 and 0.91 < hi < 0.92


def test_unpaired_se():
    assert 0.052 < J.clean_diff_se_unpaired() < 0.053


def test_poisson_ratio_ci():
    lo, hi = J.poisson_ratio_ci()
    assert 0.30 < lo < 0.31 and 0.41 < hi < 0.42
    assert lo < 217 / 615 < hi


def test_clean_targets():
    assert J.clean_needed(Fraction(9, 10)) == 101
    assert J.clean_needed(Fraction(19, 20)) == 107
    assert J.clean_needed(Fraction(99, 100)) == 111


if __name__ == "__main__":
    fns = [v for k, v in sorted(globals().items()) if k.startswith("test_")]
    for fn in fns:
        fn()
    print(f"{len(fns)} tests pass")
