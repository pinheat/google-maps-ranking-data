#!/usr/bin/env python3
# SPDX-License-Identifier: CC0-1.0
"""Recompute the numbers in README.md from the CSV files, and stop if one differs.

    python3 verify.py

Python 3 standard library. Nothing is downloaded.
"""
import csv
import re
from pathlib import Path
from statistics import median_low

HERE = Path(__file__).parent
README = " ".join((HERE / "README.md").read_text(encoding="utf-8").split())


def load(name):
    with open(HERE / "data" / name, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def check(text):
    """The sentence, with the number just computed in it, must be in the README."""
    assert text in README, f"not in README: {text}"
    print("ok ", text)


def pct(x):
    return int(x + 0.5)  # half goes up


def near(rows, column):
    """Radius file: % over all searches at one distance. Every share stands for 8 searches."""
    return 100 * sum(float(r[column]) for r in rows) / len(rows)


def moved(rows, what, d):
    """Changes file: % over all comparisons at one distance, each row weighted by its number of comparisons."""
    used = [(int(r[f"compared_{d}mi"]), r[f"{what}_{d}mi"]) for r in rows if r[f"{what}_{d}mi"]]
    return 100 * sum(n * float(v) for n, v in used) / sum(n for n, _ in used)


radius = load("google-maps-ranking-radius-study.csv")
changes = load("google-maps-ranking-changes-by-location.csv")
repeats = load("google-maps-repeat-searches.csv")
sites = load("businesses-without-websites.csv")
cities = load("businesses-without-websites-by-city.csv")
closer = load("closer-or-more-reviews.csv")
closer_trades = load("closer-or-more-reviews-by-trade.csv")
fewer = load("fewer-reviews-rank-higher.csv")
ratings = load("google-ratings-by-trade.csv")
stars = load("higher-rating-ranks-higher.csv")
answers = load("google-maps-answer-checks.csv")
odd_spots = load("google-maps-odd-spots-again.csv")
main = [r for r in radius if r["in_main_analysis"] == "true"]

# The files themselves.
assert len(radius) == 500 and len(main) == len(changes) == len(repeats) == 464
for key in ("category", "city", "miles_from_downtown"):
    assert [r[key] for r in main] == [r[key] for r in changes] == [r[key] for r in repeats], "rows of the files do not line up"
for column in [*radius[0], *changes[0], *repeats[0], *sites[0], *cities[0], *closer[0], *closer_trades[0], *fewer[0], *ratings[0], *stars[0], *answers[0], *odd_spots[0]]:
    name = "`" + re.sub(r"_[\d.]+mi$", "_{d}mi", column) + "`"
    assert name in README, f"column not described: {name}"

# How far a top-3 ranking reaches.
held = [float(r["top3_radius_mi"]) for r in main if r["top3_radius_mi"]]
check(f"keeps that place for {median_low(held)} miles")
check(f"in the top 3 in {pct(near(main, 'top3_share_1mi'))}% of searches. Two miles away it was {near(main, 'top3_share_2mi'):.1f}%")
assert near(main, "top3_share_4mi") == near(main, "top3_share_8mi") == 0
check(f"{pct(100 * (1 - len(held) / len(main)))}% of businesses were not in the top 3 even")
many = [r for r in main if int(r["google_reviews"]) >= 280]
few = [r for r in main if int(r["google_reviews"]) <= 8]
assert len(many) == len(few) == 116  # a quarter of the 464 each
check(f"one mile away in {pct(near(many, 'top3_share_1mi'))}% of searches, those with 8 or fewer in {pct(near(few, 'top3_share_1mi'))}%")

# How much the top 3 changes.
check(f"different top 3 in {pct(100 - moved(changes, 'same_top3_share', '0.1'))}% of searches")
again = [r["repeat_shared_of_3"] for r in changes if r["repeat_shared_of_3"]]
check(f"different top 3 in {pct(100 - 100 * again.count('3') / len(again))}%.")
now = [r["repeat_shared_of_3"] for r in repeats]
check(f"different top 3 in {pct(100 - 100 * now.count('3') / len(now))}% of {len(now)} repeats")
check(f"different in {pct(100 - moved(changes, 'same_top3_share', '0.5'))}% of searches. One mile away it was "
      f"{100 - moved(changes, 'same_top3_share', '1'):.1f}%, and in {pct(moved(changes, 'no_business_shared', '1'))}% not one")
first = [c for m, c in zip(main, changes) if m["rank_at_own_pin"] == "1"]
check(f"still #1 in {pct(moved(first, 'same_first_share', '0.1'))}% of searches a tenth of a mile away, "
      f"and in {pct(moved(first, 'same_first_share', '0.5'))}% half a mile away")
kept = sum(round(int(c["compared_1mi"]) * float(c["same_first_share_1mi"])) for c in first if c["same_first_share_1mi"])
check(f"From this file you get {pct(moved(first, 'same_first_share', '1'))}% ({kept} of {sum(int(c['compared_1mi']) for c in first):,})")

# 95% range of the 65%: redraw the 100 trade and city groups 2,000 times (the study's own generator and seed).
groups = {}
for r in changes:
    n = int(r["compared_0.1mi"])
    g = groups.setdefault((r["category"], r["city"]), [0, 0])
    g[0] += n
    g[1] += n - round(n * float(r["same_top3_share_0.1mi"] or 0))
groups, seed, draws = list(groups.values()), 7, []
for _ in range(2000):
    n = hits = 0
    for _ in groups:
        seed = seed * 48271 % 2147483647
        g = groups[int(seed / 2147483647 * len(groups))]
        n, hits = n + g[0], hits + g[1]
    draws.append(100 * hits / n)
draws.sort()
check(f"95% range of {pct(draws[50])}% to {pct(draws[1949])}%")

# Closer, or more reviews.
def pair(run, far, reviews):
    row, = [r for r in closer if (r["run"], r["distance_of_farther_business"], r["reviews_of_farther_business"]) == (run, far, reviews)]
    return int(row["pairs"]), float(row["farther_ranks_higher_percent"])


assert (len(closer), len(closer_trades), len(fewer)) == (24, 240, 22)
for r in closer:  # the ten trades add up to the row for all
    parts = [t for t in closer_trades if all(t[k] == r[k] for k in ("run", "distance_of_farther_business", "reviews_of_farther_business"))]
    assert len(parts) == 10 and sum(int(t["pairs"]) for t in parts) == int(r["pairs"]), f"trades do not add up: {r}"
for run in ("main", "scan setting"):
    every, *trades = [r for r in fewer if r["run"] == run]
    assert every["trade"] == "all" and sum(int(r["pairs"]) for r in trades) == int(every["pairs"])
check(f"ranked higher in {pct(float(every['fewer_reviews_ranks_higher_percent']))}% of {int(every['pairs']):,} pairs, "
      f"and in {pct(float(every['of_those_closer_percent']))}% of those cases")
check(f"ten times the reviews or more won {pct(pair('scan setting', 'up to 1.5 times', '10 times or more')[1])}% of the pairs")
n, won = pair("scan setting", "3 times or more", "10 times or more")
check(f"ten times the reviews or more still lost in {pct(100 - won)}% of {n:,} pairs")
n, won = pair("main", "3 times or more", "10 times or more")
check(f"it was {pct(100 - won)}% of {n:,} pairs")

# Ratings, and what they do for the rank.
def share(rows, wanted, column="businesses"):
    return pct(100 * sum(int(r[column]) for r in rows if wanted(float(r["google_rating"]))) / sum(int(r[column]) for r in rows))


def higher(pairs, difference):
    row, = [r for r in stars if (r["run"], r["pairs_compared"], r["rating_difference"]) == ("main", pairs, difference)]
    return pct(float(row["higher_rated_ranks_higher_percent"])), int(row["pairs"])


assert (len(ratings), len(stars)) == (387, 20)
rated = [r for r in ratings if r["trade"] == "all" and r["google_rating"]]
count = sum(int(r["businesses"]) for r in rated)
twice = sum(int(r["businesses"]) for r in ratings if r["trade"] != "all" and r["google_rating"]) - count
check(f"{twice} rated businesses came up in two trades")
each = [float(r["google_rating"]) for r in rated for _ in range(int(r["businesses"]))]
check(f"The median Google rating is {median_low(each)} stars")
check(f"{count:,} rated businesses, each once: {share(rated, lambda x: x > 4.5)}% show more than 4.5 stars and "
      f"{share(rated, lambda x: x < 4.5)}% show less. The average is {sum(each) / count:.2f}")
check(f"{share(rated, lambda x: x == 5)}% show a perfect 5.0: {share(rated, lambda x: x == 5, 'with_1_to_9_reviews')}% of those with "
      f"fewer than 10 reviews, {share(rated, lambda x: x == 5, 'with_200_or_more')}% of those with 200 or more")
won, n = higher("all pairs", "any")
check(f"ranked higher in {won}% of {n:,} pairs")
check(f"it was {higher('similar distance and reviews', '0.1 to 0.3')[0]}% when the ratings were up to 0.3 apart and "
      f"{higher('similar distance and reviews', '0.4 or more')[0]}% when they were 0.4 or more apart")

# Listings without a website.
def total(rows, column):
    return sum(int(r[column]) for r in rows)


def no_site(trade):
    rows = [r for r in sites if r["category"] == trade]
    return pct(100 * total(rows, "no_website") / total(rows, "listings"))


assert len(sites) == 50 and len(cities) == 10
for column in ("listings", "no_website", "social_page_instead"):
    assert total(sites, column) == total(cities, column), "the two website files do not add up to the same"
none, listings = total(sites, "no_website"), total(sites, "listings")
check(f"{none} of {listings:,} listings ({pct(100 * none / listings)}%) had no website. Another {total(sites, 'social_page_instead')} linked")
check(f"It was {no_site('auto repair')}% of the auto repair shops and {no_site('personal injury lawyer')}% of the personal injury law firms.")

# Empty, far and odd answers.
def odd(setting):
    rows = [r for r in answers if r["setting"] == setting]
    near_ones = [r for r in rows if int(r["close_lists_compared"])]
    far = [r for r in rows if int(r["top10_with_position"]) and 2 * int(r["top10_over_50_miles"]) >= int(r["top10_with_position"])]
    return len(rows), sum(r["businesses_returned"] == "0" for r in rows), len(far), len(near_ones), sum(int(r["metro_wide_list"]) for r in near_ones)


def wide(kind):
    rows = [r for r in odd_spots if (r["spot_kind"] == "ordinary") == (kind == "ordinary")]
    return sum(int(r["metro_wide_list"]) for r in rows), len(rows), len({r["spot"] for r in rows})


n, empty, far, compared, metro = odd("scan")
check(f"{empty} of {n:,} Google Maps searches came back empty, and in {far} was half of the top 10 more than 50 miles away.")
check(f"Of the {compared:,} lists we could compare with others asked for close by, {metro} covered the metro area")
check(f"narrower setting it was {odd('narrow')[4]} of {odd('narrow')[3]:,}.")
assert wide("odd")[2] == 5
check(f"{wide('odd')[0]} of {wide('odd')[1]} answers were metro-wide. At {wide('ordinary')[2]} other spots it was {wide('ordinary')[0]} of {wide('ordinary')[1]}.")
assert len(list((HERE / "data").glob("*.csv"))) == 12 and "Twelve CSV files" in README

# The table by trade, without its two review columns.
for trade in sorted({r["category"] for r in main}):
    rows = [r for r in main if r["category"] == trade]
    same = moved([r for r in changes if r["category"] == trade], "same_top3_share", "0.1")
    check(f"| {trade.capitalize()} | {len(rows)} | {pct(near(rows, 'top3_share_1mi'))}% | {pct(same)}% |")
    line = next(x for x in README.split(" | | ") if x.startswith(f"{trade.capitalize()} | {len(rows)} |"))
    assert line.split(" | ")[6].startswith(f"{no_site(trade)}%"), f"no website, {trade}: {no_site(trade)}%"

print("\nAll numbers above match README.md.")
