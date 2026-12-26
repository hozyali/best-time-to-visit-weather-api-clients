// Usage: RAPIDAPI_KEY=... node examples/best-month.mjs [place-slug]
import { BestTimeToVisit } from "../index.js";
const api = new BestTimeToVisit();
const place = process.argv[2] || "bali";
const { data } = await api.bestTime(place);
console.log(JSON.stringify(data, null, 2));
