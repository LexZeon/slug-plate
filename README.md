# Slug Plate

**https://lexzeon.github.io/slug-plate/**

Free food and cheap eats inside UC Santa Cruz and the city of Santa Cruz, day by day, on a map. Anything outside the campus and city boundary is left out on purpose.

An independent project, not run by or affiliated with UC Santa Cruz.

## Credits

- **[Wonka](https://github.com/Wonka15)**: the idea and the prompt
- **[LexZeon](https://github.com/LexZeon)**: ran the AI and keeps the site up
- **Claude**, by Anthropic: built it
- **Niko**, the Discord bot: asked what the boundary should be

Slug Plate is open source. Future developers are welcome to revise it, fix it, or make one for their own town.

## Changing it

There is nothing to install or build. The site is `index.html` plus `map.js`.

1. Fork this repository and make a branch. Collaborators can branch right here.
2. Edit `index.html`. On GitHub, the pencil icon does this in the browser.
3. To see your change, turn on Pages in your fork: Settings, Pages, pick your branch, Save. Your copy opens at `your-name.github.io/slug-plate`. This works from a phone or tablet.
4. Open a pull request here. Once it is merged, the site updates by itself.

Using an AI to help? [AGENTS.md](AGENTS.md) tells it how the project works. If your AI cannot open the repository, paste that file into the chat first.

Places are in the list called `P`. Each one has its address, coordinates, hours and source link. In `s`, `on` holds exact confirmed dates and `d` holds weekdays (0 is Sunday). `from` and `not` limit the dates. A place outside the boundary is dropped automatically.

Please link a source for every place you add or change. A wrong time sends someone hungry across town.

## Keeping it true

Listings expire. A weekly pattern shows only for a set number of days after it was last checked: 31 for food bank sites, 45 for listings with a weak source, 90 for the rest. After that it disappears from the list and the map until someone checks it again.

- `CHECKED` in `index.html` is the date everything was last checked. To confirm a single place, give it its own date: `c:'2027-01-05'`.
- `keep` on a place overrides how many days it lasts.
- Every Monday, `check_sources.py` runs on GitHub and opens an issue when the food bank posts a new calendar, the UCSC page changes, a source link breaks, or a check is overdue. It never changes a listing.
- After updating the listings, put the new values in `sources.json`. The issue closes itself at the next check.

## Where the information comes from

Checked online on December 21, 2026. Nobody phoned or visited, so confirm before you go.

- Campus: [UCSC Basic Needs](https://basicneeds.ucsc.edu/food-security/on-campus/)
- Food distributions: [Second Harvest Food Bank Santa Cruz County](https://www.thefoodbank.org/food-distribution-nutrition-education-locations-times/), December 2026 calendar. January dates repeat December's weekly pattern until the new calendar is out.
- Everything else: the source link on each listing

## License

The code is under the [MIT License](LICENSE).

The map data in `map.js` is not covered by it. The city and campus boundaries are © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright) and stay under the Open Database License (ODbL) 1.0. Streets and water come from US Census Bureau TIGER data, which is in the public domain.
