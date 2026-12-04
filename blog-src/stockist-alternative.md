---
title: "A Stockist alternative for brands sold in retail stores"
seo_title: "Stockist alternative for CPG brands on Shopify"
slug: stockist-alternative
description: "Stockist vs ConvertCPG Store Locator for CPG brands on Shopify: prices, map keys, products per retailer, and what we learned moving a real 1,528-row Stockist list."
date: 2026-12-04
cluster: "Store locators"
tags: [store locator, stockist, where to buy, shopify apps, cpg]
draft: false
---

If your products sit on shelves in grocery, pharmacy or convenience stores and your site runs on Shopify, ConvertCPG Store Locator is a Stockist alternative built for that one job: no map key to set up, products picked once per retail chain instead of store by store, and a "Find it at" block on every product page. If you need search analytics, Google Sheets sync, a site that isn't on Shopify, or stores across Europe, stay on Stockist.

Full disclosure: we make ConvertCPG Store Locator. Stockist is a good app with a long track record, and I say below where it's the better pick. Every Stockist fact here was read on Stockist's own App Store listing, website and help pages on December 4, 2026. Prices change, so check theirs before you decide.

## The short version

| | Stockist | ConvertCPG Store Locator |
|---|---|---|
| On the Shopify App Store since | June 2016, 5.0 from 359 reviews | December 2026, no reviews yet |
| Free plan | No. 14-day free trial | Yes, up to 25 stores |
| About $10 a month | 100 locations | 250 stores |
| About $20 a month | 500 locations | 2,500 stores |
| About $40 a month | 2,000 locations | 10,000 stores |
| Map key | You bring your own Mapbox or Google Maps key | None needed |
| Showing which stores carry a product | Search filters you add to each store | Pick products once per retailer. Every store of that retailer follows |
| On product pages | Link to the locator with a filter already set | A "Find it at" block listing the retailers that carry that product |
| Search analytics and heatmaps | Yes, from the $20 plan | No |
| Google Sheets sync | Yes, on the $40 plan | No. Upload a spreadsheet instead |
| Works outside Shopify | Yes, with an embed code | No, Shopify only |
| Places stores on the map from the address | Through your map provider | US, Canada and Mexico. Elsewhere you enter coordinates |

Stockist also sells yearly plans on its own website at $8, $16 and $32 a month billed annually, and says it can handle up to 100,000 stores per map if you contact them. Our yearly plans on the Shopify App Store are $95.90, $191.90 and $383.90.

## Where Stockist is the better choice

- **You want to know where people search.** Stockist's Plus plan adds visitor heatmaps and search analytics. We don't have that yet.
- **Your store list lives in a Google Sheet** that a team or a broker keeps up to date. Stockist's Premium plan syncs with it. With us, you download, edit and upload again.
- **Your site isn't on Shopify,** or you sell in many countries outside North America.
- **You want the app with years of reviews behind it.** We launched on December 1, 2026. That matters, and I won't pretend it doesn't.

## Where ConvertCPG Store Locator fits better

**You sell through chains, and not every chain carries every product.** This is the CPG problem. A brand in Sprouts, a regional grocer and a convenience chain usually has a different set of flavors or sizes in each. In Stockist, you tag stores with filters. With us, you tick what each retailer sells once, on one screen, and all of that retailer's stores follow. For a list of 1,400 stores across 7 chains, that's 7 rows to tick instead of 1,400.

**You don't want to set up a map account.** Stockist uses a key you get from Mapbox or Google. Their help page says Mapbox's free tier covers around 10,000 map views a month, which is plenty for most brands. It's still an account, a key and a billing setup you own. Ours has the map and the address lookup built in.

**You want the answer on the product page.** "Find it at" sits on the product page, under the product details, and lists the retailers that carry that exact product, with a button to find one nearby. Shoppers who land on a product from an ad or a search don't have to go looking for your locator.

**You have more stores than budget.** At every price point the store limit is higher. 2,500 stores is $19.99 a month with us. On Stockist, 2,000 is the $40 plan.

## What we found moving a real Stockist list

This month we moved a beverage brand's store locator from Stockist to ours. The brand is sold in about 1,400 convenience and fuel stores across 7 chains. Here's what the export looked like, because it will look like yours.

- **1,528 rows came out. 1,421 were real stores.** 106 rows were exact duplicates: the same stores from one chain, listed twice. Stockist showed both copies on the map. One more store was hidden in Stockist, and its export said so in the Visible column.
- **There was no retailer column.** Stockist lists stores, not chains, so every row was its own store name ("Hucks # 267"). We added one column, retailer, so the brand could pick products per chain.
- **Names needed tidying.** Store names didn't match the chain's own spelling ("Hucks # 267"). We kept each store's own number and standardized the rest ("Huck's #267").
- **Small gaps add up.** The country was blank on 659 rows, and one store had no ZIP code. Both had to be filled before every store could be placed on the map.

None of this is a Stockist problem. It's what a store list looks like after a few years of adding stores by hand and by import. Any switch is a good time to clean it.

## How to switch without losing a day

1. **Export your locations from Stockist** as a spreadsheet.
2. **Add a retailer column** with the chain name for each store ("Kroger", "CVS"). Fix duplicates and blank countries while you're there.
3. **Install ConvertCPG Store Locator** and upload the file. We check every row first and show you what we found before anything is saved. We read Stockist's Visible column, so hidden stores stay hidden. Columns we don't use are listed in the preview, then skipped.
4. **Tick which products each retailer sells** on the Products page.
5. **Put the new store finder on a hidden page first.** Compare it with your Stockist page: the same ZIP codes, the same stores, on your phone too.
6. **Swap when they match.** Keep your page's web address so your links still work. The app's setup lets you pick the page you already have.
7. **Keep Stockist for a week,** then cancel it.

Our [docs](/apps/where-to-buy/docs/) cover the upload file column by column. If you'd rather not do the cleanup yourself, [send us your export](/#help) and we'll move it for you.

## Which one should you pick?

Pick Stockist if search analytics, Google Sheets sync, sites outside Shopify or stores outside North America matter to you. It's a solid app, and its reviews are earned.

Pick ConvertCPG Store Locator if you're a Shopify brand sold through retail chains, you want products set per chain, and you'd rather not manage a map key. It's [free up to 25 stores](/apps/where-to-buy/#pricing), so you can see your own stores on it before you pay anything.

[See ConvertCPG Store Locator on the Shopify App Store](https://apps.shopify.com/convertcpg-where-to-buy?utm_source=convertcpg.com&utm_medium=blog&utm_campaign=stockist-alternative)
