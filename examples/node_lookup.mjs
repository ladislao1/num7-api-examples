const baseUrl = "https://num7.ru";
const phone = process.argv[2] ?? "+79261234567";
const apiKey = process.env.NUM7_API_KEY;

const path = apiKey ? "/v1/lookup" : "/v1/demo";
const url = new URL(path, baseUrl);
url.searchParams.set("phone", phone);

const response = await fetch(url, {
  headers: apiKey ? { "X-API-Key": apiKey } : {},
});

if (!response.ok) {
  throw new Error(`num7 request failed: ${response.status} ${await response.text()}`);
}

console.log(await response.json());

