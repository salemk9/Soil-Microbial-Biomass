# Biome Comparison and SMBC Research Notes

## Research question

How is soil microbial biomass carbon associated with biome type, and does sampling depth modify this association?

## Selected biomes

The box plot's center line represents the median, so the highest and lowest biomes were selected using median SMBC. The biome closest to the overall average was selected by comparing each biome's mean with the overall dataset mean.

| Selection | Biome | Observations | Mean SMBC (mmol kg-1) | Median SMBC (mmol kg-1) |
|---|---|---:|---:|---:|
| Highest box-plot median | Tundra | 21 | 476.71 | 379.20 |
| Closest to overall mean | Tropical/Subtropical Forest | 196 | 54.03 | 27.99 |
| Lowest box-plot median | Desert | 118 | 26.92 | 5.51 |

The overall mean SMBC was 56.17 mmol kg-1, based on 2,743 cleaned observations. Tundra has only 21 observations, so its mean may be sensitive to unusually large values. If all groups were selected by mean alone, Savanna would technically have the lowest mean, but Desert has the lowest box-plot median.

## Tundra

Tundra had the highest mean and median SMBC. Cold conditions can slow decomposition and allow organic matter to accumulate in surface organic layers, peat, and permafrost-related soils. This creates a large carbon reservoir that can support a large microbial biomass even when microbial activity is limited by low temperature or frozen conditions.

High biomass does not necessarily mean high activity. Biomass measures the size of the microbial pool, while respiration or growth rate measures activity. Tundra microbial communities are also affected by vegetation, roots, mosses, shrubs, pH, moisture, and seasonal thaw depth.

## Tropical/Subtropical Forest

Tropical/subtropical forest was closest to the overall mean. Tropical forests receive substantial carbon inputs through litter, roots, and root exudates. However, warm conditions can accelerate decomposition, and highly weathered tropical soils may have nutrient or phosphorus limitations. Moisture and seasonal litter inputs can also cause microbial biomass to vary across sampling dates and depths.

## Desert

Desert had the lowest median and mean SMBC. Low rainfall, low plant productivity, limited litter and root inputs, and low soil organic-carbon availability can restrict microbial growth. Desert microbes may become active after rainfall or fog, but short-lived activity pulses do not necessarily create a large average standing biomass.

## Why SMBC changes with depth

SMBC commonly declines with depth because surface soil receives more plant litter, fine roots, root exudates, and fresh organic substrates. Deeper soil usually contains less easily available carbon and lower microbial biomass. Soil depth also changes moisture, oxygen, pH, nutrient supply, and physical protection of organic matter.

Global depth syntheses report that SMBC decreases exponentially with depth, especially in the upper 0–40 cm. Soil properties such as organic carbon, clay content, and C/N ratio can be stronger controls of vertical SMBC patterns than climate or ecosystem type.

## Most important factors to investigate

1. **Soil organic carbon:** provides the substrate and energy base for microbial biomass.
2. **Water availability:** MAP is an imperfect proxy, but moisture controls whether microbes can grow and use carbon.
3. **Temperature:** MAT affects decomposition, microbial activity, and carbon persistence.
4. **Soil pH and nutrients:** pH, total nitrogen, and phosphorus affect microbial communities and resource limitation.
5. **Vegetation and roots/litter:** vegetation affects the amount and quality of carbon entering soil.
6. **Sampling depth:** changes substrate availability, moisture, pH, oxygen, and carbon protection.
7. **Measurement method and study reference:** technical sources of variation that should be controlled or modeled.

The current dataset does not appear to contain a direct clay-content variable, so clay-related mechanisms cannot be tested directly without adding another data source.

## Important limitations

- The dataset combines observations from many published studies.
- The selected groups have unequal sample sizes.
- Tundra has only 21 observations.
- The depth graphs are zoomed to 0–20 cm; deeper observations are not visible in them.
- Measurement methods and sampling dates may differ among studies.
- The analysis shows associations, not definitive causal effects.
- Biome, climate, vegetation, soil properties, and geography may be confounded.

## Future modeling roadmap

1. Finish the biome-by-depth regression and examine coefficients, confidence intervals, p-values, and residuals.
2. Use a mixed-effects model with `Reference_number` as a random effect so observations from the same publication are not treated as completely independent.
3. Use Random Forest or ExtraTrees to model nonlinear relationships and rank predictors.
4. Use **XGBoost**—possibly the “exgepost” method mentioned—to compare a stronger tree-based model.
5. Use permutation importance or SHAP to explain predictions. Predictive importance is not automatically causal importance.
6. Consider a neural network only after simpler models are validated; it may be unnecessary for this dataset size and is harder to interpret.
7. Use a graph neural network only if organism or microbial-interaction data become available. The current aggregate SMBC data does not contain nodes and edges.
8. Use organism-level machine learning only if individual taxa, genes, or functional groups are added.

Advanced models should use grouped validation by `Reference_number` or geographic region to reduce information leakage between training and testing data.

## References

- Xu et al., global mapping of soil microbial biomass C, N, and P: https://onlinelibrary.wiley.com/doi/10.1111/gcb.16374
- Sun et al., vertical distributions and controls of soil microbial biomass: https://www.sciencedirect.com/science/article/pii/S0038071720302029
- Delgado-Baquerizo et al., global drivers of soil microbial carbon: https://www.nature.com/articles/s41467-022-31833-z
- Sun et al., global vertical distribution dataset: https://pmc.ncbi.nlm.nih.gov/articles/PMC7452705/
- Jones et al., moisture activation in Atacama Desert soils: https://doi.org/10.1016/j.soilbio.2017.10.026
- Koranda et al., plant functional types and microbial processes in tundra: https://pmc.ncbi.nlm.nih.gov/articles/PMC10435393
- Central Amazon tropical forest microbial C dynamics: https://onlinelibrary.wiley.com/doi/10.1002/jpln.202300107
