# Google Maps ranking data: 500 US businesses, December 2026

How far a top-3 Google Maps ranking reaches, and how much the results change when the searcher moves. Measured by
[PinHeat](https://pinheat.com) with 28,500 Google Maps searches around 500 businesses in 10 trades and 10 US cities,
and 3,134 follow-up searches. Twelve CSV files, free to use under CC BY 4.0.

## What the data shows

**A top-3 ranking reaches about a quarter of a mile** ([study](https://pinheat.com/google-maps-ranking-radius-study))

- The median business that is in the Google Maps top 3 at its own address keeps that place for 0.25 miles (400 m).
- One mile away, a business was in the top 3 in 11% of searches. Two miles away it was 0.5%, and at four and eight miles 0%.
- 34% of businesses were not in the top 3 even when the search came from their own address.
- Businesses with 280 or more Google reviews were in the top 3 one mile away in 21% of searches, those with 8 or fewer in 4%.

**A two-minute walk changes the top 3 in about two of three searches** ([study](https://pinheat.com/google-maps-ranking-changes-by-location))

- A tenth of a mile (160 m) from an address, Google Maps showed a different top 3 in 65% of searches.
- The same search repeated on the same spot within a minute showed a different top 3 in 14%. A second run of that test, with
  the map setting PinHeat's scans use, showed a different top 3 in 17% of 464 repeats
  ([how accurate is PinHeat?](https://pinheat.com/how-accurate-is-pinheat)).
- Half a mile away the top 3 was different in 94% of searches. One mile away it was 98.5%, and in 60% not one business was the same.
- Businesses that were #1 at their own address were still #1 in 68% of searches a tenth of a mile away, and in 13% half a mile away.

**The top 3 has more reviews, but #1 usually doesn't have the most** ([study](https://pinheat.com/how-many-google-reviews))

- Across 26,690 searches, the median business at #1 to #3 had 113 Google reviews. At #4 to #10 it had 62.
- In 18% of searches, #1 had the most reviews of the top 10.
- 20% of the top-3 places went to businesses with fewer than 20 reviews.

**A business with fewer reviews that ranks higher is usually the closer one** ([study](https://pinheat.com/competitors-with-fewer-reviews-rank-higher))

- We compared the businesses of each top 10 two at a time. The one with fewer reviews ranked higher in 46% of 233,907 pairs,
  and in 79% of those cases it was the closer one to the searcher.
- About equally far away, ten times the reviews or more won 67% of the pairs.
- Three times as far away or more, ten times the reviews or more still lost in 72% of 12,530 pairs. In the larger run with
  the narrower map setting it was 68% of 45,529 pairs.

**The median Google rating is 4.8 stars, so 4.5 is below average** ([study](https://pinheat.com/average-google-rating))

- We counted 36,597 rated businesses, each once: 70% show more than 4.5 stars and 24% show less. The average is 4.61.
- 31% show a perfect 5.0: 67% of those with fewer than 10 reviews, 8% of those with 200 or more.
- The higher-rated of two businesses in the same top 10 ranked higher in 50% of 729,869 pairs. About equally far away
  with about as many reviews, it was 51% when the ratings were up to 0.3 apart and 56% when they were 0.4 or more apart.

**About 1 in 6 of the first 20 Google Maps results had no website** ([statistics by trade, reviews and city](https://pinheat.com/small-business-website-statistics))

- On December 11, 2026 we read the first 20 Google Maps results for 10 trades, searched from the downtowns of 10 US
  cities: 331 of 1,947 listings (17%) had no website. Another 15 linked to a social page instead.
- It was 44% of the auto repair shops and 1% of the personal injury law firms.
- These are the businesses Google shows first, not all businesses.

**We found no sign that Google's "poisoned" web results reach Google Maps rank grids** ([study](https://pinheat.com/poisoned-serps-google-maps))

- With the setting of PinHeat's scans, 0 of 5,700 Google Maps searches came back empty, and in 0 was half of the top 10 more than 50 miles away.
- Of the 1,700 lists we could compare with others asked for close by, 1 covered the metro area instead of the spot. In the
  narrower setting it was 4 of 17,317.
- We searched those five spots again, 40 times each: 19 of 200 answers were metro-wide. At 15 other spots it was 0 of 150.
- There are no searches from before September 2026, when the false web results began, so this can't show a before and after.

These are patterns in one month of data, not proof of cause.

### By trade

| Trade | Businesses | In the top 3 one mile away | Same top 3 after 0.1 mile | Median reviews, #1 to #3 | Median reviews, #4 to #10 | No website |
| --- | --- | --- | --- | --- | --- | --- |
| Roofer | 41 | 23% | 57% | 34 | 15 | 25% |
| Veterinarian | 47 | 22% | 54% | 286 | 117 | 10% |
| Plumber | 29 | 13% | 51% | 60 | 19 | 24% |
| Auto repair | 48 | 11% | 47% | 121 | 67 | 44% |
| Dentist | 50 | 11% | 32% | 334 | 182 | 13% |
| Personal injury lawyer | 50 | 10% | 26% | 143 | 88 | 1% |
| Gym | 50 | 10% | 51% | 147 | 78 | 10% |
| Hair salon | 50 | 6% | 20% | 116 | 80 | 20% |
| Coffee shop | 50 | 3% | 12% | 209 | 222 | 14% |
| Real estate agent | 49 | 3% | 13% | 30 | 20 | 10% |

The two review columns need the raw searches (see [What the files can't show](#what-the-files-cant-show)). The others
come from the CSV files.

## Files

| File | Rows | What it holds |
| --- | --- | --- |
| [data/google-maps-ranking-radius-study.csv](data/google-maps-ranking-radius-study.csv) | 500 | One row per business: profile facts, rank at its own address, how far its top 3 and top 10 reach |
| [data/google-maps-ranking-changes-by-location.csv](data/google-maps-ranking-changes-by-location.csv) | 464 | One row per address: how much of the top 3 is the same at 0.1 to 2 miles, and on a repeat |
| [data/google-maps-repeat-searches.csv](data/google-maps-repeat-searches.csv) | 464 | One row per address: the same search twice within a minute, with the map setting PinHeat's scans use |
| [data/closer-or-more-reviews.csv](data/closer-or-more-reviews.csv) | 24 | How often the farther business with more reviews ranks higher, by distance and by reviews |
| [data/closer-or-more-reviews-by-trade.csv](data/closer-or-more-reviews-by-trade.csv) | 240 | The same for each of the ten trades |
| [data/fewer-reviews-rank-higher.csv](data/fewer-reviews-rank-higher.csv) | 22 | How often the business with fewer reviews ranks higher, and how often it is the closer one, per trade |
| [data/google-ratings-by-trade.csv](data/google-ratings-by-trade.csv) | 387 | How many businesses show each rating, per trade and number of reviews |
| [data/higher-rating-ranks-higher.csv](data/higher-rating-ranks-higher.csv) | 20 | How often the higher-rated of two businesses ranks higher, by how far apart the ratings are |
| [data/google-maps-answer-checks.csv](data/google-maps-answer-checks.csv) | 34,200 | One row per search: was the answer empty, far away, or unlike the answers for spots close by |
| [data/google-maps-odd-spots-again.csv](data/google-maps-odd-spots-again.csv) | 350 | The five spots with a metro-wide list and 15 others, searched again on December 24 |
| [data/businesses-without-websites.csv](data/businesses-without-websites.csv) | 50 | Counts per trade and review count: listings checked, without a website, with a social page instead |
| [data/businesses-without-websites-by-city.csv](data/businesses-without-websites-by-city.csv) | 10 | The same counts per city |
| [verify.py](verify.py) | | Recomputes the numbers above from the files and compares them with this page |
| [CITATION.cff](CITATION.cff) | | How to cite the data |

The CSV files are the same as on pinheat.com
([radius](https://pinheat.com/research/google-maps-ranking-radius-study.csv),
[changes](https://pinheat.com/research/google-maps-ranking-changes-by-location.csv),
[repeats](https://pinheat.com/research/google-maps-repeat-searches.csv),
[closer or more reviews](https://pinheat.com/research/closer-or-more-reviews.csv),
[the same by trade](https://pinheat.com/research/closer-or-more-reviews-by-trade.csv),
[fewer reviews](https://pinheat.com/research/fewer-reviews-rank-higher.csv),
[ratings](https://pinheat.com/research/google-ratings-by-trade.csv),
[rating and rank](https://pinheat.com/research/higher-rating-ranks-higher.csv),
[answer checks](https://pinheat.com/research/google-maps-answer-checks.csv),
[odd spots again](https://pinheat.com/research/google-maps-odd-spots-again.csv),
[no website](https://pinheat.com/research/businesses-without-websites.csv),
[no website by city](https://pinheat.com/research/businesses-without-websites-by-city.csv)). Check the numbers yourself, with
Python 3 and nothing to install:

```sh
python3 verify.py
```

## Columns

`{d}` is the distance from the business in miles. An empty cell means "none" or "not measured", as described.

### google-maps-ranking-radius-study.csv

| Column | Meaning |
| --- | --- |
| `category` | The trade, and the exact words searched, such as `dentist` |
| `city` | The city whose downtown search the business was drawn from |
| `miles_from_downtown` | Distance from the downtown search point to the business's pin on Google Maps |
| `in_main_analysis` | `true` for the 464 businesses pinned within 3 miles of downtown. The 36 others, mostly plumbers and roofers who travel to their customers, are pinned farther out and left out of the findings |
| `google_reviews` | Number of Google reviews. 0 = none |
| `rating` | Google star rating, 1 to 5. Empty = no reviews |
| `photos` | Number of photos on the Google listing. Empty = not reported |
| `claimed` | `true` when the owner has claimed the listing |
| `has_website` | `true` when the listing links to a website. A link to a social page counts as `true` here |
| `rank_at_own_pin` | Rank for a search from the business's own pin, ads left out, or `not in top 100` |
| `top3_radius_mi` | The farthest ring where the business is in the top 3 in at least half of the eight directions, with every ring before it passing too. 0 = in the top 3 at its pin, but not at 0.1 miles. Empty = not in the top 3 at its pin |
| `top10_radius_mi` | The same for the top 10 |
| `farthest_top3_mi` | The farthest ring with the business in the top 3 in at least one direction. 0 = at its pin and nowhere else. Empty = nowhere |
| `top3_share_{d}mi` | Share of the eight searches at that distance with the business in the top 3, 0 to 1. `{d}` = 0.1, 0.25, 0.5, 1, 2, 4, 8 |
| `top10_share_{d}mi` | The same for the top 10 |

### google-maps-ranking-changes-by-location.csv

| Column | Meaning |
| --- | --- |
| `category`, `city`, `miles_from_downtown` | As above. Row n is the nth row of the other file with `in_main_analysis` = `true` |
| `repeat_shared_of_3` | Two searches from the address within a minute: how many of the top 3 businesses are in both, 0 to 3. Empty = one search returned fewer than three businesses |
| `repeat_same_first` | The same two searches: `true` when #1 was the same business |
| `compared_{d}mi` | Number of comparisons at that distance, up to 8: the search at the address against one search in each of eight directions. A pair counts when both searches returned three or more businesses. `{d}` = 0.1, 0.25, 0.5, 1, 2 |
| `same_top3_share_{d}mi` | Share of those comparisons with the same three businesses in the top 3, in any order |
| `no_business_shared_{d}mi` | Share with no top-3 business in common |
| `avg_shared_of_3_{d}mi` | Average number of top-3 businesses in common, 0 to 3 |
| `same_first_share_{d}mi` | Share with the same #1 |

For a figure over many rows, weight each share by its `compared_{d}mi`.

### google-maps-repeat-searches.csv

| Column | Meaning |
| --- | --- |
| `category`, `city`, `miles_from_downtown` | As above, with the rows in the same order as in the changes file |
| `repeat_shared_of_3`, `repeat_same_first` | As in the changes file, for the two searches of December 23, 2026 |
| `repeat_same_pin_color` | `true` when the business at that address was in the same group in both searches: #1 to #3, #4 to #10, lower, or not found |

### closer-or-more-reviews.csv and closer-or-more-reviews-by-trade.csv

Each row counts pairs of businesses from the same top 10 in which the farther business has more reviews.

| Column | Meaning |
| --- | --- |
| `run` | `main`: 26,690 searches around 500 businesses, businesses taken from the map on screen. `scan setting`: 5,700 searches around 100 businesses with the map setting of PinHeat's scans |
| `trade` | In the second file |
| `distance_of_farther_business` | How many times as far from the searcher as the closer one. 0.02 miles are added to both distances, so that a shop next door doesn't count as ten times as far |
| `reviews_of_farther_business` | How many times the reviews of the closer one |
| `pairs` | Number of pairs |
| `farther_ranks_higher_percent` | Share of those pairs with the farther business ranked higher, 0 to 100 |
| `range_low`, `range_high` | 95% range, from redraws of the trade and city groups. Only in the first file |

### fewer-reviews-rank-higher.csv

| Column | Meaning |
| --- | --- |
| `run` | As above |
| `trade` | `all` or one of the ten |
| `pairs` | Pairs of businesses from the same top 10 with different review counts |
| `fewer_reviews_ranks_higher_percent` | Share of those pairs in which the one with fewer reviews ranks higher, with `range_low` and `range_high` |
| `of_those_closer_percent` | Share of those cases in which it is the closer one, with `closer_range_low` and `closer_range_high` |
| `closer_when_it_ranks_lower_percent` | For comparison: how often it is the closer one when it ranks lower |

### google-ratings-by-trade.csv

Every business that stood in a top 10 of the December searches, counted once. 106 rated businesses came up in two trades:
they count in both, and once in `all`. Restaurants and hotels were not measured.

| Column | Meaning |
| --- | --- |
| `trade` | The trade searched, or `all` for the ten together |
| `google_rating` | The rating shown, 1.0 to 5.0. Empty = no reviews yet |
| `businesses` | Businesses with this rating |
| `with_1_to_9_reviews`, `with_10_to_49`, `with_50_to_199`, `with_200_or_more` | The same businesses by number of Google reviews |

### higher-rating-ranks-higher.csv

Two businesses with different ratings from the same top 10, compared two at a time.

| Column | Meaning |
| --- | --- |
| `run` | `main`, or `scan setting` for the smaller run with the map setting PinHeat's scans use |
| `pairs_compared` | `all pairs`, or `similar distance and reviews` for pairs about equally far away with about as many reviews |
| `rating_difference` | How far apart the two ratings are, in stars |
| `pairs` | Pairs compared |
| `higher_rated_ranks_higher_percent` | Share of these pairs in which the higher-rated business ranked higher. 50 = a coin toss |
| `range_low`, `range_high` | 95% range of that share |

### google-maps-answer-checks.csv

| Column | Meaning |
| --- | --- |
| `setting` | `scan` = as in PinHeat's scans: results may lie outside the visible map. `narrow` = businesses inside the visible map |
| `trade`, `city` | The exact words searched, and the city |
| `miles_from_business` | Distance of the searched spot from the business's own address |
| `businesses_returned` | How many businesses came back, up to 100. 0 = an empty answer |
| `top10_with_position` | How many of the top 10 have coordinates |
| `top10_over_50_miles` | How many of those lie over 50 miles from the searched spot |
| `top10_median_miles` | Median distance of the top 10 from the searched spot |
| `close_lists_compared` | Lists for spots within 0.3 miles, same trade and setting. 0 = fewer than two, so no comparison |
| `close_lists_median_miles` | The median of their `top10_median_miles` |
| `best_share_kept` | The largest share of the top 10 found in one of those lists, 0 to 1 |
| `trade_known_within_1_mile` | Businesses of the trade seen within a mile in any of the searches |
| `metro_wide_list` | 1 = median distance over 5 miles and at least four times that of the lists close by, with 20 or more businesses of the trade known within a mile |

### google-maps-odd-spots-again.csv

| Column | Meaning |
| --- | --- |
| `spot_kind` | `odd in December 11 data` = one of the five spots with a metro-wide list. `ordinary` = one of 15 others. All searches are for `real estate agent` |
| `spot` | A number for the spot |
| `city`, `setting` | As above. The setting is the one that gave the odd list |
| `places_mode` | `on` or `off`: an option of the data provider, tried as a possible cause |
| `search_no` | 1 to 20 for each spot and mode, 1 to 10 at the ordinary spots |
| `top10_median_miles` | As above |
| `top10_shared_with_december_11` | How many of the top 10 were also on the odd list of December 11. Empty at the ordinary spots |
| `metro_wide_list` | 1 = median distance over 2 miles and at least four times the usual one at that spot |

### businesses-without-websites.csv and businesses-without-websites-by-city.csv

| Column | Meaning |
| --- | --- |
| `category` | The trade, as above. All ten cities together |
| `google_reviews` | Group by number of Google reviews: `0`, `1 to 9`, `10 to 49`, `50 to 199`, `200 or more` |
| `city` | In the second file. All ten trades together |
| `listings` | Listings checked: the first 20 Google Maps results for the trade from the city's downtown. A business counts once per trade |
| `no_website` | Listings that show no website link |
| `social_page_instead` | Listings whose website link goes to Facebook, Instagram or Linktree. Not part of `no_website` |

There is no row per listing, and no table of trade by city by reviews: 61 of those 440 groups hold a single business.

## How it was measured

- **Sample.** 10 trades (dentist, plumber, personal injury lawyer, auto repair, hair salon, coffee shop, veterinarian,
  roofer, gym, real estate agent) in 10 cities (New York, Los Angeles, Chicago, Houston, Phoenix, Miami, Denver,
  Seattle, Atlanta, Boise). For each of the 100 pairs, 5 businesses were drawn at random from the first 20 Google Maps
  results downtown, and no business was drawn twice.
- **Searches.** 57 per business: one at its own pin and one in each of eight directions at 0.1, 0.25, 0.5, 1, 2, 4 and 8
  miles. The plain trade word, English, street-level map view (zoom 15), no signed-in user, results to position 100, ads
  left out. Collected through the DataForSEO Google Maps API on December 11 and 12, 2026.
- **Websites.** Counted on the 100 downtown searches of December 11 that the sample was drawn from, all first 20 results.
- **Repeats.** On December 22, 2026 each of the 464 addresses was searched three more times, with one more search a tenth
  of a mile away: 1,856 searches. The changes file holds the two that ran within a minute.
- **Repeats with the other map setting.** On December 23, 2026 each of the 464 addresses was searched twice more: 928 searches,
  the two of a pair at most 79 seconds apart. The searches in the radius and changes files took businesses from the map on screen
  (`search_this_area` on, the default of the API). These have it off, as in PinHeat's scans, so Google can add businesses from
  outside it. They ran at about 3 am New York time, the first repeats in mid-afternoon. The two results, 17% and 14%, are close
  enough to be chance.
- **Odd answers.** The answer checks use the 28,500 searches above and 5,700 more from the same two days with `search_this_area` off. On
  December 24, 2026 the five spots with a metro-wide list were searched 40 times each, half of them with the API's
  `search_places` off, and 15 other spots 10 times each. The option made no real difference: 11 of 100 answers were
  metro-wide with it, 8 of 100 without.
- **Range.** The 65% has a 95% range of 60% to 70%, from 2,000 redraws of the 100 trade and city groups.

- **Pairs.** Every two businesses in a full top 10 with different review counts. Listings without a review or without a
  position on the map are left out. Distance is a straight line from the spot of the search to the business.

## Limits

- US cities, mostly their central parts, and one search word per trade. Small towns and other countries were not measured.
- A few days in December 2026. Time of day and opening hours can change results.
- The businesses were drawn from those already ranking near downtown. They are not a census of all businesses.
- Google Maps results, not the map pack in Google Search, which is close but not identical. A signed-in user can see
  something else.
- Business names, addresses, coordinates and Google IDs are left out. The review count, rating and photo count are as
  Google showed them, so a row can still resemble a listing you know. Please don't use the files to single out a business.

## What the files can't show

These published numbers come from the raw searches. Those hold business names and IDs, so they are not public, and
`verify.py` can't check these numbers:

- Everything in [How many Google reviews you need](https://pinheat.com/how-many-google-reviews), and the two review
  columns in the table above.
- In [Businesses without websites](https://pinheat.com/businesses-without-websites): the share of top-3 places held by
  businesses without a website (58 of 300).
- In the [radius study](https://pinheat.com/google-maps-ranking-radius-study): the share of searches with the business at
  #11 to #100 or outside the first 100 away from its pin, the distance to the #1 result, the downtown ranks of the 36
  businesses left out, and the check of the map view.
- In the [changes study](https://pinheat.com/google-maps-ranking-changes-by-location): the second test of December 22
  (59%), the repeats after ten minutes and eleven days, the repeats within the main run, the number of different
  businesses around one address, and the comparison of distance with reviews. One figure looks different: a business
  that is #1 at its own address is still #1 in 6% of searches one mile away (88 of 1,560). From this file you get 5%
  (80 of 1,545), because it leaves out pairs in which a search returned fewer than three results.

For one trade or one city, or a question about the method: support@pinheat.com.

## Cite

> PinHeat (2026). Google Maps ranking data: 500 US businesses, December 2026.
> https://pinheat.com/google-maps-ranking-changes-by-location (files: https://github.com/pinheat/google-maps-ranking-data)

Please credit PinHeat and link to the study you use.

## About PinHeat

PinHeat is a Google Maps rank tracker (geo-grid) for agencies and local businesses: https://pinheat.com

- **White-label reports on every account, the free one included.** Your agency's name and logo go on the PDF and PNG of
  any scan and on the live page your client opens, in place of PinHeat's. That page's address stays pinheat.com.
  [White-label reports](https://pinheat.com/white-label-reports)
- **One-time packs, no subscription.** From $9 for 2,000 points, and points never expire. A 7×7 scan costs $0.14 to
  $0.22, depending on the pack. [Pricing](https://pinheat.com/pricing)
- **The same features on every pack:** grids from 3×3 to 15×15, ranks checked to #100, scheduled scans, CSV export,
  share links, API and MCP server.
- **Prospects:** up to 100 businesses in an area, with what each listing lacks, such as a website or reviews.
- **AI answers:** whether ChatGPT, Gemini and Google AI Mode name the business.
- **Free check without signup:** a 3×3 grid, 3 a day. [Free rank checker](https://pinheat.com/free-google-maps-rank-checker)

## License

Data and text: [CC BY 4.0](LICENSE). `verify.py`: [CC0](https://creativecommons.org/publicdomain/zero/1.0/), no credit needed.

Published by [PinHeat](https://pinheat.com), a geo-grid Google Maps rank tracker.
