# Streamlit dashboard

The dashboard provides a browser-based operator view for the Python tank process and controller simulation.

## Run

From the repository root:

```bash
python -m pip install -r requirements.txt
python -m streamlit run dashboard/app.py
```

Open the local URL printed by Streamlit (normally http://localhost:8501).

## Dashboard functions

- Start and stop commands
- Automatic and manual operating modes
- Adjustable low and high level setpoints
- Manual fill request in manual mode
- Tank level and equipment status
- High-high trip reset
- Alarm display and controller diagnostics
- Rolling process trend

The dashboard calls the existing Python reference controller and advances the simulated tank process at 0.5-second intervals. It is not connected to a physical PLC, transmitter, pump, or valve. The Python unit tests remain the repeatable checks for controller behaviour.

## Operator notes

- Use **START SYTEM** to latch the system into operation.
- In **AUTOMATIC MODE**, the controller starts filling at or below the low setpoint and stops at or above the high setpoint.
- In **MANUAL FILL REQUEST**, use the manual fill request to command filling.
- **STOP SYSTEM** drops the stop-circuit healthy signal and removes the run latch.
- The high-high trip is latched by the controller and can only be reset when the reset conditions in the controller logic are satisfied.
- **Reset simulation** returns the process and controller to their initial state.
