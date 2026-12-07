# Smart Farming Assistant (Generative AI FA2)

A Streamlit web app that gives farmers region-specific advice using the Gemini API. Built for CRS Artificial Intelligence, Generative A.I, Formative Assessment 2 (AgroNova pilot in India, Ghana and Canada).

**Live app:** https://smart-farming-gunveer.streamlit.app

## What it does
- Farmer enters country, region, crop, crop stage, month, topic and preferences.
- The app sends a structured prompt to Gemini and asks for JSON.
- The answer is shown as a short summary, numbered suggestions, a one-line reason ("Why") for each, and a local-check warning.
- Sidebar lets the user change temperature, answer length and language. A usage monitor counts questions and response time.
- A 5-point feedback checklist after every answer saves a score and draws a chart.

## Files
- `app.py` Streamlit app
- `requirements.txt` streamlit, google-generativeai, requests, pandas, matplotlib
- `validation_results.json` raw outputs of the 6 test prompts

## Note on the model
The brief names Gemini 1.5. Google has retired it, so the app uses `gemini-3.5-flash` through the same `google-generativeai` library.

## Step 4: Formatted outputs (5+ prompts)

### Prompt 1: What to grow - Rajasthan, India
Input: crop Not decided, stage Planning, month August, preferences Low water use

> In August, you can plant short-duration crops like millets and pulses that need very little water. These crops fit Rajasthan's climate well and mature quickly.

1. **Pearl Millet (Bajra)**
   - Plant short-duration Bajra varieties in early August.
   - Why: It handles heat very well and requires very little water to grow.
2. **Cluster Bean (Guar)**
   - Sow Guar seeds directly in light or sandy soil.
   - Why: It tolerates long dry spells and improves soil health for future crops.
3. **Moth Bean**
   - Plant Moth Bean seeds as a durable dryland crop.
   - Why: It survives extreme drought and hot weather better than most crops.
4. **Mung Bean (Green Gram)**
   - Choose fast-growing Mung Bean varieties for sowing this month.
   - Why: It matures in about 60 to 70 days using minimal irrigation.
5. **Sesame (Til)**
   - Sow Sesame in fields that do not hold standing water.
   - Why: It needs very low water and yields valuable oilseeds.

Check locally: Please check with your local agriculture officer or Krishi Vigyan Kendra to pick the best seed varieties for your exact district.

### Prompt 2: Pest and disease control - Ashanti Region, Ghana
Input: crop Maize, stage Growing, month June, preferences Low cost

> During the rainy season in June, young maize in the Ashanti Region is at high risk from pests like Fall Armyworm. You can protect your crop using simple, low-cost methods like wood ash, neem spray, and regular farm cleaning.

1. **Drop wood ash into plant centers**
   - Put a small pinch of dry wood ash or clean sand directly into the funnel of each maize plant.
   - Why: This suffocates Fall Armyworm caterpillars hiding inside the leaves without costing any money.
2. **Spray natural neem leaf water**
   - Crush fresh neem leaves, soak them in water overnight, strain the liquid, and spray it on affected leaves.
   - Why: Neem tastes bitter to pests and stops caterpillars from eating your growing maize.
3. **Handpick and destroy caterpillars**
   - Walk through your farm in the early morning to find and crush visible worms on the leaves.
   - Why: Removing pests by hand early in the season stops them from multiplying and causing major damage.
4. **Clear weeds around the maize**
   - Weed your farm regularly during this wet month to keep the ground around your crop clean.
   - Why: Weeds hide harmful bugs and hold extra wetness that causes leaf diseases.
5. **Remove yellow or sickly plants**
   - Pull up plants that show severe yellow streaks or heavy rotting and bury them far from your field.
   - Why: Removing sick plants prevents crop diseases from spreading to your healthy growing maize.

Check locally: Consult your local Ministry of Food and Agriculture (MoFA) extension officer in your district for advice before buying any chemical pesticides.

### Prompt 3: Soil and fertiliser - Saskatchewan, Canada
Input: crop Wheat, stage Sowing, month May, preferences none

