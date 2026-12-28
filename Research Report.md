# Soil Microbial Biomass Carbon Across Biomes and Soil Depth

## Research report

### Research question

How is soil microbial biomass carbon associated with biome type, and how does sampling depth change this relationship?

### How I approached the question

I started by looking at a box plot comparing soil microbial biomass carbon (SMBC) across different biomes. In my dataset, SMBC is labeled in mmol kg⁻¹. The plot showed that the groups were different: tundra generally had the highest values, desert generally had the lowest values, and tropical/subtropical forest was close to the overall average.

I then made three biome choices using a consistent rule:

- I chose the biome with the highest median as the high-SMBC example.
- I chose the biome with the lowest median as the low-SMBC example.
- I chose the remaining biome whose mean was closest to the overall mean as the near-average example.

## 1. What I found in the dataset

| Selection | Biome | Observations | Mean SMBC (mmol kg⁻¹) | Median SMBC (mmol kg⁻¹) |
|---|---|---:|---:|---:|
| Highest box-plot median | Tundra | 21 | 476.71 | 379.20 |
| Closest group mean to overall mean | Tropical/Subtropical Forest | 196 | 54.03 | 27.99 |
| Lowest box-plot median | Desert | 118 | 26.92 | 5.51 |

The overall mean was 56.17 mmol kg⁻¹ across 2,743 cleaned observations. Tundra only had 21 observations, so its mean may be strongly affected by a few unusually large values. I used the median to choose the highest and lowest groups because the median is less affected by outliers. If I selected the lowest group using only the mean, Savanna would technically be the lowest, so it is important to explain the selection rule instead of making the choice seem arbitrary.

When I looked at the depth plots, I noticed that the relationship between SMBC and depth was not exactly the same for every biome. That made me interested in what changes as soil gets deeper. Depth is not just a measurement of distance from the surface. It can also represent changes in roots, litter, carbon, water, oxygen, pH, nutrients, and the physical structure of the soil.

## 2. What SMBC measures

SMBC measures how much carbon is contained in living microorganisms in a soil sample at the time it was collected. It tells me about the size of the microbial population, but it does not directly tell me how fast the microbes are decomposing carbon or how active they are.

This distinction is especially important for tundra. A tundra soil can have a large amount of microbial biomass because organic matter has built up over time. However, cold or frozen conditions can still slow microbial activity. Therefore, high microbial biomass does not automatically mean that the soil is processing carbon quickly. Measurements such as respiration, enzyme activity, or microbial growth rate would be needed to study activity directly.

## 3. Why microbial biomass changes

A simple way to think about microbial biomass is:

**Change in microbial biomass = microbial growth − microbial loss and turnover**

Microbes grow when they can access usable carbon, water, nutrients, and suitable chemical conditions. Their biomass decreases when cells die, become inactive, are consumed, or can no longer access enough resources.

This means that biome type is probably not the direct cause by itself. Instead, each biome represents a different combination of conditions, including:

1. Carbon entering the soil from litter, roots, and root exudates.
2. How quickly carbon decomposes or becomes protected in the soil.
3. Water availability.
4. Temperature.
5. Nitrogen, phosphorus, and other nutrients.
6. Soil chemistry and structure, including pH, clay, oxygen, and pore space.
7. Depth and how all of these conditions change below the surface.

These factors can work against each other. Warm conditions may help microbes grow, but they can also make decomposition and carbon loss happen faster. Rainfall can increase plant growth and carbon inputs, but saturated soil can reduce oxygen. This is why SMBC does not always increase or decrease in a simple way when one environmental variable changes.

## 4. Interpreting the three selected biomes

### Tundra: high SMBC but possibly low activity

Tundra had the highest mean and median SMBC in my selected comparison. One likely explanation is that tundra soils can store a large amount of organic carbon while cold conditions slow the loss of that carbon.

Important reasons include:

- Cold temperatures slow many decomposition processes.
- Frozen or seasonally frozen soil limits the amount of time microbes can be active.
- Peat, organic layers, and permafrost-affected soils can preserve organic matter.
- Mosses, sedges, shrubs, and shallow roots provide carbon inputs.
- Wet areas may have low oxygen, which changes the types of microbial processes that can occur.
- Nutrients may be limited compared with the amount of carbon in the soil.

