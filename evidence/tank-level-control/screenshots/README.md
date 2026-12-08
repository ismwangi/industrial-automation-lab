# Screenshots

Screenshots of the Project 01 tank-level dashboard running locally against the Python reference simulation. They show the simulated process, not a physical plant or a PLC runtime.

The screenshots were captured from a local run of the dashboard. Some labels and layout details differ slightly from the current [`dashboard/app.py`](../../../dashboard/app.py).

## 1. Dashboard overview

![Dashboard overview](01-dashboard-overview.png)

The operator view with the system running in automatic mode. The sidebar holds the **Start System** and **Stop System** commands, the **Automatic Mode** toggle (the **Manual Fill Request** toggle is disabled while automatic mode is on), and the low and high level setpoint sliders at 30% and 80%. The process overview shows tank level 64.8%, pump RUNNING, system RUNNING and high-high trip NORMAL, with the level bar and the pump status indicator below.

## 2. Equipment status and setpoints

![Equipment status and setpoints](02-equipment-status-and-setpoints.png)

Tank level indicator at 75.0% with the low (30.0%), high (80.0%) and high-high trip (90.0%) thresholds listed beside it. Equipment status shows the pump STOPPED, the inlet valve CLOSED and the level transmitter HEALTHY, in automatic mode at simulation time 14.0 s. The level is between the low and high setpoints, so no fill is being demanded.

## 3. Level trend over a fill and drain cycle

![Process level trend](03-level-trend-fill-drain-cycle.png)

The process level trend over the first 50 simulated seconds. The level starts near 20% and rises while the pump runs, peaks just above the 80% high setpoint at about 10 s, then falls as the outlet drains the tank. It reaches about 30%, the low setpoint, at about 44.5 s and starts rising again as the pump restarts, reaching roughly 62% at 49.5 s. This is the hysteresis behaviour: the pump stops at the high setpoint and restarts at the low setpoint.

## 4. Alarms and controller diagnostics

![System alarms and controller diagnostics](04-alarms-and-diagnostics.png)

The alarm panel reports no active alarms. The expanded controller diagnostics show a level signal of 13.88 mA, which is about 61.8% on the 4 to 20 mA scale, with signal valid True, run latch True, fill demand False, pump command False and common alarm False. The level is between the setpoints, so the controller issues no pump command.

## Adding more screenshots

Remove personal information, browser notifications, and unrelated desktop content before committing screenshots to this public repository.
