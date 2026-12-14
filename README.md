# RVCE in 3D

**Live deployment** · [https://rvce-3d-map.vercel.app](https://rvce-3d-map.vercel.app)

[Run locally](#run-locally) · [Update the map](#update-the-map)

Explore R. V. College of Engineering in Bengaluru from above or at street level. Search for a department, preview a walk between buildings, or switch to a flat map to see how the campus fits together.

## Try it out

1. Search for **Aeroplane** to fly to the display aircraft beside the Administration Building. The selected landmark appears in gold.
2. Open **Directions**, choose **Display Aircraft** as the start and **New Library** as the destination, then select **Preview** to follow the route.
3. Select **Walk** to explore at eye level. On desktop, use **W A S D** to move, drag to look around, and press **Esc** to exit. On a phone, use the on-screen joystick and drag to look around.

Use the category filters to find academic buildings, hostels, food and sports facilities. The time control lets you compare the same view in daylight, at sunset or at night and simulate different weather conditions.

## Run locally

Install Node.js 24 and npm. The app runs in a WebGL-capable browser and needs no API key or database.

```sh
git clone https://github.com/akashbha/rvce-3d-map.git
cd rvce-3d-map
npm ci
npm run build
```

Open `dist/index.html` from your local project folder after building. The build bundles the map, Three.js and application code into one HTML file. You can copy that file to another computer for offline exploration. For live GPS guidance, use the HTTPS site and grant location permission.

## Project structure

| File | Purpose |
| --- | --- |
| [src/campus.mjs](src/campus.mjs) | Three.js scene, embedded map data, camera movement, search and route calculation |
| [src/wrapper.html](src/wrapper.html) | Page layout, navigation controls and Navy + Gold styles |
| [tools/rvce.osm](tools/rvce.osm) | OpenStreetMap snapshot used to generate the campus layout |
| [tools/generate_map.py](tools/generate_map.py) | Converts map features to local coordinates and updates the embedded data |
| [build.mjs](build.mjs) | Uses esbuild to bundle the JavaScript and insert it into the HTML template |
| [vercel.json](vercel.json) | Production build command and output directory |

## Update the map

For changes to the interface, camera or 3D models, edit the files in `src/` and run `npm run build` again.

For changes to building footprints, paths or place names, update the map snapshot or the conversion rules. Run the following commands from the project root with Python 3 installed.

```sh
python tools/generate_map.py
git diff --stat
npm run build
```

The generator replaces the embedded `const data` line in `src/campus.mjs`. Keep custom map corrections in the generator so they survive regeneration. Review the affected locations in the rebuilt map, then commit the updated source and any changed inputs together.

## Deployment

Vercel builds pushes to `main` with `npm run build` and serves `dist/`. The production build uses the checked-in map data, so Python is only needed when regenerating it. Git ignores generated builds, local dependencies and Vercel account settings.

## Map data and accuracy

Map data © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright), available under the [Open Database License](https://opendatacommons.org/licenses/odbl/1-0/).

Building heights, façades, landscaping and the aircraft model are approximate. Routes follow the mapped paths and may miss recent construction, closures or entrance changes.