Global research has found high microbial biomass carbon in high-latitude soils and connected this pattern to higher soil organic matter, greater fungal abundance, and lower nutrient availability [1]. Warming experiments in tundra soils also show that warming can change microbial functions differently at surface and deeper layers [2].

I should still be careful with my tundra conclusion because there were only 21 observations. The pattern makes biological sense, but I should check confidence intervals and see whether a small number of very large values are driving the result.

### Tropical/subtropical forest: high inputs and high turnover

Tropical/subtropical forest was closest to the overall mean in my selection. Tropical forests can have large carbon inputs because they often have high plant productivity, frequent litterfall, many roots, and root exudates. These inputs give microbes material to grow on.

At the same time, warm temperatures can increase decomposition and carbon turnover. Many tropical soils are also old and strongly weathered, so phosphorus can become an important limitation. Seasonal changes in rainfall can also change available carbon, phosphorus, and microbial biomass even when the total amount of soil carbon does not change much [3].

This helps explain why tropical forest was not necessarily the highest group. Carbon may enter the soil quickly, but it may also be processed quickly. The result can be a system with high inputs and high turnover, producing a microbial biomass level near the overall average.

Research supports the importance of plant inputs. In a tropical forest experiment, adding litter increased surface soil carbon, while removing litter decreased it. These changes were connected to microbial biomass, fine roots, dissolved organic carbon, moisture, and nutrients [4]. A larger meta-analysis also found that adding litter or roots generally increased microbial biomass, while removing them decreased it [5].

### Desert: limited by water and carbon inputs

Desert had the lowest median and mean among the three selected groups. The main explanation is that desert soils usually have less water and less plant material entering the soil.

Important factors include:

- Low and irregular rainfall limits microbial hydration and movement.
- Sparse vegetation produces less litter, roots, and root exudates.
- Soil organic carbon and easily usable carbon are often limited.
- High surface temperatures and radiation can create stressful conditions.
- Microbes may become active briefly after rainfall and then become dormant again.

Desert soils still contain microbial life, but the long-term average supply of water and carbon can limit how large the microbial biomass becomes. A long-term water-addition experiment found greater microbial biomass carbon when desert soils received more water, supporting water availability as an important limitation [6].

I also need to remember that “desert” includes many different environments. Hot deserts, cold deserts, shrublands, biological soil crusts, and saline soils may not behave the same way. The time since the last rainfall could be just as important as annual precipitation, but that information is not included in my current dataset.

## 5. Why SMBC usually changes with depth

SMBC usually decreases as soil gets deeper, especially near the surface. A global study of 289 soil profiles found that SMBC decreased approximately exponentially with depth, with the largest changes often occurring in the upper 0–40 cm [7].

The likely chain of events is:

1. Surface soil receives fresh litter and dissolved organic matter.
2. Fine roots and root exudates are usually more common near the surface.
3. Easily usable carbon generally becomes less available with depth.
4. Deeper soil can have different water, oxygen, pH, and nutrient conditions.
5. Some deeper carbon is physically or chemically protected and is harder for microbes to use.

Depth is therefore connected to many other factors. A global depth study found that soil properties, especially clay content and the soil carbon-to-nitrogen ratio, were stronger controls of vertical SMBC patterns than climate or broad ecosystem type [7]. Another global study found that pH helps control how microbial biomass and organic carbon change together down a soil profile [8].

This does not mean that climate is unimportant. It means that when comparing different depths within soil, the local conditions at each depth may explain the pattern better than the biome label alone.

## 6. Which factors seem most important?

Based on my dataset and the research I reviewed, I would rank the factors this way. This is a working interpretation, not proof that the ranking is identical in every ecosystem.

### 1. Soil organic carbon and usable carbon

Carbon is the energy source and building material for microbes. A global study using more than 12,000 observations found that microbial biomass carbon was most closely connected to soil organic carbon [1]. This is probably the strongest direct explanation for why some soils support more microbial biomass than others.

However, total soil organic carbon is not the same as usable carbon. Some carbon is protected inside minerals or soil aggregates. Two soils can contain the same total carbon but support different microbial biomass if the microbes can access different amounts of it.

### 2. Water availability

Microbes need water to carry out metabolism and move through soil pores. A global analysis found that moisture availability explained a large amount of the variation in microbial biomass [9]. Another study found that climate and moisture were especially important for the ratio between microbial carbon and soil organic carbon [10].

