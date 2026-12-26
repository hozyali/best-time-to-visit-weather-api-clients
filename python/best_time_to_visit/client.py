"""Client for the Best Time to Visit API: https://rapidapi.com/hozyali/api/best-time-to-visit-api
Key from the RAPIDAPI_KEY environment variable; never hard-code it. Stdlib only."""
import json, os, urllib.error, urllib.parse, urllib.request

class BestTimeToVisitError(Exception):
    def __init__(self, status, message):
        super().__init__(message); self.status = status

class BestTimeToVisit:
    def __init__(self, api_key=None, host=None, opener=None):
        self.api_key = api_key or os.environ.get("RAPIDAPI_KEY")
        if not self.api_key:
            raise ValueError("Set RAPIDAPI_KEY (get a key at "
                             "https://rapidapi.com/hozyali/api/best-time-to-visit-api)")
        self.host = host or os.environ.get("RAPIDAPI_HOST", "best-time-to-visit-api.p.rapidapi.com")
        self._opener = opener or urllib.request.urlopen  # injectable for tests

    def _get(self, path, params=None):
        qs = urllib.parse.urlencode({k: v for k, v in (params or {}).items() if v not in (None, "")})
        url = f"https://{self.host}{path}" + (f"?{qs}" if qs else "")
        req = urllib.request.Request(url, headers={
            "X-RapidAPI-Key": self.api_key, "X-RapidAPI-Host": self.host})
        try:
            with self._opener(req) as res:
                return json.loads(res.read().decode())
        except urllib.error.HTTPError as e:
            try: msg = json.loads(e.read().decode())["error"]["message"]
            except Exception: msg = f"HTTP {e.code}"
            raise BestTimeToVisitError(e.code, msg) from None

    def health(self): return self._get("/health")
    def places(self, q=None, kind=None, country=None):
        return self._get("/v1/places", {"q": q, "kind": kind, "country": country})
    def climate(self, place, units=None):
        return self._get(f"/v1/climate/{urllib.parse.quote(str(place))}", {"units": units})
    def climate_month(self, place, month, units=None):
        return self._get(f"/v1/climate/{urllib.parse.quote(str(place))}/"
                         f"{urllib.parse.quote(str(month))}", {"units": units})
    def best_time(self, place, units=None):
        return self._get(f"/v1/best-time/{urllib.parse.quote(str(place))}", {"units": units})
    def rankings(self, month, region=None, limit=None, units=None):
        return self._get(f"/v1/rankings/{urllib.parse.quote(str(month))}",
                         {"region": region, "limit": limit, "units": units})
    def compare(self, places, month, units=None):
        return self._get("/v1/compare",
                         {"places": ",".join(places), "month": month, "units": units})
