---
title: "How to show which stores carry each product"
seo_title: "Show which stores carry each product on Shopify"
slug: show-which-stores-carry-each-product
description: "Most CPG brands aren't in every store with every product. Three ways to show shoppers which stores carry the one they want, and how much work each takes."
date: 2026-12-15
cluster: "Store locators"
tags: [store locator, product locator, where to buy, shopify, cpg]
draft: false
---

To show which stores carry each product, you need two things: a list of which products each retailer sells, and a store finder that can filter by product. The fastest way to keep that list is per retailer, not per store, because chains usually carry the same products in most of their stores. Then add the answer to your product pages, where shoppers decide.

Full disclosure: we make ConvertCPG Store Locator, which works this way. The ideas here work with any locator that can filter by product.

## Why it matters

Most CPG brands aren't in every store with every product. One chain takes two flavors, another takes four, a third only carries the big size. A store finder that shows every store for every product sends some shoppers to a store that doesn't have what they came for. A shopper who makes that trip once may not make it again.

A product-level finder fixes that. The shopper picks the product, or arrives from that product's page, and only sees stores that stock it.

## Three ways to set it up

### 1. One store list per product

Some brands make a separate page or map for each product. It works for two products. It falls apart at five: every new store has to be added to several lists, and they drift apart.

### 2. Tag each store with the products it carries

Most store locator apps let you add filters or tags to each store, like "Original" or "Mango". Shoppers tick a filter and see the matching stores. This is flexible, and it's the right model when every store is different, like independent shops.

The cost is the ticking. For a brand in 1,400 stores with 6 products, that's up to 8,400 store-and-product combinations to set and keep current.

### 3. Set products per retailer, with exceptions

Chains decide what to carry at the chain level. So set the products once per retailer, and every store of that retailer follows. Then handle the few exceptions store by store.

That same brand, in 7 chains with 6 products, sets 42 boxes. When a chain adds a flavor, it's one tick, not hundreds.

![The Products page in ConvertCPG Store Locator: products in rows, retailers in columns, with a tick where a retailer sells the product](/assets/blog/show-which-stores-carry-each-product/admin-products.webp)

This is how our app works. On the Products page you tick which retailers sell each product. A single store that sells something different gets its own list, set in its row of the upload file.

## Where the product list comes from

You probably have it already, spread across a few places:

- **Your broker or distributor.** They can usually tell you which of your items each chain authorized.
- **The retailer.** Many retailers share item and store data with their vendors. Your buyer can point you to it.
- **Your own sales team or spreadsheets.** Start with what you know, and correct it when shoppers or reps tell you otherwise.

Keep one sheet as the source of truth: retailer, product, carried yes or no. Update it when a chain adds or drops an item, then update the finder.

## Put the answer on the product page

Shoppers often decide on a product page, not on your Where to buy page. Two things help:

- **List the retailers that carry this product,** right on the product page. In our app that's the "Find it at" block, under the product details.
- **Add a button to find a store nearby.** It takes the shopper to your store finder.

![A product page with "Find it in stores at" listing five retailers and a "Find a store near me" button](/assets/blog/show-which-stores-carry-each-product/find-it-at.webp)

If your locator can't do this, at least add a line under the buy button: "Also at Kroger and CVS. Find a store." with a link to your Where to buy page.

## Keep it honest

- **Carried isn't the same as in stock.** A list shows which stores carry a product, not what's on the shelf today. Say so on the page: "Call ahead if it's a long drive."
- **Remove stores that stop carrying you.** A stale finder costs more trust than no finder.
- **Check a few searches every month.** Pick three ZIP codes and three products and make sure the answers are still right.

If you don't have a Where to buy page yet, start with [how to add one to Shopify](/blog/where-to-buy-page-shopify/).

[See ConvertCPG Store Locator on the Shopify App Store](https://apps.shopify.com/convertcpg-where-to-buy?utm_source=convertcpg.com&utm_medium=blog&utm_campaign=show-which-stores-carry-each-product)
