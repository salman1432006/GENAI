from budget import FeatureBudget

base = dict(requests_per_day=2000, avg_input_tokens=1200, avg_output_tokens=300,
            peak_requests_per_minute=30, input_price_per_million=0.30,
            output_price_per_million=1.20, rpm_limit=60, tpm_limit=100000,
            monthly_budget_usd=50, daily_budget_usd=2, safety_margin_percent=20)

scenarios = [
    ("Baseline", {}),
    ("More users (requests/day 2000 -> 3000)", dict(requests_per_day=3000)),
    ("Longer context (input 1200 -> 2400)", dict(avg_input_tokens=2400)),
    ("Longer answers (output 300 -> 600)", dict(avg_output_tokens=600)),
    ("Traffic spike (peak RPM 30 -> 55)", dict(peak_requests_per_minute=55)),
    ("Higher price model (3x rates)", dict(input_price_per_million=0.90, output_price_per_million=3.60)),
    ("Reduce prompt size (input 1200 -> 800)", dict(avg_input_tokens=800)),
    ("Cache 30% of calls (requests/day 2000 -> 1400)", dict(requests_per_day=1400)),
]
print(f"{'Scenario':<48}{'Tok/day':>10}{'Daily$':>9}{'Month$':>9}{'M+20%':>9}{'RPM':>6}{'TPM':>9}  Checks(RPM/TPM/Day/Mon)  Verdict")
for name, ch in scenarios:
    r = FeatureBudget(**{**base, **ch}).calculate()
    flags = "/".join("P" if r[k] else "R" for k in ("rpm_ok","tpm_ok","daily_budget_ok","monthly_budget_ok"))
    verdict = "WITHIN" if all(r[k] for k in ("rpm_ok","tpm_ok","daily_budget_ok","monthly_budget_ok")) else "REVISE"
    print(f"{name:<48}{r['total_tokens_day']:>10,.0f}{r['daily_cost_usd']:>9.2f}{r['monthly_cost_usd']:>9.2f}{r['monthly_cost_usd']*1.2:>9.2f}{r['peak_rpm_with_margin']:>6.0f}{r['peak_tpm_with_margin']:>9,.0f}  {flags:<24}{verdict}")
