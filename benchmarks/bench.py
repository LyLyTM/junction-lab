"""Print the census tables behind junction-lab's findings."""
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import junction_lab as J


def pct(x):
    return f"{100 * float(x):.2f}%"


print("== headline ==")
print(f"reduction {J.reduction()} = {pct(J.reduction())}, remaining {pct(J.remaining())}")
print(f"errors/part {float(J.per_part(J.BASE_ERRORS)):.3f} -> {float(J.per_part(J.AGENT_ERRORS)):.4f}, "
      f"saved/part {float(J.saved_per_part()):.3f}")
print(f"runtime breakeven x{float(J.runtime_breakeven()):.3f}")

print("\n== rounding inversion (n=112) ==")
print("75% ->", J.counts_for_rounded_percent(75, 112),
      "| 86% ->", J.counts_for_rounded_percent(86, 112),
      "| 1% ->", J.counts_for_rounded_percent(1, 112))
for n in (50, 100, 112, 200, 224, 448):
    print(f"n={n}: 75% {J.counts_for_rounded_percent(75, n)} 86% {J.counts_for_rounded_percent(86, n)}")

print("\n== concentration (clean 84 -> 96 of 112) ==")
for label, e, c in (("base", 615, 84), ("agent", 217, 96)):
    lo, hi = J.top_share_bounds(e, c)
    print(f"{label}: dirty {J.dirty_models(c)}, errors/dirty {float(J.errors_per_dirty(e, c)):.2f}, "
          f"max model in [{J.max_model_lower_bound(e, c)}, {J.max_model_upper_bound(e, c)}], "
          f"top share [{pct(lo)}, {pct(hi)}]")

print("\n== McNemar from marginals ==")
lo, hi, max_lost = J.mcnemar_chi2_range()
print(f"chi2 in [{float(lo):.2f}, {float(hi):.2f}], max regressions still p<0.05: {max_lost}")

print("\n== clustering ==")
for label, e, clean in (("base", 615, 0.75), ("agent", 217, 96 / 112)):
    mean = J.per_part(e)
    print(f"{label}: mean {float(mean):.3f}, Poisson clean {pct(J.poisson_clean(mean))} vs observed {pct(clean)}, "
          f"ZIP mu {J.zip_mu(mean, clean):.2f}, immune share {pct(J.zip_immune_share(mean, clean))}")

print("\n== coverage / fix rate ==")
for u in (Fraction(0), Fraction(1, 10), Fraction(1, 5), Fraction(3, 10)):
    print(f"u={pct(u)} -> fix rate needed {pct(J.fix_rate_needed(u))}")
print(f"max undecidable share (perfect fixes) {pct(J.max_undecidable_share())}")

print("\n== junctions per part ==")
print(f"min avg junctions/part (<=1 error each): {J.min_avg_junctions()}")
for j in (6, 10, 20, 50, 100):
    print(f"J={j}: base rate {pct(J.junction_error_rate(615, j))}, agent {pct(J.junction_error_rate(217, j))}")

print("\n== vs existing ~1% clean ==")
print(f"odds ratio base {float(J.odds_ratio(Fraction(3, 4), Fraction(1, 100))):.1f}, "
      f"agent {float(J.odds_ratio(Fraction(43, 50), Fraction(1, 100))):.1f}")

print("\n== uncertainty toys ==")
for k in (84, 96):
    lo, hi = J.wilson(k, 112)
    print(f"Wilson95 {k}/112: [{pct(lo)}, {pct(hi)}]")
print(f"unpaired SE of clean-share diff {100 * J.clean_diff_se_unpaired():.2f} pp")
lo, hi = J.poisson_ratio_ci()
print(f"Poisson ratio CI [{lo:.3f}, {hi:.3f}] -> reduction [{pct(1 - hi)}, {pct(1 - lo)}]")

print("\n== clean targets (of 112) ==")
for t in (Fraction(9, 10), Fraction(19, 20), Fraction(99, 100)):
    k = J.clean_needed(t)
    print(f">= {pct(t)}: clean >= {k}, dirty <= {112 - k}")