My dataset has mean annual precipitation, or MAP, but MAP is only an estimate of the general climate. It does not show how wet the soil was when it was sampled, how long it had been since rain, or whether the soil was saturated. Direct soil moisture measurements would be more useful.

### 3. Depth

Depth changes the supply of litter, roots, and usable carbon. It can also change pH, oxygen, water, nutrients, and carbon protection. I should treat depth as one of the main variables in my analysis and test whether the depth relationship is different for each biome.

### 4. Nutrients and pH

Microbes need nitrogen, phosphorus, and other nutrients to build cells. Phosphorus limitation is especially common in strongly weathered tropical forest soils [11]. My dataset includes total nitrogen and total organic phosphorus, which can help me test these relationships, although total nutrients are not always the same as nutrients immediately available to microbes.

pH also affects enzyme activity, nutrient availability, and the types of microbes that can survive. Its relationship with SMBC may be curved rather than simply increasing or decreasing.

### 5. Temperature

Temperature affects reaction rates, decomposition, plant growth, and the length of the growing season. Its effect on standing microbial biomass is complicated. Warmer conditions can help microbes grow when water and carbon are available, but they can also increase decomposition and carbon loss. Cold conditions can slow activity while allowing carbon to accumulate.

For this reason, temperature may be very important for carbon cycling without producing one simple pattern in the SMBC box plot. A global trend study found that increasing temperature was especially important in northern regions where microbial carbon stocks were decreasing [10].

### 6. Biome and vegetation

Biome and vegetation are useful summary variables because they represent many conditions at once, including plant inputs, climate, seasonality, roots, litter quality, and disturbance. However, biome is not a single cause. If the biome effect becomes smaller after I add soil carbon, depth, pH, nutrients, and climate to the model, that would suggest that those measurable factors explain part of the biome difference.

### 7. Measurement method and study reference

These are not biological causes, but they are important controls. The dataset combines results from different studies that may have used different extraction methods, sampling dates, storage procedures, and calculations. Observations from the same paper may also be more similar to one another than observations from different papers.

I should include measurement method as a control and use `Reference_number` for clustered or mixed-effects modeling. Otherwise, I might accidentally interpret a study-specific difference as an ecological difference.

## 7. What my dataset can and cannot test

The cleaned dataset includes variables for:

- SMBC: `Soil_microbial_biomass_carbon`
- Biome: `Biome`
- Sampling depth: `Depth_midpoint_cm`
- Measurement method: `Method`
- Soil organic carbon: `Soil_organic_carbon`
- Total nitrogen: `Total_nitrogen`
- Total organic phosphorus: `Total_organic_phosphorus`
- pH: `pH`
- Mean annual temperature: `MAT`
- Mean annual precipitation: `MAP`
- Study grouping: `Reference_number`

The dataset does not appear to include direct measurements of soil water content at sampling, clay percentage, root biomass, litter input, dissolved organic carbon, oxygen or redox conditions, microbial species, or time since the last rainfall. I can use published research to discuss these factors, but I should not say that I measured them in my project.

## 8. Recommended next analysis

First, I should keep the descriptive analysis and report the sample size, mean, median, standard deviation, and interquartile range for each biome. The box plot is useful because it shows skewed distributions and outliers that a mean alone would hide.

My first statistical model can be:

`log1p(SMBC) ~ biome * depth + method`

The `biome * depth` part tests whether the biomes differ and whether the relationship between depth and SMBC has a different slope for different biomes. The log transformation is useful because SMBC is strongly right-skewed.

After that, I can compare it with a fuller model:

`log1p(SMBC) ~ biome * depth + Soil_organic_carbon + pH + Total_nitrogen + Total_organic_phosphorus + MAT + MAP + method`

I need to record how many observations are used in each model because missing values may reduce the sample size. If the biome coefficients become smaller after adding soil carbon and nutrients, that would suggest that those variables explain part of the biome pattern.

Because this is a multi-study dataset, I should also use `Reference_number` as a grouping variable or use clustered standard errors. When testing a machine-learning model later, I should split the data by reference number or geographic region instead of randomly splitting individual rows. That would make the test more realistic and reduce information leakage.

## 9. Predictions I can test

These are predictions based on the research, not conclusions that I have already proven:

