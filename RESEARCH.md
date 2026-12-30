# Three questions in agribusiness equity research

[Guilherme Palhares](https://guilhermepalhares.com/) · [Browse the data catalog](README.md)

**What else could explain the number?** I ask analysts to test a competing explanation before revising an estimate. Here are three ways to answer it using public filings and government data.

Each example runs independently in Python 3 with no packages or downloads. The figures come from the linked historical releases. The repositories below each example let you repeat the analysis for other periods.

## Smithfield Foods

**How can two businesses with nearly identical sales earn such different margins?**

In the quarter ended June 29, 2025, Smithfield reported USD 301 million of operating profit in Packaged Meats and USD 35 million in Fresh Pork. Start with the segment table in [Smithfield’s second-quarter 10-Q, page 10](https://investors.smithfieldfoods.com/sec-filings/sec-filings/content/0000091388-25-000068/smf-20250629.htm). Use the same definition of profit for both businesses.

```python
# USD millions, including sales between segments
for name, sales, operating_profit in [
    ("Packaged Meats", 2079, 301),
    ("Fresh Pork", 2080, 35),
]:
    print(name, f"{operating_profit / sales:.1%}")
```

The operating margins were **14.5% and 1.7%**. A change in hog prices can affect the cost of buying an animal, the value of the cuts sold and the cost of raw materials for packaged meats. Smithfield sourced about 80% of its packaged meats inputs from Fresh Pork. A single market spread misses those transfers.

**What to test next.** Match USDA `cutout` and `hog_carcass_price` on the same reference dates in USD per dressed hundredweight. Average the daily differences over the actual fiscal quarter. Compare changes in that spread with Fresh Pork margins across several quarters. If they diverge, investigate contract pricing, product mix and plant utilization. Eliminate internal sales when reconciling to consolidated revenue.

[USDA hog and pork prices](https://github.com/pedronipalhares/us-pork-market-extractor) · [Smithfield segment results](https://github.com/pedronipalhares/us-smithfield-segments-extractor)

## Brazilian beef

**If beef output grows 15%, how many more cattle went through the plants?**

[IBGE’s preliminary Q4 2025 release, table 1](https://agenciadenoticias.ibge.gov.br/agencia-sala-de-imprensa/2013-agencia-de-noticias/releases/45871-trimestrais-da-pecuaria-abate-de-bovinos-suinos-e-frangos-cresce-no-4-trimestre) reports headcount in thousands and carcass output in tonnes. Compare the same quarter a year apart to reduce seasonal effects.

```python
# Q4 2024, Q4 2025. Tonnes per thousand head equals kg per head.
heads = (9687, 10953)
tonnes = (2532548, 2912600)
kg_per_head = [t / h for t, h in zip(tonnes, heads)]
for name, (before, after) in [
    ("Output", tonnes), ("Headcount", heads), ("Carcass weight", kg_per_head)
]:
    print(name, f"{after / before - 1:+.1%}")
```

Output rose **15.0%**. Processors slaughtered **13.1%** more cattle and average carcass weight rose **1.7%**. The effects multiply. Using output growth alone to estimate headcount would overstate the increase in animals processed.

**What to test next.** Sum kilograms and headcount separately before dividing. For a particular processor, compare the states where it operates with the national trend. The federal inspection series covers a subset of slaughter, so adding it to the broader survey would double count animals. Check the preliminary flag when comparing a newer download with the preliminary release.

[IBGE slaughter and weight](https://github.com/pedronipalhares/br-slaughter-ibge-extractor) · [Federal inspection by state](https://github.com/pedronipalhares/br-sif-slaughter-extractor)

## Mission Produce

**How much of a 50% increase in avocado volume came from underlying demand?**

For the quarter ended October 31, 2026, Mission reported a large increase in pounds sold and a lower average price. Its [fourth-quarter release, Avocado Sales and Sales by Type](https://www.sec.gov/Archives/edgar/data/1802974/000180297426000053/exh991avoq42026earningsrel.htm) also describes the integration of Calavo.

```python
# Fiscal Q4 2025, fiscal Q4 2026
for metric, prior, current in [
    ("Million pounds sold", 181.5, 272.3),
    ("USD per pound", 1.39, 1.35),
    ("Avocado sales in USD millions", 256.9, 366.2),
]:
    print(metric, f"{current / prior - 1:+.1%}")
```

Volume rose **50.0%**, average price fell **2.9%** and reported avocado sales rose **42.5%**. Mission attributed much of the volume increase to Calavo. Those three growth rates alone cannot establish organic demand growth. Multiplying the published volumes and average prices also leaves a difference against reported avocado sales. Keep that difference visible until the definitions reconcile.

**What to test next.** Compare the combined businesses over both periods on the same basis. Then check whether retail volumes grew in the same markets and weeks. If the combined prior-year volume is unavailable, leave the organic growth estimate open. The acquisition changes the comparison even if consumer demand stays flat.

[Mission Produce financials and operating metrics](https://github.com/pedronipalhares/mission-produce-financials-extractor) · [Hass Avocado Board data](https://github.com/pedronipalhares/us-avocado-board-extractor)

---

_Personal educational examples based on public information. They do not represent Santander research or investment recommendations._
