"""Exact toy models around JunctionAgent headline numbers (arXiv:2612.40423).

Only the abstract's headline numbers are used: 615 -> 217 junction errors
on 112 test parts (65% fewer), share of models with no junction error
75% -> 86%, existing reconstruction methods about 1%, similar run time.
Everything else here is self-built formalisation: rounding inversion,
concentration bounds, paired (McNemar) bounds from marginals alone,
zero-inflated-Poisson clustering, coverage/fix-rate algebra and census
tables.  Exact ``Fraction`` arithmetic wherever the quantity is rational.
No reproduction of the paper's agent, benchmark, scans or measurements.
"""

from fractions import Fraction
from math import ceil, exp, log, sqrt

BASE_ERRORS = 615
AGENT_ERRORS = 217
PARTS = 112
BASE_CLEAN_PCT = 75
AGENT_CLEAN_PCT = 86
EXISTING_CLEAN_PCT = 1


# --- headline arithmetic -------------------------------------------------

def reduction(base=BASE_ERRORS, agent=AGENT_ERRORS):
    """Fraction of errors removed."""
    return Fraction(base - agent, base)


def remaining(base=BASE_ERRORS, agent=AGENT_ERRORS):
    return Fraction(agent, base)


def per_part(errors, parts=PARTS):
    return Fraction(errors, parts)


def saved_per_part(base=BASE_ERRORS, agent=AGENT_ERRORS, parts=PARTS):
    return Fraction(base - agent, parts)


def runtime_breakeven(base=BASE_ERRORS, agent=AGENT_ERRORS):
    """How many times longer the agent could run and still match the
    base agent's errors-per-unit-time."""
    return Fraction(base, agent)


# --- rounding inversion --------------------------------------------------

def counts_for_rounded_percent(pct, n):
    """All counts k of n whose percentage rounds (half-up) to ``pct``."""
    lo = Fraction(2 * pct - 1, 200) * n
    hi = Fraction(2 * pct + 1, 200) * n
    return [k for k in range(n + 1) if lo <= k < hi]


def clean_counts(n=PARTS):
    """(base, agent, existing) count options implied by 75/86/1% of n."""
    return (
        counts_for_rounded_percent(BASE_CLEAN_PCT, n),
        counts_for_rounded_percent(AGENT_CLEAN_PCT, n),
        counts_for_rounded_percent(EXISTING_CLEAN_PCT, n),
    )


# --- concentration among dirty models ------------------------------------

def dirty_models(clean, n=PARTS):
    return n - clean


def errors_per_dirty(errors, clean, n=PARTS):
    return Fraction(errors, dirty_models(clean, n))


def max_model_lower_bound(errors, clean, n=PARTS):
    """Pigeonhole: some dirty model carries at least this many errors."""
    d = dirty_models(clean, n)
    return -(-errors // d)


def max_model_upper_bound(errors, clean, n=PARTS):
    """Most concentrated case: every other dirty model has exactly 1."""
    return errors - dirty_models(clean, n) + 1


def top_share_bounds(errors, clean, n=PARTS):
    """(min possible, max possible) share of all errors in one model."""
    return (
        Fraction(max_model_lower_bound(errors, clean, n), errors),
        Fraction(max_model_upper_bound(errors, clean, n), errors),
    )


# --- paired bounds from marginals alone (McNemar) -------------------------

def mcnemar_chi2_range(base_clean=84, agent_clean=96, n=PARTS):
    """Net clean gain is fixed by the marginals, but the split into
    gained/lost pairs is not.  Returns (min, max) McNemar chi2 over all
    paired tables compatible with the marginals, plus the largest number
    of regressions (lost pairs) still significant at 5% (chi2 >= 3.841).
    """
    net = agent_clean - base_clean
    max_lost = min(n - agent_clean, base_clean)
    chi2 = []
    max_lost_sig = None
    for lost in range(max_lost + 1):
        gained = lost + net
        if gained > n - base_clean:
            break
        value = Fraction(net * net, gained + lost)
        chi2.append(value)
        if value >= Fraction(3841, 1000):
            max_lost_sig = lost
    return min(chi2), max(chi2), max_lost_sig


# --- clustering: Poisson vs observed clean share --------------------------

def poisson_clean(mean_errors):
    """P(no error) if errors were Poisson across parts."""
    return exp(-float(mean_errors))


def zip_mu(mean_errors, p_clean):
    """Zero-inflated Poisson: a fraction pi of parts is immune, the rest
    Poisson(mu).  Given the mean and P(clean), solve for mu by bisection.
    P(clean) = 1 - mean/mu + (mean/mu) * exp(-mu)."""
    mean = float(mean_errors)

    def p0(mu):
        return 1.0 - mean / mu + (mean / mu) * exp(-mu)

    lo, hi = mean, mean * 1000.0
    for _ in range(200):
        mid = (lo + hi) / 2
        if p0(mid) < p_clean:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def zip_immune_share(mean_errors, p_clean):
    mu = zip_mu(mean_errors, p_clean)
    return 1.0 - float(mean_errors) / mu


# --- coverage / fix-rate algebra ------------------------------------------

def fix_rate_needed(undecidable_share):
    """Toy: verdicts cover (1-u) of junctions, fix rate f among covered,
    no new errors.  Remaining ratio = 1 - (1-u) f, so f is pinned by u."""
    u = Fraction(undecidable_share)
    return reduction() / (1 - u)


def max_undecidable_share():
    """Largest u compatible with the headline if f = 1 (perfect fixes)."""
    return remaining()


# --- junctions per part census --------------------------------------------

def min_avg_junctions(errors=BASE_ERRORS, parts=PARTS):
    """If each junction contributes at most one error, the average part
    must have at least this many junctions."""
    return ceil(Fraction(errors, parts))


def junction_error_rate(errors, junctions_per_part, parts=PARTS):
    return Fraction(errors, parts * junctions_per_part)


# --- comparisons with existing methods -------------------------------------

def odds(p):
    p = Fraction(p)
    return p / (1 - p)


def odds_ratio(p, q):
    return odds(p) / odds(q)


# --- uncertainty toys -------------------------------------------------------

def wilson(k, n, z=1.959964):
    p = k / n
    denom = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / denom
    half = z * sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / denom
    return centre - half, centre + half


def clean_diff_se_unpaired(n=PARTS):
    """SE of the 75% -> 86% difference treating arms as independent
    (the paired design should do better; this is the pessimistic toy)."""
    return sqrt(0.75 * 0.25 / n + 0.86 * 0.14 / n)


def poisson_ratio_ci(base=BASE_ERRORS, agent=AGENT_ERRORS, z=1.959964):
    """CI for agent/base error ratio under independent-Poisson counts
    (clustering makes the real interval wider)."""
    ratio = agent / base
    se = sqrt(1 / base + 1 / agent)
    return ratio * exp(-z * se), ratio * exp(z * se)


# --- targets -----------------------------------------------------------------

def clean_needed(target_share, n=PARTS):
    """Smallest clean count reaching at least ``target_share`` of n."""
    return ceil(Fraction(target_share) * n)
