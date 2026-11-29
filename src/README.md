# How this site is built

- `template.html`: page layout and styles (cover, must haves, weather, trains, hotels, credits)
- `build.py`: the day by day itinerary data; renders the days into the template
- `credits.json`: Wikimedia Commons photo credits

To rebuild: copy the `img` folder next to these files, run `python3 build.py`, and copy the new `index.html` to the repo root.
