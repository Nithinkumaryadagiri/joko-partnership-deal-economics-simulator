def simulate(scenarios, fixed_cost=4000.0):
    rows = []
    for s in scenarios:
        gross = s["expected_orders"] * s["aov"] * s["commission_rate"]
        cashback = s["expected_orders"] * s["aov"] * s["commission_rate"] * s["cashback_share"]
        margin = round(gross - cashback - fixed_cost, 2)
        per_order = s["aov"] * s["commission_rate"] * (1 - s["cashback_share"])
        breakeven = round(fixed_cost / per_order) if per_order > 0 else None
        rows.append({"scenario": s["name"], "gross_commission": round(gross,2),
                     "cashback_cost": round(cashback,2), "margin": margin,
                     "breakeven_orders": breakeven, "viable": margin > 0})
    return {"scenarios": rows,
            "best": max(rows, key=lambda r: r["margin"])["scenario"] if rows else None,
            "viable_count": sum(r["viable"] for r in rows)}
def demo():
    return simulate([
        {"name":"base","expected_orders":3000,"aov":80,"commission_rate":0.08,"cashback_share":0.5},
        {"name":"generous_cashback","expected_orders":3800,"aov":80,"commission_rate":0.08,"cashback_share":0.7},
        {"name":"premium_brand","expected_orders":2000,"aov":140,"commission_rate":0.10,"cashback_share":0.5}])

if __name__ == '__main__':
    import json
    print(json.dumps(demo(), indent=2))
