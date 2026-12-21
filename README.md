# Slug Plate

Free food and cheap eats inside UC Santa Cruz and the city of Santa Cruz, day by day, on a map. Anything outside the campus and city boundary is left out on purpose.

An independent project, not run by or affiliated with UC Santa Cruz.

## Changing a listing

1. Edit the `P` list in `src/index.src.html`. Each place has its address, coordinates, hours and source link.
2. Run `python build.py`. It writes `index.html`, which is the whole site.
3. Commit and push. GitHub Pages updates by itself.

In `s`, `on` holds exact confirmed dates and `d` holds weekdays (0 is Sunday). `from` and `not` limit the dates.

## Where the information comes from

Checked online on December 21, 2026. Nobody phoned or visited, so confirm before you go.

- Campus: [UCSC Basic Needs](https://basicneeds.ucsc.edu/food-security/on-campus/)
- Food distributions: [Second Harvest Food Bank Santa Cruz County](https://www.thefoodbank.org/food-distribution-nutrition-education-locations-times/), December 2026 calendar. January dates repeat December's weekly pattern until the new calendar is out.
- Everything else: the source link on each listing

City and campus boundaries © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright), ODbL. Streets and water: US Census Bureau TIGER.
