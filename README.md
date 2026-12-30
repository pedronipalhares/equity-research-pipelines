# Equity research pipelines

[Guilherme Palhares](https://guilhermepalhares.com/) · [guilherme@guilhermepalhares.com](mailto:guilherme@guilhermepalhares.com)

I built this collection to help equity analysts test the assumptions behind agribusiness, food and beverage forecasts. It indexes **149 Python projects across 11 sectors**. Each project has its own repository with source links, setup instructions, output definitions and tests.

[Browse by sector](#browse-by-sector) · [Search the catalog](#search-the-catalog) · [Run a download](#run-a-download) · [View the CSV](catalog.csv)

## Research in practice

When a company reports higher volumes, I ask what else could explain the increase before raising a demand forecast. These [three worked examples](RESEARCH.md) show how to test an explanation with public data. Each calculation runs in Python without packages or downloads.

| Case | What the numbers show | What to check next |
| --- | --- | --- |
| [Mission Produce](RESEARCH.md#mission-produce) | Avocado volume rose **50.0%** year over year in fiscal Q4 2026. Mission attributed much of the increase to the Calavo acquisition. | Compare the combined businesses in both periods before estimating organic growth. |
| [Brazilian beef](RESEARCH.md#brazilian-beef) | Preliminary Q4 2025 output rose **15.0%** year over year. Processors slaughtered **13.1%** more cattle and average carcass weight rose **1.7%**. | Compare slaughter growth in the states where the processor operates with the national figure. |
| [Smithfield Foods](RESEARCH.md#smithfield-foods) | On nearly identical sales in Q2 2025, Packaged Meats earned a **14.5%** operating margin and Fresh Pork earned **1.7%**. | Compare Fresh Pork margins with the spread between pork and hog prices over the same fiscal quarters. |

## Browse by sector

[Climate and water](#climate-and-water) · [Consumer demand](#consumer-demand) · [Crops and inputs](#crops-and-inputs) · [Energy and biofuels](#energy-and-biofuels) · [Fresh produce](#fresh-produce) · [Livestock and meat](#livestock-and-meat) · [Macro and credit](#macro-and-credit) · [Market indicators](#market-indicators) · [Poultry and eggs](#poultry-and-eggs) · [Seafood](#seafood) · [Trade and logistics](#trade-and-logistics)

## Explore individual datasets

- [How do slaughter volume and carcass weight drive Brazilian meat output?](https://github.com/pedronipalhares/br-slaughter-ibge-extractor)
- [How are Norwegian salmon prices moving relative to volume?](https://github.com/pedronipalhares/no-salmon-export-weekly-extractor)
- [Which municipalities drive Brazilian grain trade?](https://github.com/pedronipalhares/br-trade-exports-imports-city-extractor)
- [How is Mexico’s pork supplier mix changing?](https://github.com/pedronipalhares/mx-pork-imports-comtrade-extractor)
- [How unusual are Pacific temperatures compared with their seasonal baseline?](https://github.com/pedronipalhares/global-oni-monthly-extractor)

## Run a download

This example downloads Brazilian livestock slaughter data from IBGE without an API key. It writes separate CSVs for cattle, poultry and hogs. Use Python 3.11 on macOS or Linux.

```sh
git clone https://github.com/pedronipalhares/br-slaughter-ibge-extractor.git
cd br-slaughter-ibge-extractor
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m unittest -v
python run.py --check
python run.py
ls datasets
```

## Search the catalog

Run these commands in a fresh terminal. The search uses only the Python standard library. It matches all search terms anywhere in a record, regardless of case. The final command finds the IBGE project used in the [Brazilian beef example](RESEARCH.md#brazilian-beef).

```sh
git clone https://github.com/pedronipalhares/equity-research-pipelines.git
cd equity-research-pipelines
python3 -m unittest -v
python3 catalog.py --sectors
python3 catalog.py brazil corn
python3 catalog.py --sector livestock "IBGE livestock slaughter"
```

Each result includes a research application and a repository link. To reproduce a checked version, follow the `verified_commit` link in [catalog.csv](catalog.csv).

## Verification

Every project listed here passed offline tests in an isolated environment and produced populated files during a live run in a fresh workspace. File-only imports and unverified downloads are excluded. Some checks used a limited date range. A passing run does not guarantee full historical coverage or future source availability.

Use Python 3.11 and follow the selected README. Supply your own access credentials where the provider requires them. Run `python run.py --check` to inspect the plan, then `python run.py` to retrieve data. Confirm units, release dates, revisions and period coverage before using the data in a model.

## Climate and water

Project | Provider | Research application
--- | --- | ---
[Argentina · CPC precipitation maps](https://github.com/pedronipalhares/ar-cpc-precipitation-maps-extractor) | www.cpc.ncep.noaa.gov | Compare observed rainfall anomalies with the two forecast weeks over Argentina. Inspect the validity dates on each map before assessing grain supply risk.
[Argentina · Weather grain weighted](https://github.com/pedronipalhares/ar-weather-grain-weighted-extractor) | power.larc.nasa.gov | Compare weather across Argentina’s grain-producing regions using production weights. Check the timing against sowing and grain filling.
[Brazil · Agri company climate](https://github.com/pedronipalhares/br-agri-company-climate-extractor) | power.larc.nasa.gov | Compare weather across listed farm portfolios. Changes in planted area and the mix of locations can move the weighted series even in a normal season.
[Brazil · INMET precipitation forecast](https://github.com/pedronipalhares/br-inmet-precipitation-forecast-extractor) | apiclima.inmet.gov.br, clima.inmet.gov.br | Review forecast precipitation across Brazil. Check the model run and accumulation period printed on each image.
[Brazil · NOAA CPC precipitation maps](https://github.com/pedronipalhares/us-cpc-precipitation-maps-extractor) | www.cpc.ncep.noaa.gov | Use NOAA’s observed and forecast rainfall maps for Brazil to assess agricultural exposure. The US designation refers to the publisher.
[Brazil · ONS power reservoir](https://github.com/pedronipalhares/br-ons-power-reservoir-extractor) | dados.ons.org.br | Track electricity load alongside reservoir conditions. Compare the same subsystem and seasonal window when judging hydrological risk.
[Brazil · River levels grain corridors](https://github.com/pedronipalhares/br-river-levels-grain-corridors-extractor) | telemetriaws1.ana.gov.br, www.sgb.gov.br | Monitor navigation conditions on grain shipping routes. Assess each gauge against its own historical range.
[Brazil · Weather beer hours](https://github.com/pedronipalhares/br-weather-beer-hours-extractor) | power.larc.nasa.gov | Compare temperature and rainfall during likely beer consumption hours. Day-of-week and event weights are assumptions that can be inspected locally.
[Brazil · Weather chicken weighted](https://github.com/pedronipalhares/br-weather-chicken-weighted-extractor) | apisidra.ibge.gov.br, power.larc.nasa.gov | Measure heat exposure in poultry-producing municipalities. Compare anomalies relative to the regional seasonal baseline.
[Global · IOD](https://github.com/pedronipalhares/global-iod-extractor) | sealevel.jpl.nasa.gov | Track the Indian Ocean Dipole alongside rainfall in exposed growing regions. Use a regional weather series to test the relationship.
[Global · IRI ENSO](https://github.com/pedronipalhares/global-iri-enso-extractor) | www.cpc.ncep.noaa.gov | Compare ENSO probabilities across forecast releases while holding the target season fixed. Forecasts for adjacent seasons overlap.
[Global · Monthly Pacific temperature anomalies](https://github.com/pedronipalhares/global-oni-monthly-extractor) | www.cpc.ncep.noaa.gov | Track tropical Pacific temperature anomalies and their rolling averages. Use the monthly and smoothed series for different horizons.
[Global · ONI BOM forecast](https://github.com/pedronipalhares/global-oni-bom-forecast-extractor) | www.bom.gov.au | Compare projected Pacific warming or cooling across forecast horizons. Preserve the issue date for historical forecast evaluation.
[Global · Weekly Pacific temperature anomalies](https://github.com/pedronipalhares/global-oni-weekly-extractor) | www.bom.gov.au | Use weekly Pacific temperature readings to monitor the direction of ENSO between monthly releases. Weekly data are more volatile.
[India · Cane satellite feasibility](https://github.com/pedronipalhares/in-india-cane-satellite-feasibility-extractor) | earth-search.aws.element84.com | Identify which cane regions have sufficient satellite observations for analysis. Coverage checks are a prerequisite for comparing vegetation signals.
[India · Cane satellite features](https://github.com/pedronipalhares/in-india-cane-satellite-features-extractor) | bhuvan-app1.nrsc.gov.in, bhuvan-ras2.nrsc.gov.in | Compare satellite-derived features across cane regions. Review quality flags and observation coverage before interpreting a seasonal anomaly.
[US · Crop drought](https://github.com/pedronipalhares/us-crop-drought-extractor) | agindrought.unl.edu | Compare the share of agricultural production exposed to drought across weeks. Check the severity class and geographic weighting.
[US · Mississippi river levels](https://github.com/pedronipalhares/us-mississippi-river-levels-extractor) | api.waterdata.usgs.gov | Compare US river gauges with prior low-water periods to assess potential barge constraints. Thresholds are site-specific.

## Consumer demand

Project | Provider | Research application
--- | --- | ---
[Argentina · Beer sales](https://github.com/pedronipalhares/ar-beer-sales-extractor) | apis.datos.gob.ar, infra.datos.gob.ar | Where does the Argentine beer volume series end? Keep the historical hectolitres separate from the broader beverage production index used to follow subsequent demand.
[Brazil · Beverage volumes](https://github.com/pedronipalhares/br-beverage-volumes-extractor) | apisidra.ibge.gov.br | Compare physical beverage volumes across categories. Align annual observations with the corresponding company reporting year.
[Brazil · Procon SP retail prices](https://github.com/pedronipalhares/br-procon-sp-retail-prices-extractor) | www.procon.sp.gov.br | Compare retail basket quotations in São Paulo. Normalize package sizes before comparing price changes across items.
[Canada · Beer sales](https://github.com/pedronipalhares/ca-beer-sales-extractor) | www150.statcan.gc.ca | Assess changes in beer demand across Canadian markets. Verify the reporting year and whether each measure is a volume or value.
[US · Fertilizer retail prices AMS](https://github.com/pedronipalhares/us-fertilizer-retail-prices-ams-extractor) | marsapi.ams.usda.gov | Compare fertilizer quotations by nutrient, product and market. Convert to nutrient-equivalent costs before comparing grades.
[US · Produce retail](https://github.com/pedronipalhares/us-produce-retail-extractor) | marsapi.ams.usda.gov | Monitor advertised produce prices and promotional activity. An advertised price does not represent the average realized transaction price.

## Crops and inputs

Project | Provider | Research application
--- | --- | ---
[Brazil · Agri company reported](https://github.com/pedronipalhares/br-agri-company-reported-extractor) | apicatalog.mziq.com, ir.adecoagro.com | Reconcile planted area and reported productivity with each issuer’s crop year. Keep acquired acreage separate from organic yield changes.
[Brazil · Canola prices](https://github.com/pedronipalhares/br-canola-prices-extractor) | www.agrolink.com.br | Track Brazilian canola values against other oilseeds. Match delivery dates and locations when calculating substitution spreads.
[Brazil · Conab historical](https://github.com/pedronipalhares/br-conab-historical-extractor) | portaldeinformacoes.conab.gov.br, www.gov.br | Measure long-run changes in crop area, yield and production. Align agricultural seasons across states before summing.
[Brazil · Conab inputs](https://github.com/pedronipalhares/br-conab-inputs-extractor) | barramento.conab.gov.br, sistemas.conab.gov.br | Compare agricultural input quotations across product specifications and locations. Match package sizes before estimating farm costs.
[Brazil · Conab revisions](https://github.com/pedronipalhares/br-conab-revisions-extractor) | www.gov.br | Measure how crop forecasts change between CONAB releases for the same harvest. Preserve the publication date to avoid look-ahead bias.
[Brazil · GMO events](https://github.com/pedronipalhares/br-gmo-events-extractor) | www.gov.br | Follow the pipeline of genetically modified crop approvals. Regulatory authorization can precede commercial seed adoption by several seasons.
[Brazil · IMEA](https://github.com/pedronipalhares/br-imea-direct-extractor) | api1.imea.com.br, portal.imea.com.br | Follow Mato Grosso agricultural indicators by crop and season. Compare percentage progress at the same stage of the production calendar.
[Brazil · IMEA soy seeds prices](https://github.com/pedronipalhares/br-imea-soy-seeds-prices-direct-extractor) | api1.imea.com.br, portal.imea.com.br | Compare soybean seed quotations by variety and geography. Keep the quoted package and technology specification consistent.
[Global · Feed ingredient prices](https://github.com/pedronipalhares/global-feed-ingredient-prices-extractor) | api.imf.org, estadisticas.bcrp.gob.pe | Compare protein meals, oils and grains as feed inputs. Match currency and physical units before constructing an ingredient basket.
[Ireland · CSO fertilizer prices](https://github.com/pedronipalhares/ie-fertilizer-prices-cso-extractor) | ws.cso.ie | Compare Irish fertilizer prices in euros per tonne by product and nutrient grade. A change in grade can alter the implied cost per unit of nutrient.
[US · Nitrogen balance USGS](https://github.com/pedronipalhares/us-nitrogen-balance-usgs-extractor) | d9-wret.s3.us-west-2.amazonaws.com, pubs.usgs.gov | Reconcile nitrogen supply, trade and apparent use. Check whether values represent product mass or contained nitrogen.
[Yara financial highlights](https://github.com/pedronipalhares/yara-financial-highlights-extractor) | www.yara.com | Compare Yara’s disclosed financial highlights across reporting periods. Reconcile the definition of each measure before calculating growth.

## Energy and biofuels

Project | Provider | Research application
--- | --- | ---
[Brazil · ANP liquid fuel sales](https://github.com/pedronipalhares/br-anp-dinamico-extractor) | www.gov.br | Follow changes in Brazilian fuel-market participation. Reconcile corporate groups and legal entities before aggregating market shares.
[Brazil · Biodiesel](https://github.com/pedronipalhares/br-biodiesel-extractor) | www.gov.br | Compare biodiesel output with installed capacity. A capacity increase may precede an increase in actual production.
[Brazil · Biodiesel prices ANP](https://github.com/pedronipalhares/br-biodiesel-prices-anp-extractor) | www.gov.br | Track regional biodiesel prices and changes in the cost of blending diesel. Compare equivalent delivery periods and regions.
[Brazil · Energy prices](https://github.com/pedronipalhares/br-energy-prices-extractor) | dadosabertos.ccee.org.br, pda-download.ccee.org.br | Compare power prices across dates and submarkets. Match the quoted period to the electricity exposure of the company being modeled.
[Brazil · Ethanol feedstock](https://github.com/pedronipalhares/br-ethanol-feedstock-extractor) | www.gov.br | Measure the contribution of corn and sugarcane to ethanol supply. Their seasonal production profiles differ.
[Brazil · Ethanol inventory](https://github.com/pedronipalhares/br-ethanol-inventory-extractor) | www.gov.br | Compare ethanol inventories across states and against the same point in prior crushing seasons. Stocks are measured at a point in time.
[Brazil · Ethanol prices distributors](https://github.com/pedronipalhares/br-ethanol-prices-distributors-extractor) | www.gov.br | Follow the wholesale leg of ethanol distribution and compare it with pump prices after allowing for repricing delays.
[Brazil · Ethanol prices distributors by state](https://github.com/pedronipalhares/br-ethanol-prices-distributors-by-state-extractor) | www.gov.br | Compare distributor prices across states. Keep state tax regimes and transport distances in view when assessing regional spreads.
[Brazil · Fuel price composition](https://github.com/pedronipalhares/br-fuel-price-composition-extractor) | www.gov.br | Separate the components of Brazilian pump prices to estimate how much of a change comes from refining, taxes or distribution.
[Brazil · Fuel prices pump](https://github.com/pedronipalhares/br-fuel-prices-pump-extractor) | www.gov.br | Compare the retail cost of ethanol and gasoline over time. The ratio is a starting point for estimating flex-fuel demand.
[Brazil · Fuel prices pump by state](https://github.com/pedronipalhares/br-fuel-prices-pump-by-state-extractor) | www.gov.br | Measure state-level pump price parity. A national average may conceal large regional differences in fuel choice.
[Brazil · Fuel production](https://github.com/pedronipalhares/br-fuel-production-extractor) | www.gov.br | Compare fuel output by product and period. Use inventories and trade flows to reconcile production with apparent domestic consumption.
[Brazil · Sugar ethanol production](https://github.com/pedronipalhares/br-sugar-ethanol-production-extractor) | app.powerbi.com, unicadata.com.br | Compare fortnightly crushing volumes with the split between sugar and ethanol. Align the dates with the Centre-South crop year.
[European Union · Electric car sales](https://github.com/pedronipalhares/eu-electric-car-sales-extractor) | alternative-fuels-observatory.ec.europa.eu | Measure changes in the electric share of European registrations. A higher share can coincide with a decline in total vehicle sales.
[India · DFPD sugar production](https://github.com/pedronipalhares/in-dfpd-sugar-production-extractor) | dfpd.gov.in | Reconstruct India’s monthly sugar production as it appeared in successive bulletins. Review coverage and acquisition flags before using a vintage.
[India · Sugarcane yield](https://github.com/pedronipalhares/in-sugarcane-yield-extractor) | bulks-faostat.fao.org | Compare annual cane yields across growing regions. Distinguish yield changes from expansion of planted area.
[Research · Ethanol parity](https://github.com/pedronipalhares/research-ethanol-parity-extractor) | www.gov.br | Estimate state-level ethanol competitiveness at the pump. The fuel-efficiency reference is an assumption that can be varied in the recipe.
[US · EPA RFS RINs](https://github.com/pedronipalhares/us-epa-rfs-rins-extractor) | www.epa.gov | Compare renewable identification number generation by fuel category with compliance requirements. Generation and retirement occur at different times.
[US · Natural gas regional prices](https://github.com/pedronipalhares/us-natgas-regional-prices-extractor) | api.economicdata.alberta.ca, api.eia.gov | Track regional natural gas prices against Henry Hub. Compare like delivery dates and distinguish spot prices from futures.

## Fresh produce

Project | Provider | Research application
--- | --- | ---
[California · Avocado market](https://github.com/pedronipalhares/ca-avocado-market-extractor) | docs.google.com | Compare California avocado arrivals, shipments and prices by size and grade. Reported subtotals can overlap with origin-level observations.
[Global · Avocado destination trade](https://github.com/pedronipalhares/global-avocado-destination-trade-extractor) | comtradeapi.un.org | Compare avocado import growth across destinations. Avoid counting re-exports twice when estimating final consumption.
[Global · Avocado trade](https://github.com/pedronipalhares/global-avocado-trade-extractor) | comtradeapi.un.org, ec.europa.eu | Reconcile avocado trade flows across reporting markets. Mirror statistics can differ because of shipping lags and valuation conventions.
[Global · Avocado weather](https://github.com/pedronipalhares/global-avocado-weather-extractor) | api.open-meteo.com, power.larc.nasa.gov | Map temperature and precipitation anomalies to avocado-producing regions. Compare each origin at the appropriate stage of its harvest cycle.
[Global · Produce FX](https://github.com/pedronipalhares/global-produce-fx-extractor) | estadisticas.bcrp.gob.pe, markets.newyorkfed.org | Convert produce costs across currencies and compare financing conditions with SOFR. Check the quotation direction before applying an exchange rate.
[Global · Produce company events](https://github.com/pedronipalhares/global-produce-company-events-extractor) | data.sec.gov | Align peer disclosures and operating events with reported financial periods. Keep the announcement date distinct from the period covered.
[Global · Produce events](https://github.com/pedronipalhares/global-produce-events-extractor) | api.fda.gov, data.bts.gov | Build a timeline of supply disruptions and recalls. A reported event does not establish the volume of produce affected.
[Mexico · Avocado production](https://github.com/pedronipalhares/mx-avocado-production-extractor) | nube.agricultura.gob.mx | Compare Mexican production across growing regions. Use harvested area and yields to explain changes in fruit availability.
[Mexico · Avocado wholesale](https://github.com/pedronipalhares/mx-avocado-wholesale-extractor) | www.economia-sniim.gob.mx | Compare avocado prices across Mexican wholesale markets on equivalent pack and variety definitions.
[Mission Produce financials](https://github.com/pedronipalhares/mission-produce-financials-extractor) | data.sec.gov, investors.missionproduce.com | Reconcile Mission Produce’s fiscal periods, segment performance and operating metrics. Separate quarterly values from cumulative disclosures.
[Peru · Produce production](https://github.com/pedronipalhares/pe-produce-production-extractor) | www.gob.pe | Follow Peru’s monthly crop supply by product and location. Compare the same part of the harvest season across years.
[US · Avocado FOB import prices](https://github.com/pedronipalhares/us-avocado-fob-import-prices-extractor) | api.census.gov, api.fas.usda.gov | Reconcile shipping-point quotations and reported import values. Keep freight, pack size and the timing of customs entry in view.
[US · Avocado board](https://github.com/pedronipalhares/us-avocado-board-extractor) | hassavocadoboard.com | Compare avocado retail measures with prior-year periods. Use the same elapsed weeks for year-to-date comparisons.
[US · Avocado wholesale](https://github.com/pedronipalhares/us-avocado-wholesale-extractor) | marsapi.ams.usda.gov | Compare terminal-market avocado prices across origins, grades and pack sizes. Match specifications before interpreting regional differences.
[US · Produce movement](https://github.com/pedronipalhares/us-produce-movement-extractor) | marsapi.ams.usda.gov | Track produce crossings and shipments by origin. Compare the same commodity and reporting window to avoid counting the same fruit twice.
[US · Produce prices](https://github.com/pedronipalhares/us-produce-prices-extractor) | marsapi.ams.usda.gov | Compare shipping-point quotations by commodity, origin, grade and pack. Normalize package size before calculating price changes.
[US · Produce trade](https://github.com/pedronipalhares/us-produce-trade-extractor) | api.census.gov, www.census.gov | Reconcile monthly produce imports with the customs release calendar. A missing month may still be awaiting publication.
[US · Produce trucking](https://github.com/pedronipalhares/us-produce-trucking-extractor) | marsapi.ams.usda.gov | Compare weekly refrigerated trucking rates on consistent lanes. Route distance and equipment availability influence the quoted price.

## Livestock and meat

Project | Provider | Research application
--- | --- | ---
[Argentina · Cattle and beef indicators](https://github.com/pedronipalhares/ar-food-extractor) | www.magyp.gob.ar | Reconcile Argentina’s cattle slaughter, carcass weights and beef output. Use the female slaughter share as a separate signal of herd liquidation.
[Argentina · Cattle price MAGYP](https://github.com/pedronipalhares/ar-cattle-price-magyp-extractor) | www.magyp.gob.ar | Track cattle procurement costs in Argentina. Compare equivalent livestock categories and keep peso and dollar series separate.
[Australia · Beef exports DAFF](https://github.com/pedronipalhares/au-beef-exports-daff-extractor) | www.agriculture.gov.au | Use Australian agricultural department shipment reports to follow changes in export destinations and volumes.
[Brazil · Cattle inventory](https://github.com/pedronipalhares/br-herd-extractor) | apisidra.ibge.gov.br | Track the Brazilian cattle inventory over time. Compare inventory changes with slaughter rates to assess the herd cycle.
[Brazil · IBGE livestock slaughter](https://github.com/pedronipalhares/br-slaughter-ibge-extractor) | apisidra.ibge.gov.br | Reconcile slaughter counts and meat production by species. Average carcass weight helps explain differences in their growth rates.
[Brazil · SIF export habilitations](https://github.com/pedronipalhares/br-sif-export-habilitations-extractor) | dados.agricultura.gov.br, dados.gov.br | Track export eligibility by establishment and destination. Approval establishes market access but does not establish shipment volume.
[Brazil · SIF slaughter](https://github.com/pedronipalhares/br-sif-slaughter-extractor) | dados.agricultura.gov.br | Track federally inspected slaughter and compare it with broader survey totals. Coverage differs across inspection regimes.
[Canada · Protein AAFC](https://github.com/pedronipalhares/ca-protein-aafc-extractor) | od-do.agr.gc.ca | Track Canadian livestock slaughter and meat indicators from Agriculture and Agri-Food Canada. Match the weekly reference period across species.
[Canada · Protein StatCan](https://github.com/pedronipalhares/ca-protein-statcan-extractor) | www150.statcan.gc.ca | Compare Canadian meat supply and consumption by species. Keep annual availability and higher-frequency production on distinct time axes.
[Canada · Protein exports Comtrade](https://github.com/pedronipalhares/ca-protein-exports-comtrade-extractor) | comtradeapi.un.org | Compare Canadian protein exports by destination and customs category. Check net mass and value coverage before calculating unit values.
[Colombia · Cattle slaughter](https://github.com/pedronipalhares/col-cattle-slaughter-extractor) | www.dane.gov.co | Follow Colombian slaughter volumes through the cattle cycle. Match reporting coverage before comparing against formal processor volumes.
[European Union · Protein](https://github.com/pedronipalhares/eu-protein-extractor) | api.tech.ec.europa.eu | Compare European protein prices by species and market. Harmonize carcass grades and units before building cross-country spreads.
[Global · WOAH outbreaks](https://github.com/pedronipalhares/global-woah-outbreaks-extractor) | wahis.woah.org | Track reported animal disease events by place and species. Reporting dates can lag actual onset and surveillance intensity varies.
[Mexico · Pork imports Comtrade](https://github.com/pedronipalhares/mx-pork-imports-comtrade-extractor) | comtradeapi.un.org | Compare Mexican pork imports across origins. Separate changes in shipment volumes from changes in customs value per kilogram.
[Paraguay · Beef exports](https://github.com/pedronipalhares/py-beef-exports-extractor) | comtradeapi.un.org | Track Paraguay’s beef exports by destination and compare implied values per unit with other South American suppliers.
[Paraguay · Cattle prices valorcarne](https://github.com/pedronipalhares/py-cattle-prices-valorcarne-extractor) | www.valorcarne.com.ar | Cross-check Paraguayan cattle quotations from Valor Carne against local market reports. Confirm whether prices refer to live or carcass weight.
[US · AMS Mexico feeder cattle](https://github.com/pedronipalhares/us-ams-mexico-feeder-cattle-extractor) | marsapi.ams.usda.gov | Track feeder cattle movements from Mexico into the US. Compare the same reporting week and distinguish observed flows from missing reports.
[US · BLS slaughter stats](https://github.com/pedronipalhares/us-bls-slaughter-stats-extractor) | api.bls.gov | Compare meat processing employment and labor indicators with slaughter volumes. Industry classifications affect the payroll coverage.
[US · Beef grading volume](https://github.com/pedronipalhares/us-beef-grading-volume-extractor) | mymarketnews.ams.usda.gov | Follow the number of cattle graded by quality category and compare the grade mix with total inspected slaughter.
[US · Calf cattle cycle](https://github.com/pedronipalhares/us-calf-cattle-cycle-extractor) | marsapi.ams.usda.gov, mpr.datamart.ams.usda.gov | Follow calf auction activity alongside cattle procurement indicators. Align auction weeks with subsequent stages in the production cycle.
[US · Cattle slaughter daily actual](https://github.com/pedronipalhares/us-cattle-slaughter-daily-actual-extractor) | marsapi.ams.usda.gov | Use actual daily slaughter to check preliminary estimates. Compare equivalent weekdays and allow for holiday closures.
[US · Census beef imports](https://github.com/pedronipalhares/us-census-beef-imports-extractor) | api.census.gov | Compare imported beef volumes and customs values by origin. Different cuts and product forms can shift average unit values.
[US · Meat retail](https://github.com/pedronipalhares/us-meat-retail-extractor) | api.bls.gov, www.agmanager.info | Compare retail meat price levels with demand indices. The latter also reflect quantities and real prices and carry their own base period.
[US · Pork feed returns](https://github.com/pedronipalhares/us-pork-feed-returns-extractor) | estimatedreturns.econ.iastate.edu | Compare modeled hog returns with feed costs. Review ration, weight and timing assumptions before interpreting changes in profitability.
[US · Pork market](https://github.com/pedronipalhares/us-pork-market-extractor) | marsapi.ams.usda.gov, mpr.datamart.ams.usda.gov | Compare live hog procurement costs and pork market prices. Match the cutout and carcass definitions before estimating processor spreads.
[US · USDA AMS report 2829](https://github.com/pedronipalhares/us-ams-report-extractor) | marsapi.ams.usda.gov | Retrieve USDA AMS report 2829 and inspect the individual market fields before aggregating price and volume observations.
[Uruguay · Beef exports](https://github.com/pedronipalhares/uy-beef-exports-extractor) | www.inac.uy | Track Uruguay’s cattle and beef export flows by product. Keep livestock head counts separate from meat shipment weights.
[Uruguay · Cattle cost](https://github.com/pedronipalhares/uy-cattle-cost-extractor) | www.inac.uy | Compare Uruguay’s cattle costs with beef export values. Match currency, weight basis and procurement timing.
[Uruguay · Cattle slaughter](https://github.com/pedronipalhares/uy-cattle-slaughter-extractor) | www.inac.uy | Monitor Uruguayan processing activity by livestock category. Check the share of females alongside total slaughter.

## Macro and credit

Project | Provider | Research application
--- | --- | ---
[Brazil · Average wages](https://github.com/pedronipalhares/br-average-wages-extractor) | apisidra.ibge.gov.br | Compare average earnings with food inflation to assess household purchasing power. Check the wage definition before deflating.
[Brazil · BB agro credit](https://github.com/pedronipalhares/br-bb-agro-credit-extractor) | ri.bb.com.br | Break down Banco do Brasil’s agricultural lending by use of funds. A change in the mix of borrowers can affect credit quality.
[Brazil · BCB macro](https://github.com/pedronipalhares/br-bcb-macro-extractor) | api.bcb.gov.br | Align Banco Central do Brasil exchange rates, interest rates and monetary series with fiscal periods. Distinguish daily observations from monthly averages.
[Brazil · CAGED employment](https://github.com/pedronipalhares/br-caged-employment-extractor) | ftp.mtps.gov.br | Measure hiring and departures in selected industries. Net job creation and the stock of employees answer different questions.
[Brazil · CPR](https://github.com/pedronipalhares/br-cpr-extractor) | www.gov.br | Compare the number and value of rural product notes with average ticket size. Separate new issuance from outstanding financing.
[Brazil · Focus annual expectations](https://github.com/pedronipalhares/br-focus-annual-expectations-extractor) | olinda.bcb.gov.br | Measure revisions in Focus survey forecasts for a fixed target year. Avoid joining different horizons into one apparent forecast change.
[Brazil · IPCA](https://github.com/pedronipalhares/br-ipca-extractor) | apisidra.ibge.gov.br | Decompose Brazilian consumer inflation by item and region. Match the price index horizon with the period used in company pricing disclosures.
[Brazil · IPCA15](https://github.com/pedronipalhares/br-ipca15-extractor) | apisidra.ibge.gov.br | Use the mid-month IPCA-15 release to assess near-term price pressure. Its collection window differs from the full-month IPCA.
[Brazil · Industrial production](https://github.com/pedronipalhares/br-industrial-production-extractor) | apisidra.ibge.gov.br | Compare activity across industrial categories. Check the base period and seasonal adjustment before computing growth rates.
[Brazil · Industrial production by state](https://github.com/pedronipalhares/br-industrial-production-by-state-extractor) | apisidra.ibge.gov.br | Compare regional production trends for businesses with different plant footprints. Index levels cannot be added across states.
[Brazil · Rural credit BCB](https://github.com/pedronipalhares/br-rural-credit-bcb-extractor) | api.bcb.gov.br | Compare rural credit flows and delinquency by borrower and funding category. Match overdue balances with the relevant loan book.
[Brazil · Stock trading](https://github.com/pedronipalhares/br-stock-trading-extractor) | dados.cvm.gov.br | Review disclosed securities trading by issuer and period. Separate purchases from sales before computing net activity.
[US · Consumer prices](https://github.com/pedronipalhares/us-consumer-prices-extractor) | api.bls.gov | Track consumer prices by food category. Compare matched products before drawing conclusions about retail pass-through.
[US · Hourly earnings](https://github.com/pedronipalhares/us-hourly-earnings-extractor) | api.bls.gov | Measure wage pressure by industry and compare it with output per worker. Separate hourly pay from changes in hours worked.
[US · Produce labor](https://github.com/pedronipalhares/us-produce-labor-extractor) | api.bls.gov | Compare agricultural and distribution labor indicators with harvest timing. Wage rates and employment counts measure different cost drivers.

## Market indicators

Project | Provider | Research application
--- | --- | ---
[US · Smithfield segments](https://github.com/pedronipalhares/us-smithfield-segments-extractor) | investors.smithfieldfoods.com | Compare Smithfield segment revenue and earnings across fiscal periods. Check segment definitions and intercompany eliminations.

## Poultry and eggs

Project | Provider | Research application
--- | --- | ---
[Brazil · Egg production and layers](https://github.com/pedronipalhares/br-eggs-extractor) | apisidra.ibge.gov.br | Compare egg output with the size of laying flocks. Use eggs per layer to separate productivity from flock expansion.
[Brazil · IMA GTA poultry](https://github.com/pedronipalhares/br-ima-gta-poultry-extractor) | www.ima.mg.gov.br | Track poultry movements from animal transit records. Separate destination and purpose before comparing the totals with slaughter.
[Brazil · Poultry reproduction facilities](https://github.com/pedronipalhares/br-poultry-reproduction-facilities-extractor) | dados.agricultura.gov.br | Map breeding infrastructure to potential poultry supply. Facility counts alone cannot establish operating capacity.
[Brazil · Pullet placements](https://github.com/pedronipalhares/br-pullet-placements-extractor) | www.ovoonline.com.br | Track additions to Brazil’s future laying flock. Allow for the rearing period before comparing placements with egg production.
[Brazil · Slaughter chicken by state](https://github.com/pedronipalhares/br-slaughter-chicken-by-state-extractor) | apisidra.ibge.gov.br | Compare poultry processing activity across producing states and relate changes to the footprint of individual processors.
[Mexico · Chicken prices](https://github.com/pedronipalhares/mx-chicken-prices-extractor) | www.economia-sniim.gob.mx | Follow Mexican chicken prices by cut. Changes in the mix of products can distort a simple average across quotations.
[Saudi Arabia · Chicken imports Comtrade](https://github.com/pedronipalhares/sa-chicken-imports-comtrade-extractor) | comtradeapi.un.org | Compare Saudi poultry imports by origin. Separate changes in supplier mix from changes in overall import demand.
[US · AMS chicken weekly](https://github.com/pedronipalhares/us-ams-chicken-weekly-extractor) | marsapi.ams.usda.gov | Follow weekly wholesale chicken quotations. Check the market specification before linking the composite price to processor realizations.
[US · Chicken slaughter](https://github.com/pedronipalhares/us-chicken-slaughter-extractor) | mymarketnews.ams.usda.gov, www.ams.usda.gov | Build slaughter history from USDA poultry reports. Check the report date and aggregation window before combining observations.
[US · Chicken slaughter daily](https://github.com/pedronipalhares/us-chicken-slaughter-daily-extractor) | marsapi.ams.usda.gov | Track daily chicken processing pace and compare cumulative activity over equivalent operating weeks.

## Seafood

Project | Provider | Research application
--- | --- | ---
[Canada · Salmon production](https://github.com/pedronipalhares/ca-salmon-production-extractor) | www150.statcan.gc.ca | Track Canadian salmon output over time. Assess provincial changes separately before interpreting the national trend.
[Chile · Salmon exports Comtrade](https://github.com/pedronipalhares/cl-salmon-exports-comtrade-extractor) | comtradeapi.un.org | Compare Chilean salmon exports by destination and product form. A shift between whole fish and fillets changes average export values.
[Global · Salmon market](https://github.com/pedronipalhares/global-salmon-market-extractor) | mowi.com | Reconcile quarterly salmon supply and demand across markets. Use a consistent product-weight conversion when comparing origins.
[Iceland · Salmon aquaculture](https://github.com/pedronipalhares/is-salmon-aquaculture-extractor) | px.hagstofa.is | Compare Icelandic aquaculture production with other salmon origins. Check species coverage and the weight basis before aggregation.
[Norway · Salmon biomass Fiskeridir](https://github.com/pedronipalhares/no-salmon-biomass-fiskeridir-extractor) | register.fiskeridir.no | Use regional standing biomass to assess future Norwegian salmon supply. Compare the stock with later harvest flows.
[Norway · Salmon costs](https://github.com/pedronipalhares/no-salmon-costs-extractor) | www.fiskeridir.no | Compare annual production cost components across Norwegian salmon farming periods. Check the weight basis before estimating margins.
[Norway · Weekly salmon exports](https://github.com/pedronipalhares/no-salmon-export-weekly-extractor) | data.ssb.no | Compare Norwegian salmon shipment volume with export prices by week. Review holiday effects before interpreting a short-term volume decline.
[Peru · Anchovy landings](https://github.com/pedronipalhares/pe-anchovy-landings-extractor) | estadisticas.bcrp.gob.pe | Track Peruvian anchovy catch against the fishing season. Landings are an upstream signal for fishmeal supply.
[Peru · Fish prices](https://github.com/pedronipalhares/pe-fish-prices-extractor) | estadisticas.bcrp.gob.pe | Compare monthly fish prices in Peru by species and presentation. Product size and market location can move the observed spread.
[UK · Scotland salmon production](https://github.com/pedronipalhares/uk-scotland-salmon-production-extractor) | www.gov.scot | Track Scottish farmed salmon output on a consistent annual basis and compare the resulting supply with other North Atlantic origins.

## Trade and logistics

Project | Provider | Research application
--- | --- | ---
[Argentina · Trade Comtrade](https://github.com/pedronipalhares/ar-trade-comtrade-extractor) | comtradeapi.un.org | Break Argentine exports down by market and product. Compare the same customs definitions across periods to isolate destination mix.
[Brazil · Freight prices](https://github.com/pedronipalhares/br-freight-prices-extractor) | portaldeinformacoes.conab.gov.br | Compare freight costs on like-for-like origin and destination routes. Deduct freight from export parity only after matching the unit per tonne.
[Brazil · Imports and exports by product](https://github.com/pedronipalhares/br-trade-exports-imports-extractor) | balanca.mdic.gov.br | Reconcile Brazilian customs values and net weights by NCM grouping. Unit values can change because of product mix as well as price.
[Brazil · Municipal trade flows](https://github.com/pedronipalhares/br-trade-exports-imports-city-extractor) | balanca.mdic.gov.br | Study where trade is registered by municipality and HS heading. The registration location can differ from the production site.
[China · GACC trade](https://github.com/pedronipalhares/cn-gacc-trade-extractor) | english.customs.gov.cn | Compare Chinese import quantities with their reported customs values. The country and commodity tables use different levels of aggregation.
[Global · Baltic dry](https://github.com/pedronipalhares/global-baltic-dry-extractor) | api.investing.com, www.investing.com | Follow dry bulk shipping conditions as context for grain and fertilizer freight. The composite index cannot price a specific route.
[Global · Container freight](https://github.com/pedronipalhares/global-container-freight-extractor) | www.drewry.co.uk | Compare weekly container rates with the timing of shipping contracts. Spot prices may reach a company’s freight bill with a lag.
[Research · Export netbacks](https://github.com/pedronipalhares/research-export-netbacks-extractor) | api.bcb.gov.br, balanca.mdic.gov.br | Estimate grain export value after inland freight. Align customs weights, monthly exchange rates and routes to the relevant port.
[US · FAS export sales](https://github.com/pedronipalhares/us-fas-export-sales-extractor) | api.fas.usda.gov | Separate outstanding US export commitments from physical shipments. Keep the applicable marketing year for each commodity.
[US · GATS trade monthly](https://github.com/pedronipalhares/us-gats-trade-monthly-extractor) | api.census.gov, api.fas.usda.gov | Analyze US agricultural trade by product and partner. Retain the commodity-code vintage when comparing long histories.
[US · Trade release calendar](https://github.com/pedronipalhares/us-trade-release-calendar-extractor) | www.census.gov | Identify the latest published US trade month before refreshing a trade model. Distinguish the release date from the month of activity.

---

[Guilherme Palhares](https://github.com/pedronipalhares) · Equity research and data engineering
