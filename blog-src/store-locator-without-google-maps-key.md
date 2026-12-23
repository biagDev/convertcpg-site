---
title: "Store locator without a Google Maps key: what the key costs and how to skip it"
seo_title: "Store locator without a Google Maps API key"
slug: store-locator-without-google-maps-key
description: "Many Shopify store locators need your own Google Maps key. What Google charges since 2025, worked cost examples for a Where to buy page, how to cap the bill, and how to skip the key."
date: 2026-12-23
cluster: "Store locators"
tags: [store locator, google maps api, mapbox, shopify apps, where to buy]
draft: false
---

Many Shopify store locator apps need you to open a Google Maps or Mapbox account and paste in a key. Since March 2025, Google gives you 10,000 free map loads a month, then charges $7 per 1,000. A small brand's Where to buy page usually stays free. A busy page with search-as-you-type can cost hundreds of dollars a month, and Google's budget alerts don't stop the bill. You can skip all of it by picking a locator with the map built in.

We make one of those, ConvertCPG Store Locator, so read the last section with that in mind. Every Google and Mapbox number here was read on their own pricing pages on December 4, 2026.

## What changed in 2025

Google used to give every account a $200 monthly credit. That ended on [March 1, 2025](https://developers.google.com/maps/billing-and-pricing/march-2025). Now each service gets its own free allowance: 10,000 uses a month for the basic ones a store locator needs. Some app help pages still mention the old $200 credit, so if a setup guide promises "28,000 free map views", it's out of date.

## What a store locator page uses

| What the shopper does | What Google counts | Free each month | Then, per 1,000 |
|---|---|---|---|
| Opens your Where to buy page | 1 map load. Panning and zooming are free | 10,000 | $7.00 |
| Types a ZIP or city and hits Search | 1 geocoding request | 10,000 | $5.00 |
| Types into a box that suggests places | About 1 request per keystroke or two | 10,000 | $2.83 |
| Clicks a suggestion | 1 place details request | 10,000 | $5.00 |

Prices are Google's [pay-as-you-go list](https://developers.google.com/maps/billing-and-pricing/pricing) for the first tier above the free allowance. They get cheaper at very high volume.

## What that costs for a Where to buy page

These are our estimates. Your real bill depends on how your app is built and how shoppers search. We assumed one map load per visit and Google's current prices, with nothing else on the account.

| Visits a month | Map only | Map + a typed search each visit | Map + search-as-you-type (5 keystrokes and a click) |
|---|---|---|---|
| 2,000 | $0 | $0 | $0 |
| 20,000 | about $70 | about $120 | about $375 |
| 100,000 | about $630 | about $1,080 | about $2,240 |

The math for 20,000 visits with a typed search: 10,000 map loads over the free 10,000 at $7 per 1,000 is $70, plus 10,000 searches over the free 10,000 at $5 per 1,000 is $50. Stockist, which uses your key, estimates Google costs at "$8 - $14 per 1,000 views" after the free tier, which lines up.

Most small CPG brands are in the first row. The risk is a launch, a press mention, or a retailer promotion that sends a wave of shoppers to the page, or a key someone else copies and uses.

## If you keep a key, protect it

**1. Restrict the key to your site.** In Google Cloud, limit it to your domain, your myshopify.com domain and Shopify's preview domain, and only to the map APIs your app uses. Google says plainly: "You are financially responsible for charges caused by abuse of unrestricted API keys" ([Google](https://developers.google.com/maps/api-security-best-practices)).

**2. Set a daily cap on each API.** This is the only hard stop Google offers for Maps. To stay inside the free allowance, divide 10,000 by 31 and set about 322 a day ([Google](https://developers.google.com/maps/billing-and-pricing/manage-costs)). The catch: when you hit the cap, your store finder stops working until midnight Pacific time.

**3. Don't rely on budget alerts.** Google: "Setting a budget does not automatically cap Google Cloud or Google Maps Platform usage or spending." Its newer spend caps don't cover Maps either ([Google Cloud](https://cloud.google.com/billing/docs/how-to/budgets-spend-caps)).

One merchant's review of a store locator app, posted November 2026, puts the stakes plainly: "Had another app break and google API hit me for $10k randomly." We can't verify the amount, and the earlier app isn't named. It's still the clearest reason to set the daily cap.

## Mapbox instead of Google

Some apps take a Mapbox key instead. [Mapbox](https://www.mapbox.com/pricing) gives 50,000 web map loads and 100,000 geocoding requests free each month, which covers far more traffic than Google's free allowance. Search-as-you-type is the exception: only 500 free sessions a month, then $3 per 1,000. It's still an account, a key and a card on file.

## How to skip the key

Pick a store locator that brings its own map. On December 4, 2026, these said they need no key of your own, at least on their default map:

- **Closeby:** "No map account, no API keys."
- **Progus:** its own maps, OpenStreetMap or Apple Maps, without a key.
- **SC Store Locator Map and TA MAPPY:** with their OpenStreetMap option.
- **Way:** "Way works without one."
- **ConvertCPG Store Locator:** the map and address lookup are built in. You can add your own Google key if you want Google's look.

These apps, by their own help pages, need your key: Stockist, Storemapper after its trial, RP ProMap, Dynamic Store Locator and Storepoint. StoreRocket now includes a built-in map on every plan, and your own key is optional. Storeify starts you on a shared key and recommends your own. MAPMIGO's listing says no key is needed, while its own FAQ says you need a Mapbox key.

## The catch with free maps

A locator with no key still gets its map from somewhere. Know where.

- **OpenStreetMap's own tile server** isn't meant to power commercial sites. Its policy says access "may be withdrawn at any point" for commercial services ([OSMF](https://operations.osmfoundation.org/policies/tiles/)).
- **OpenFreeMap** allows commercial use with no key and no limits, but offers no service guarantee ([OpenFreeMap](https://openfreemap.org/)). Our app uses it for the default map, so we watch it closely.
- **Stadia's free plan** doesn't allow commercial use, which its terms define as any for-profit company ([Stadia](https://stadiamaps.com/pricing/)).
- **The map isn't the search.** Typing a ZIP or city needs an address lookup too, and free public ones like OpenStreetMap's don't allow search-as-you-type. A locator with no key has to handle that part itself.

So "no key" is about who carries the account and the bill. With a key, it's you. Without one, it's the app.

If you're still choosing, start with [how to add a Where to buy page to Shopify](/blog/where-to-buy-page-shopify/).

[See ConvertCPG Store Locator on the Shopify App Store](https://apps.shopify.com/convertcpg-where-to-buy?utm_source=convertcpg.com&utm_medium=blog&utm_campaign=store-locator-without-google-maps-key)
