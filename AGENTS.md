# Working on Slug Plate

Instructions for any AI helping with this project. If you are a person using a chat app that cannot open the repository, paste this file into the chat first, then the part of `index.html` you want to change.

## What it is

A one-page site that shows free and cheap food inside UC Santa Cruz and the city of Santa Cruz, for students deciding where to eat today. It is live at https://lexzeon.github.io/slug-plate/ and hosted on GitHub Pages from the `main` branch.

## Files

| File | What it does |
| --- | --- |
| `index.html` | The whole site: styles, text, listings and code |
| `map.js` | Map outlines and the boundary. Generated data, do not edit by hand |
| `check_sources.py` | Runs every Monday on GitHub and opens an issue when a source changes |
| `sources.json` | The last calendar link and page date that were read |
| `.github/workflows/check-sources.yml` | The schedule for that check |

Plain HTML, CSS and JavaScript. No framework, no packages, no build step. Keep it that way.

## Rules that do not bend

1. **Stay inside the line.** Only the UCSC campus and the city of Santa Cruz. Capitola, Live Oak, Aptos, Scotts Valley and Watsonville are out, even when the mailing address says Santa Cruz. The code drops any place whose coordinates fall outside the boundary. Do not loosen that check.
2. **Never invent food information.** No guessed hours, prices, addresses, phone numbers or coordinates. If you cannot open web pages, say so and ask the person for the source.
3. **Every place needs a source link** in `u`, and that page has to state the hours or the deal. Prefer the place's own site.
4. **Say what is uncertain** in `x`, in plain words. "Call first" is better than a confident wrong time.
5. **Only change a checked date after reading the source again.** Moving `CHECKED` forward without checking puts old hours back on the site as if they were current.
6. **No private information.** Do not add personal names, emails, keys or passwords. The repository is public.
7. Do not present this as an official UCSC site.

## Adding or changing a place

Places are in the array `P` in `index.html`. Example:

```js
{id:'upper',k:'deal',a:'city',n:'Upper Crust Pizza',w:'$7.95 cheese slice with bottomless drink',ad:'2415 Mission St',ll:[36.96095,-122.04859],u:'https://www.uppercrustsc.com/menu',s:[{d:[0,1,2,3,4,5,6],t:['10:00','16:00']}]},
```

| Key | Meaning |
| --- | --- |
| `id` | Short unique name |
| `k` | `'free'` or `'deal'` |
| `a` | `'campus'` or `'city'` |
| `n`, `w`, `ad` | Name, what you get, address |
| `ll` | `[latitude, longitude]` |
| `u` | Source link. Required |
| `h` | Link for the hours, when they are on another page. Optional |
| `ph`, `x` | Phone, note. Optional |
| `s` | When it is open, see below |
| `c` | Date this place was last checked, if later than `CHECKED`. Optional |
| `weak` | `1` when the source is second-hand or sources disagree. Optional |
| `keep` | Days the listing lasts after its check, instead of the default. Optional |

Each entry in `s` is one time slot:

- `t:['10:00','16:00']` in 24-hour Santa Cruz time. Use `null` as the second value when no end time is published.
- `d:[1,3]` repeats on weekdays, where 0 is Sunday.
- `on:D('21 28')` is for exact dates printed in a calendar. `D` covers December 2026 only. For other months write full dates: `on:['2027-01-04','2027-01-11']`.
- `from:'2027-01-11'` starts a pattern on a date. `not:['2026-12-25']` skips dates.

Weekly patterns expire 31 days after the last check for food bank sites, 45 for weak sources and 90 for the rest. Exact dates do not expire.

## When the food bank posts a new calendar

1. Open the new PDF from the food bank page linked in `FB`. Use the North County pages.
2. For each food bank place, replace the dates in `on` with the ones printed. Remove the pattern slot for that month.
3. Skip sites outside the line, such as Grey Bears.
4. The note about the January calendar is in the function `note`. Update or remove it.
5. Update `CHECKED`, or `c` on the places you checked, and the link in `sources.json`.

## Keeping it running

The site stays online by itself, but the listings need a person. If nobody checks anything after December 21, 2026, they disappear in this order:

| Last day shown | What goes |
| --- | --- |
| January 21, 2027 | All food bank distributions |
| February 4, 2027 | Listings with a weak source |
| March 21, 2027 | Everything else. The list is empty except for the food hotline |

What keeps it going:

- **Every month:** read the new food bank calendar and follow the steps above.
- **When GitHub opens an issue called "Some listings need checking":** work through it. It is checked every Monday. Press Watch on the repository, or you may not hear about it.
- **Every quarter:** check the other listings against their sources, then move their dates.
- GitHub switches off the Monday check after 60 days without activity in the repository. Turn it back on in the Actions tab, under Check sources.

Any collaborator can merge a pull request, and merging to `main` updates the site in about a minute. There is no need to wait for LexZeon. Only the account that owns the repository can invite people or transfer it. A transfer changes the site's address, and the old one does not redirect.

## How the site should sound and look

- Plain, friendly, short. The reader may be hungry and on a phone.
- Someone who needs free food should never feel judged for it.
- Redwood green, banana slug yellow, coral for cheap deals. Fonts are Gabarito and Atkinson Hyperlegible. No emoji as icons.
- Readable in light and dark mode, and at 360 px wide with no sideways scrolling.
- Escape anything a visitor types before showing it.

## Before you open a pull request

- The page opens with no errors in the console.
- Today's list, one later day, and the map pins all show.
- The new place appears on the map. If it does not, its coordinates are outside the line or swapped.
- The pull request says what changed and links the source.

If you are answering in a chat, do not rewrite the whole file. Give the exact lines to find and the exact lines to put in their place.
