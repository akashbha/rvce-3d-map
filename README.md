# RVCE in 3D

Interactive Three.js campus explorer for R. V. College of Engineering, Bengaluru.

Run npm ci followed by npm run build. Open dist/index.html in a browser.
The campus data and scene are in src/campus.mjs. The layout and styles are in src/wrapper.html.

Adapted from [IIT Kanpur in 3D by Nisarg Parashar](https://github.com/nisarg3176/iitk-3d-map).
Map data © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright) under ODbL.
Heights and facade details are illustrative.

## Map data

The editable scene includes the aircraft and Navy + Gold interface. To regenerate the embedded map from the included OpenStreetMap snapshot, run `python tools/generate_map.py` before building. This replaces the generated data line in src/campus.mjs. Vercel builds the checked-in scene directly with Node.js.