1. SMBC will generally decrease as depth increases.
2. The depth slope will be different in different biomes.
3. Soil organic carbon will have a positive relationship with SMBC after accounting for biome and depth.
4. MAP will probably be a weaker predictor than direct soil moisture would be.
5. pH, nitrogen, and phosphorus may explain additional variation, especially in tropical/subtropical forests.
6. Tundra may have high surface SMBC but a strong change with depth or thaw conditions.
7. Desert SMBC may be especially sensitive to water availability and the timing of rainfall.

## 10. Limitations

- This is an observational dataset compiled from multiple studies, so it shows associations rather than proving causation.
- The biome groups have different sample sizes. Tundra has only 21 observations in the selected comparison.
- Biome, climate, soil properties, vegetation, geography, and study design may be mixed together in the data.
- MAP and MAT describe broad climate conditions, not the exact conditions when each sample was collected.
- Different measurement methods may contribute to differences in reported SMBC.
- A few very large observations can raise the mean, so I should report the median and full distribution too.
- I should confirm the unit label with Dr. Xu before comparing my numeric values with papers that report mg kg⁻¹ or different units.

### Working conclusion

My data shows a clear association between biome type, soil depth, and SMBC. Tundra had the highest selected-group median, while desert had the lowest. The most likely explanation is not simply that one biome is “better” for microbes. Instead, the differences probably come from the combined effects of carbon supply, carbon storage, water, temperature, nutrients, pH, vegetation, and depth.

The research I reviewed most strongly points to soil organic carbon, water availability, and soil properties as major controls. Temperature and biome still matter, but they influence SMBC through several pathways at the same time. My next step should be to test these possible explanations with models that include the soil variables and account for observations coming from the same study.

## 11. How this can lead to advanced modeling

I should finish the simpler statistical analysis before using more advanced models. A reasonable progression would be:

1. Use regression to understand coefficients, interactions, p-values, and confidence intervals.
2. Use mixed-effects models to account for repeated observations from the same reference or location.
3. Use Random Forest or ExtraTrees to identify nonlinear patterns and rank predictive variables.
4. Compare those results with XGBoost.
5. Use permutation importance or SHAP values to explain the predictions.
6. Consider a neural network only if simpler models do not explain the patterns well.
7. Consider a graph neural network only if I add actual organism or interaction data. The current table has observations and predictor variables, but it does not contain organism nodes and biological connections.

The project can eventually move from asking **“Which biomes have higher SMBC?”** to asking **“Can soil carbon, depth, climate, nutrients, and pH predict SMBC in a new study, and which variables improve that prediction?”** I also need to remember that a machine-learning variable can be important for prediction without being proven to cause the outcome.

## References

1. Xu et al. **Three-dimensional mapping of carbon, nitrogen, and phosphorus in soil microbial biomass and their stoichiometry at the global scale.** Global Change Biology. https://doi.org/10.1111/gcb.16374
2. **Responses of tundra soil microbial communities to half a decade of experimental warming at two critical depths.** https://pmc.ncbi.nlm.nih.gov/articles/PMC6660733/
3. **Intra-annual dynamics of soil and microbial C, N, and P pools in a Central Amazon Terra Firme forest.** https://doi.org/10.1002/jpln.202300107
4. **Experimental litterfall manipulation drives large and rapid changes in soil carbon cycling in a wet tropical forest.** https://doi.org/10.1111/j.1365-2486.2012.02749.x
5. **Changes in plant inputs alter soil carbon and microbial communities in forest ecosystems.** https://doi.org/10.1111/gcb.16107
6. **The responses to long-term water addition of soil bacterial, archaeal, and fungal communities in a desert ecosystem.** https://pmc.ncbi.nlm.nih.gov/articles/PMC8147197/
7. Sun et al. **Soil properties rather than climate and ecosystem type control the vertical variations of soil organic carbon, microbial carbon, and microbial quotient.** https://doi.org/10.1016/j.soilbio.2020.107905
8. **Soil pH drives the relationship between the vertical distribution of soil microbial biomass and soil organic carbon across terrestrial ecosystems.** https://www.sciencedirect.com/science/article/pii/S0341816224000717
9. Serna-Chavez et al. **Global drivers and patterns of microbial abundance in soil.** https://doi.org/10.1111/geb.12070
10. Delgado-Baquerizo et al. **Drivers and trends of global soil microbial carbon over two decades.** https://doi.org/10.1038/s41467-022-31833-z
11. **Nutrient limitation of soil microbial processes in tropical forests.** https://doi.org/10.1002/ecm.1279
