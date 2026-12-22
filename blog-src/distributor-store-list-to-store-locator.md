---
title: "Turn your distributor's store list into a store locator"
seo_title: "Turn a distributor store list into a store locator"
slug: distributor-store-list-to-store-locator
description: "Got a spreadsheet of stores from your distributor or broker? How to clean it into a list any store locator can use, with a free template file."
date: 2026-12-22
cluster: "Store locators"
tags: [store locator, store list, door list, csv, cpg, distributors]
draft: false
---

A distributor or broker store list is almost ready for a store locator, but not quite. You need one row per store, with the chain name, a full street address, city, state, ZIP code and country in separate columns, and no duplicates, warehouses or closed stores. Clean those few things, save the file as CSV, and any store locator can read it. Below is how, with a [free template file](/assets/blog/distributor-store-list-to-store-locator/store-list-template.csv) to copy your stores into.

## What you probably have

Store lists for a CPG brand come from a few places, and they rarely look alike:

- **Your distributor's report** of which stores ordered your products.
- **Your broker's list of authorized stores,** sometimes called a door list.
- **A retailer's list** of the stores that will carry you, from your buyer.
- **Your own sheet,** built up by hand over the years.

Each one has its own columns, its own spelling of each chain, and its own gaps. Here's what to fix.

## The columns a store locator needs

| Column | What goes in it | Example |
|---|---|---|
| store_name | The name shoppers see | Fernbrook Grocers #412 |
| retailer | The chain. Same spelling every time | Fernbrook Grocers |
| address1 | Street address only | 1111 W 6th St |
| address2 | Suite or unit, if any | Suite 100 |
| city | City | Austin |
| region | State or province | TX |
| postal_code | ZIP or postal code | 78703 |
| country | Country | US |
| phone | Store phone, if you have it | 512-555-0142 |

The template has these columns plus two our app uses: store_label (a short store number or area) and visible (Yes to show the store). Other apps call the columns by different names, but the same data goes in them.

## Six fixes that matter most

**1. Split the address.** If the whole address sits in one cell ("1111 W 6th St, Austin, TX 78703"), split it into street, city, state and ZIP. In Excel or Google Sheets, Text to Columns on the commas gets you most of the way. Check the rows with a suite number by hand.

**2. Keep the zeros in ZIP codes.** Spreadsheets treat ZIP codes as numbers and drop the leading zero, so 07030 in New Jersey becomes 7030. That ZIP doesn't exist, and the store lands in the wrong place or nowhere. Format the ZIP column as text before you paste, and check any ZIP shorter than five digits.

**3. One spelling per chain.** "Hucks # 267" and "Huck's #267" are the same chain. Pick one name for the retailer column and keep each store's own number in the store name or label. This matters most if your locator sets products per chain: three spellings means three chains to set up.

**4. Remove duplicates.** Sort by address and ZIP code and look for repeats. Some reports list a store more than once. When we moved one brand's 1,528-row list, 106 rows were exact duplicates.

**5. Take out what isn't a store.** Distribution centers, warehouses, head offices and closed stores can show up in distributor reports. A shopper can't buy anything at a warehouse. If you're not sure, search the address.

**6. Fill the blanks.** An empty country or ZIP code is the most common reason a store won't land on a map. In that same 1,528-row list, the country was blank on 659 rows.

## Save it the right way

- **Save as CSV.** In Excel, choose File > Save As and pick "CSV UTF-8 (Comma delimited)". In Google Sheets, File > Download > Comma-separated values. In Numbers, File > Export To > CSV.
- **Upload 20 rows first.** Check they land where they should on the map, then upload the rest.
- **Keep your clean copy.** Next time the distributor sends a new list, you only need to compare and add the new stores.

## Load it into your store locator

Most store locator apps take a CSV upload. In ConvertCPG Store Locator, go to Upload stores and drop the file. We check every row before anything is saved and show you what we found: rows we'll skip and why, rows to double-check, and any columns we don't use. Then each store is placed on the map from its address. Stores in the US, Canada and Mexico need no coordinates.

After that, set which products each retailer carries, so shoppers only see stores that stock what they want. We covered that in [how to show which stores carry each product](/blog/show-which-stores-carry-each-product/).

## Keep it current

Store lists go stale. Chains open and close stores, and they add and drop items. Ask for a fresh list every quarter, or when a chain changes what it carries, and update your locator the same week. Many apps, ours included, let you download your current stores, edit them, and upload the file again to update them in place.

[Download the free store list template (CSV)](/assets/blog/distributor-store-list-to-store-locator/store-list-template.csv)

[See ConvertCPG Store Locator on the Shopify App Store](https://apps.shopify.com/convertcpg-where-to-buy?utm_source=convertcpg.com&utm_medium=blog&utm_campaign=distributor-store-list-to-store-locator)
