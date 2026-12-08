# Evidence

Screenshots and a demonstration video showing the Project 01 water tank level control system running. This folder is for evidence of observed behaviour. It does not replace the automated tests in [`tests/`](../tests/).

## Contents

- [`tank-level-control/screenshots/`](tank-level-control/screenshots/): four dashboard screenshots with captions.
- [`tank-level-control/demonstration-video/`](tank-level-control/demonstration-video/): demonstration video of the dashboard.

## File naming

Use lowercase names with hyphens and no spaces, and a number prefix so files sort in order:

- `01-dashboard-overview.png`
- `03-level-trend-fill-drain-cycle.png`
- `tank-level-control-demo.mp4`

## What the evidence shows

Each screenshot or video should say, in the project README or in a caption, which behaviour it demonstrates, such as automatic fill and stop, alarms, setpoint changes, protections, trend graphs or operator commands.

## Before adding files

- Crop out browser tabs, bookmarks, notifications and anything personal. The repository is public.
- Results here come from the Python reference simulation and its dashboard. They do not prove that the Structured Text compiles or behaves identically in CODESYS, as noted in [`simulation/README.md`](../simulation/README.md).