> May is the main planting month for spring wheat in Saskatchewan, making correct fertilizer placement at sowing vital. Providing balanced nutrients early helps wheat seedlings thrive in cool spring soils.

1. **Test your soil first**
   - Collect soil samples from your field to check current nutrient levels before applying fertilizer.
   - Why: This prevents spending money on extra fertilizer that your soil already has.
2. **Apply starter phosphorus near the seed**
   - Place a small, safe amount of phosphate fertilizer right in or near the seed row.
   - Why: Cool Prairie soils in May make it hard for young roots to absorb nutrients, and phosphorus gives early roots a boost.
3. **Keep high nitrogen away from seeds**
   - Band your main nitrogen fertilizer to the side or below the seed instead of in the seed row.
   - Why: Putting too much nitrogen directly next to wheat seeds can burn them and hurt germination.
4. **Include sulfur for protein quality**
   - Add a small dose of sulfur fertilizer if your soil test shows low levels or if you have sandy soil.
   - Why: Wheat requires sulfur alongside nitrogen to grow healthy plants and produce good grain protein.

Check locally: Check with the Saskatchewan Ministry of Agriculture or a local crop advisor to determine safe seed-placed fertilizer limits for your specific soil moisture and equipment.

### Prompt 4: Pest and disease control - Gujarat, India
Input: crop Cotton, stage Flowering, month September, preferences Organic

> During September in Gujarat, humid weather can bring bollworms and sucking pests to your flowering cotton. Protect your crop using simple organic sprays, traps, and field cleaning techniques.

1. **Neem oil spray**
   - Mix pure neem oil with water and spray it on the leaves every ten days.
   - Why: Neem acts as a natural repellant against sucking insects like aphids and whiteflies.
2. **Pheromone traps**
   - Install four to five pink bollworm traps in each acre of your field.
   - Why: Traps help catch male moths early before they can breed and damage flower buds.
3. **Yellow sticky traps**
   - Hang yellow plastic sheets coated with grease or castor oil near plant tops.
   - Why: The bright yellow color attracts flying insects like whiteflies and thrips away from your flowers.
4. **Sour buttermilk spray**
   - Spray fermented sour buttermilk mixed with water onto your crop foliage.
   - Why: This traditional spray helps prevent fungal leaf spots caused by late monsoon moisture.
5. **Clean damaged buds**
   - Pluck off flower buds that look dropped or damaged and bury them outside the field.
   - Why: Removing infested buds stops young worms from moving to new healthy bolls.

Check locally: Always consult your local Krishi Vigyan Kendra or extension officer to confirm pest types before using new organic mixtures.

### Prompt 5: Harvest and storage - Northern Region, Ghana
Input: crop Cassava, stage Harvest, month December, preferences none

> Harvest your cassava carefully during the dry December weather to prevent root damage. Process or store the roots quickly in a cool place so they do not spoil in the heat.

1. **Harvest early in the morning**
   - Dig up cassava roots early in the day while the ground is still cool.
   - Why: This helps prevent tubers from cracking in the hard, dry soil during the heat.
2. **Handle roots with care**
   - Avoid cutting or bruising the cassava tubers when lifting them from the soil.
   - Why: Damaged roots spoil very quickly in the dry Harmattan heat.
3. **Store in cool shady pits**
   - Bury fresh, undamaged roots in a shady pit lined with clean moist leaves if you cannot process them right away.
   - Why: Keeping roots cool and away from dry air extends their fresh life for several days.
4. **Sun-dry cassava chips on raised racks**
   - Slice clean tubers and spread them on raised platforms under the strong December sun.
   - Why: Hot dry winds will dry the cassava quickly and safely to prevent mold.
5. **Process roots quickly**
   - Grate cassava for gari or press it for flour within two days of harvest.
   - Why: Fast processing turns perishable tubers into shelf-stable food before rot sets in.

Check locally: Check with your local agricultural extension officer in the Northern Region for safe methods to protect stored cassava chips from insects.

### Prompt 6: Irrigation / water - Ontario, Canada
Input: crop Not decided, stage Planning, month March, preferences Small land (under 2 acres)

