# How to sort a list of websites by traffic from one country

You have a list of leads, link offers or competitors, and you want to know which of the websites really get visitors from the country you sell in.

## A free way for a few websites

Google publishes how popular websites are in each country in the [Chrome UX Report](https://developer.chrome.com/docs/crux). The [crux-top-lists](https://github.com/zakird/crux-top-lists) archive has it as plain files.

1. Open the folder `data/country` and choose your country, for example `us`.
2. Download the newest file and search it for the address, for example `https://www.example.com`.
3. The number is a band: 10000 means that the site is among the 10,000 most popular in that country. A small number is better.

A site that is missing is usually very small, new or renamed. A band is not a number of visits, and bands of two countries can't be compared directly.

## For a long list

Our tool, [Website Traffic Checker by Country, Bulk Estimates](https://apify.com/damozop/website-traffic-by-country), turns three months of these bands into an estimate of monthly visits from the country you choose. It costs $1 per 1,000 websites with an estimate, and websites without one are free.

This is its result for ten New York restaurants, with visits from the United States, November 2026 ([input](input.json), [full result](result.json)):

| Website | Estimated visits a month | Range | Share from the US |
|---|---|---|---|
| katzsdelicatessen.com | 1,000,000 | 200,000 to 3,600,000 | 89 % |
| levainbakery.com | 1,000,000 | 200,000 to 3,600,000 | 87 % |
| peterluger.com | 220,000 | 44,000 to 790,000 | 73 % |
| juniorscheesecake.com | 170,000 | 33,000 to 600,000 | 89 % |
| joespizzanyc.com | 93,000 | 19,000 to 340,000 | 71 % |
| carbonenewyork.com | 93,000 | 19,000 to 340,000 | 79 % |
| gramercytavern.com | 93,000 | 19,000 to 340,000 | 74 % |
| russanddaughters.com | 56,000 | 11,000 to 200,000 | 83 % |
| lilianewyork.com | 42,000 | 8,400 to 150,000 | 100 % |
| lombardis.com | 27,000 | 5,500 to 99,000 | 100 % |

These are estimates. In our test on 387 US government domains, 72 % were within 3 times the real number. Use them to tell big from small, not as exact figures.

## From result to call list

[call_list.py](call_list.py) keeps websites with enough visits and a mostly local audience. No extra packages are needed.

```
python3 call_list.py result.json 50000 80
```

```
katzsdelicatessen.com          1,000,000   (200,000 to 3,600,000)   89% United States
levainbakery.com               1,000,000   (200,000 to 3,600,000)   87% United States
juniorscheesecake.com            170,000   (33,000 to 600,000)   89% United States
russanddaughters.com              56,000   (11,000 to 200,000)   83% United States
```

## Who makes this

The tool is ours and costs money to use. The tool and this page are made by AI under the supervision of the owner. Traffic data are our own calculation based on the Chrome UX Report by Google (CC BY 4.0).
