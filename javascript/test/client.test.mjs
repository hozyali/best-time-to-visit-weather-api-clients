import { test } from "node:test";
import assert from "node:assert/strict";
import { BestTimeToVisit, BestTimeToVisitError } from "../index.js";

function mockFetch(capture, body = { data: { ok: true }, meta: { source: "WorldWeatherWeb" } }, status = 200) {
  return async (url, opts) => { capture.url = url; capture.opts = opts;
    return { ok: status < 400, status, json: async () => body }; };
}
test("bestTime builds URL and sends RapidAPI headers", async () => {
  const c = {}; const api = new BestTimeToVisit({ apiKey: "test-key", fetchImpl: mockFetch(c) });
  const out = await api.bestTime("bali", { units: "imperial" });
  assert.equal(c.url, "https://best-time-to-visit-api.p.rapidapi.com/v1/best-time/bali?units=imperial");
  assert.equal(c.opts.headers["X-RapidAPI-Key"], "test-key");
  assert.equal(c.opts.headers["X-RapidAPI-Host"], "best-time-to-visit-api.p.rapidapi.com");
  assert.equal(out.data.ok, true);
});
test("compare joins places; rankings passes params", async () => {
  const c = {}; const api = new BestTimeToVisit({ apiKey: "k", fetchImpl: mockFetch(c) });
  await api.compare(["paris", "rome"], "may");
  assert.match(c.url, /\/v1\/compare\?places=paris%2Crome&month=may$/);
  await api.rankings(1, { region: "europe", limit: 10 });
  assert.match(c.url, /\/v1\/rankings\/1\?region=europe&limit=10$/);
});
test("missing key throws; API error surfaces status", async () => {
  assert.throws(() => new BestTimeToVisit({ apiKey: "" }), /RAPIDAPI_KEY/);
  const api = new BestTimeToVisit({ apiKey: "k",
    fetchImpl: mockFetch({}, { error: { status: 404, message: "unknown place" } }, 404) });
  await assert.rejects(() => api.climate("nope"),
    (e) => e instanceof BestTimeToVisitError && e.status === 404 && /unknown place/.test(e.message));
});
