---
title: "How to add a Where to buy page to your Shopify store"
seo_title: "How to add a Where to buy page to Shopify"
slug: where-to-buy-page-shopify
description: "Three ways to add a Where to buy page to a Shopify store: a simple page, a Google My Maps embed, or a store locator app. What each is good for, step by step."
date: 2026-12-11
cluster: "Store locators"
tags: [where to buy, store locator, shopify, cpg, retail]
draft: false
---

Shopify doesn't come with a store locator, so a Where to buy page is something you add yourself. There are three ways to do it. A plain page that lists your retailers takes ten minutes and is fine if you're in a handful of chains. A free Google My Maps embed puts your stores on a map. A store locator app lets shoppers type a ZIP code and see the nearest stores that carry the product they want, and it's the only one of the three that can show that on your product pages too.

Full disclosure: we make ConvertCPG Store Locator, one of those apps. I'll walk through all three, because the first two are the right answer for plenty of brands.

## What a good Where to buy page does

Whatever you build, check it against this list. It's what shoppers are trying to do when they land on the page.

- **Find a store near them fast.** Search by ZIP code or city, or use their location.
- **See the nearest stores first,** with the distance, address, phone number and a link for directions.
- **Only see stores that carry what they want.** Most CPG brands aren't in every store with every product. A shopper who drives to a store that doesn't carry their flavor may not try again.
- **Find the page from anywhere.** In the main menu, in the footer, and on every product page.
- **Work on a phone.** Check it on yours before you call it done.

## Option 1: a simple page listing your retailers

Good for: a brand in a few chains, where "find it at any Kroger" is the whole answer.

1. In your Shopify admin, go to **Online Store > Pages** and click **Add page**.
2. Call it "Where to buy". List each retailer, which products they carry, and a link to the retailer's own store finder. Add online retailers too, like Amazon or the retailer's delivery app.
3. Click **Save**.
4. Go to **Online Store > Navigation**, open your main menu, click **Add menu item**, and link it to your new page. Do the same in your footer menu.

That's it. It costs nothing, it loads fast, and it's easy to keep current. What it can't do is tell someone in Tulsa which store near them has your product.

## Option 2: a Google My Maps embed

Good for: a brand in a few dozen or a few hundred independent stores, where a map helps but you don't need search.

1. Put your stores in a spreadsheet: name, address, city, state, ZIP.
2. In [Google My Maps](https://www.google.com/maps/d/), create a map and import the spreadsheet. Google places a pin for each address. Its help pages say one import can hold up to 2,000 rows, and a map can have up to 10 layers.
3. Make the map public, then open the map's menu and choose **Embed on my site**. Copy the code.
4. In your theme editor, open your Where to buy page, add a **Custom Liquid** section (most current Shopify themes have one), paste the code and click **Save**.

It's free and it looks familiar. The limits: shoppers pan, zoom and click pins, but it won't list the nearest stores for a ZIP code, and it can't filter by product. Every change means editing the map by hand, and there's nothing for your product pages.

## Option 3: a store locator app

Good for: a brand in chains and independent stores, where not every store carries every product, or where the list changes often.

An app gives you the search, the list of nearest stores and the map in one block, and most can filter by product. There are many on the Shopify App Store. If you're weighing ours against Stockist, the most common one, we wrote an [honest comparison](/blog/stockist-alternative/).

Here's how it works in ours, with real screenshots from our demo store. There's also a short [setup video](https://youtu.be/Q3NEdrK0j38).

**1. Add your stores.** Upload a spreadsheet, or add stores one by one. We check every row before anything is saved, then place each store on the map from its address.

![The app's home page in the Shopify admin: a setup guide with five steps done, and 307 stores across 8 retailers](/assets/blog/where-to-buy-page-shopify/admin-home.webp)

**2. Pick what each retailer sells.** On the Products page, tick the retailers that carry each product. Every store of that retailer follows, so you set it once per chain, not once per store.

![The Products page in the app: products in rows, retailers in columns, with a tick where a retailer sells the product](/assets/blog/where-to-buy-page-shopify/admin-products.webp)

**3. Add "Find it at" to your product pages.** One click opens your theme editor with it added under the product information. Click **Save**.

![A product page with "Find it in stores at" listing five retailers and a "Find a store near me" button](/assets/blog/where-to-buy-page-shopify/find-it-at.webp)

**4. Pick your Where to buy page.** Choose the page you already have, or let the app make a new one. Your theme editor opens with the store finder on it. Click **Save**.

![A Where to buy page: a search for ZIP 78701 with nearby stores in a list next to a map with numbered pins](/assets/blog/where-to-buy-page-shopify/finder.webp)

**5. Check it.** Open a product page and look for "Find it at". Then open your Where to buy page and search a ZIP code you know.

It's free up to 25 stores. Paid plans hold more stores.

## What we learned launching one this week

This week we moved a beverage brand, sold in about 1,400 convenience and fuel stores, to a new Where to buy page. Four things are worth knowing before you launch yours.

- **Keep the web address you already have.** Their old locator lived at /pages/store-locator, and six links across the site pointed to it, plus whatever Google had indexed. We put the new store finder on that same page instead of making a new one, so nothing broke.
- **Look for a forgotten page.** The store also had an empty, unlinked page at /pages/where-to-buy. Delete strays like that so Google and your team don't land on the wrong one.
- **Hide the old locator, don't delete it.** On their page the old one was hidden, not removed, so it could come back in a minute if anything looked wrong.
- **Say what the map can't.** A store list shows who carries a product, not what's on the shelf today. Their page says: "Type a ZIP or city, or use your location. Call ahead if it's a long drive." One line saves a wasted trip.

One more: check the finished page with your other apps running. On their store, a floating rewards button sat over the corner of the store finder on some screens. It's an easy fix once you've seen it.

## Which option should you pick?

- **A few chains, and every store carries everything:** Option 1. Link to each retailer's own finder.
- **A few hundred stores, one product line, rarely changes:** Option 2 will do.
- **Different products in different stores, a list that keeps changing, or you want it on product pages:** Option 3.

Whichever you choose, put the link in your main menu and on every product page. A Where to buy page nobody can find doesn't send anyone to a store.

[See ConvertCPG Store Locator on the Shopify App Store](https://apps.shopify.com/convertcpg-where-to-buy?utm_source=convertcpg.com&utm_medium=blog&utm_campaign=where-to-buy-page-shopify)
