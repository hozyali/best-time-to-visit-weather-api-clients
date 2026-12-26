// Best Time to Visit API client — https://rapidapi.com/hozyali/api/best-time-to-visit-api
// Key from the RAPIDAPI_KEY environment variable; never hard-code it.
export class BestTimeToVisitError extends Error {
  constructor(status, message) { super(message); this.name = "BestTimeToVisitError"; this.status = status; }
}
export class BestTimeToVisit {
  constructor({ apiKey = process.env.RAPIDAPI_KEY,
                host = process.env.RAPIDAPI_HOST || "best-time-to-visit-api.p.rapidapi.com",
                fetchImpl = globalThis.fetch } = {}) {
    if (!apiKey) throw new Error("Set RAPIDAPI_KEY (get a key at https://rapidapi.com/hozyali/api/best-time-to-visit-api)");
    this.apiKey = apiKey; this.host = host; this.fetch = fetchImpl;
  }
  async #get(path, params = {}) {
    const qs = new URLSearchParams(Object.entries(params).filter(([, v]) => v != null && v !== ""));
    const url = `https://${this.host}${path}${qs.size ? "?" + qs : ""}`;
    const res = await this.fetch(url, { headers: { "X-RapidAPI-Key": this.apiKey, "X-RapidAPI-Host": this.host } });
    const body = await res.json().catch(() => ({}));
    if (!res.ok) throw new BestTimeToVisitError(res.status, body?.error?.message || `HTTP ${res.status}`);
    return body;
  }
  health() { return this.#get("/health"); }
  places({ q, kind, country } = {}) { return this.#get("/v1/places", { q, kind, country }); }
  climate(place, { units } = {}) { return this.#get(`/v1/climate/${encodeURIComponent(place)}`, { units }); }
  climateMonth(place, month, { units } = {}) {
    return this.#get(`/v1/climate/${encodeURIComponent(place)}/${encodeURIComponent(month)}`, { units });
  }
  bestTime(place, { units } = {}) { return this.#get(`/v1/best-time/${encodeURIComponent(place)}`, { units }); }
  rankings(month, { region, limit, units } = {}) {
    return this.#get(`/v1/rankings/${encodeURIComponent(month)}`, { region, limit, units });
  }
  compare(places, month, { units } = {}) {
    return this.#get("/v1/compare", { places: places.join(","), month, units });
  }
}
export default BestTimeToVisit;