> March is the ideal time in Ontario to plan a water system for your small land before spring planting starts. Focus on simple, water-saving setups that match your land size and budget.

1. **Choose drip irrigation**
   - Plan to use flexible drip tape along your future crop rows.
   - Why: Drip systems deliver water straight to root zones, saving water and keeping leaves dry to prevent disease.
2. **Test your water source**
   - Check your well or outdoor water hookup to make sure it flows cleanly and reliable.
   - Why: Testing in early spring ensures you have enough clean water before summer heat arrives.
3. **Divide your land into zones**
   - Group your small plot into two or three smaller watering areas instead of one big area.
   - Why: Watering smaller sections one at a time keeps your water pressure strong without needing expensive pumps.
4. **Collect spring rain**
   - Set up rain barrels or storage totes under roof gutters to catch early spring rain.
   - Why: Storing rain gives you a free source of soft water for delicate young seedlings.
5. **Map out low spots**
   - Watch where snow melts and creates puddles on your land this month.
   - Why: Spotting wet areas now helps you fix poor drainage before planting your crops.

Check locally: If you plan to draw water from a nearby pond or stream, check with the Ontario Ministry of Agriculture, Food and Rural Affairs (OMAFRA) about local water use rules.

## Step 5: Validation and optimization

Each answer was checked against the feedback checklist below and against well-known guidance from sources like state agriculture departments (India KVKs), Ghana MoFA and Agriculture Canada. Reviewer to confirm against the sources before final submission.

| # | Test | Specific to region | Clear reasoning | Simple language | Safe and practical |
|---|---|---|---|---|---|
| 1 | What to grow in Rajasthan, India | Yes | Yes | Yes | Yes |
| 2 | Pest and disease control in Ashanti Region, Ghana | Yes | Yes | Yes | Yes |
| 3 | Soil and fertiliser in Saskatchewan, Canada | Yes | Yes | Yes | Yes |
| 4 | Pest and disease control in Gujarat, India | Yes | Yes | Yes | Yes |
| 5 | Harvest and storage in Northern Region, Ghana | Yes | Yes | Yes | Yes |
| 6 | Irrigation / water in Ontario, Canada | Yes | Yes | Yes | Yes |

### Changes made to improve results
- **Prompt structure:** the prompt fixes the role, lists the farmer details, asks for exactly 4 to 5 items and a reason for each.
- **Hallucination control:** prompt says not to invent product names or prices and to say when unsure, plus a mandatory 'check locally' line.
- **Language:** prompt says 'simple words for a farmer with no technical background'.
- **Response format:** JSON output so the UI can lay out each suggestion and reason the same way every time.
- **Response length:** answers were cut off at low token limits because the model also uses tokens for thinking, so the default limit is 5000 and the app retries once with 8000.
- **Temperature:** compared 0.1 and 0.9 on the same Rajasthan prompt (see below). 0.3 is the default.

### Temperature test (Rajasthan, August, low water use)
- Temperature 0.1: Moth Bean (Matki), Cluster Bean (Guar), Pearl Millet (Bajra), Horse Gram (Kulthi), Sesame (Til)
- Temperature 0.9: Pearl Millet (Bajra), Moth Bean, Cluster Bean (Guar), Sesame (Til), Horse Gram (Kulthi)

Both settings returned the same five dryland crops in a different order, so temperature changed the wording and order more than the advice. A low value is kept as the default because advice should be steady and repeatable.

### Bias and limits
The model gives general advice per region, not per district or soil test. It can overgeneralize and can be wrong, so every answer carries a warning to confirm with the local agriculture office.

## Step 6: Deployment and testing
- Deployed on Streamlit Cloud from this public GitHub repository: https://smart-farming-gunveer.streamlit.app
- Tested on a desktop-size browser and a phone-size screen (390x844). The layout stacks into one column on the phone and every input still works.
- API key is stored in Streamlit secrets as `GEMINI_API_KEY`, never in the code.

## Screenshots

Desktop: inputs, formatted answer with a reason for each suggestion, local-check warning, usage monitor.

![Desktop](screenshot_desktop.svg)

Phone-size screen:

![Mobile](screenshot_mobile.svg)
