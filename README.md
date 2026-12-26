# Best Time to Visit API — JavaScript & Python clients

![WorldWeatherWeb](https://img.shields.io/badge/WorldWeatherWeb-climate%20data-0b3d66) ![License](https://img.shields.io/badge/license-see%20LICENSE-green) ![Destinations](https://img.shields.io/badge/destinations-158-blue)

> Free travel-weather tools and climate data from [WorldWeatherWeb](https://worldweatherweb.com) · [WordPress plugin](https://wordpress.org/plugins/worldweatherweb-climate-widget/) · [Widget picker](https://worldweatherweb.com/widget/)


Thin, dependency-free client wrappers for the **Best Time to Visit API**:
monthly climate normals (2001–2020), comfort scores, plain-English verdicts,
best-month rankings and destination comparisons for 158 travel destinations
(100 cities, 38 countries, 20 US states), by
[WorldWeatherWeb](https://worldweatherweb.com).

**Get a key (free tier available):**
https://rapidapi.com/hozyali/api/best-time-to-visit-api

Your key is read from the environment — never hard-code or commit it:

```bash
export RAPIDAPI_KEY="your-rapidapi-key"
# optional, only if RapidAPI shows a different host for your subscription:
# export RAPIDAPI_HOST="best-time-to-visit-api.p.rapidapi.com"
```

## JavaScript (Node 18+, uses built-in `fetch`)

```js
import { BestTimeToVisit } from "./javascript/index.js";
const api = new BestTimeToVisit();               // key from RAPIDAPI_KEY
console.log(await api.bestTime("bali"));
console.log(await api.climateMonth("paris", "august", { units: "imperial" }));
console.log(await api.rankings("january", { region: "europe", limit: 10 }));
console.log(await api.compare(["paris", "rome", "london"], "may"));
```

Run the example: `node javascript/examples/best-month.mjs bali`
Tests (mocked, no key or network needed): `cd javascript && npm test`

## Python (3.9+, standard library only)

```python
from best_time_to_visit import BestTimeToVisit
api = BestTimeToVisit()                          # key from RAPIDAPI_KEY
print(api.best_time("bali"))
print(api.climate_month("paris", "august", units="imperial"))
print(api.rankings("january", region="europe", limit=10))
print(api.compare(["paris", "rome", "london"], "may"))
```

Run the example: `cd python && python3 examples/best_month.py bali`
Tests (mocked, no key or network needed):
`cd python && python3 -m unittest discover -s tests -v`

## Methods

| JS | Python | Endpoint |
|---|---|---|
| `health()` | `health()` | `GET /health` |
| `places({q, kind, country})` | `places(q=, kind=, country=)` | `GET /v1/places` |
| `climate(place, {units})` | `climate(place, units=)` | `GET /v1/climate/{place}` |
| `climateMonth(place, month, {units})` | `climate_month(place, month, units=)` | `GET /v1/climate/{place}/{month}` |
| `bestTime(place, {units})` | `best_time(place, units=)` | `GET /v1/best-time/{place}` |
| `rankings(month, {region, limit, units})` | `rankings(month, region=, limit=, units=)` | `GET /v1/rankings/{month}` |
| `compare(places, month, {units})` | `compare(places, month, units=)` | `GET /v1/compare` |

`place` is a slug from `places()` (e.g. `bali`, `paris`, `california`, `spain`);
`month` is 1–12 or a month name; `units` is `metric` (°C/mm, default) or
`imperial` (°F/inches). Responses are the API's `{ data, meta }` envelope;
`meta` carries source attribution — please keep it when you display data.
Errors raise/throw `BestTimeToVisitError` with the HTTP status.

Climate data: NASA POWER; sunshine derived from Meteostat — both CC BY 4.0.
Monthly averages for trip planning, not a forecast.

Also from WorldWeatherWeb: the free
[WordPress climate widget](https://wordpress.org/plugins/worldweatherweb-climate-widget/)
and the open [climate-normals dataset](https://www.kaggle.com/datasets/hozyali/climate-normals-for-158-travel-destinations).

## Licence

MIT — see `LICENSE`. (The API data itself is CC BY 4.0 with attribution.)