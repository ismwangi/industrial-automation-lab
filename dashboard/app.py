"""Streamlit dashboard for the simulated automatic tank level control system.

Run from the repository root:
    python -m streamlit run dashboard/app.py
"""

import pandas as pd
import streamlit as st

from simulation.tank_simulation import (
    ControllerInputs,
    TankLevelController,
    TankProcess,
)

st.set_page_config(
    page_title="Tank Level Control System",
    page_icon="🏭",
    layout="wide",
)

st.title("🏭 Industrial Tank Level Control System")
st.caption("Industrial Automation Lab | Simulated process monitoring and control")

# Keep the controller and process model alive across Streamlit reruns.
if "controller" not in st.session_state:
    st.session_state.controller = TankLevelController()
    st.session_state.process = TankProcess(initial_level_pct=20.0)
    st.session_state.sim_time = 0.0
    st.session_state.history = []
    st.session_state.stop_circuit_healthy = True
    st.session_state.start_requested = False
    st.session_state.reset_requested = False

st.sidebar.header("Operator controls")

start_col, stop_col = st.sidebar.columns(2)
if start_col.button("▶ START", use_container_width=True):
    st.session_state.stop_circuit_healthy = True
    st.session_state.start_requested = True

if stop_col.button("■ STOP", use_container_width=True):
    st.session_state.stop_circuit_healthy = False
    st.session_state.start_requested = False

st.sidebar.divider()
auto_mode = st.sidebar.toggle("Automatic mode", value=True)
manual_fill = st.sidebar.toggle(
    "Manual fill request",
    value=False,
    disabled=auto_mode,
)

st.sidebar.divider()
st.sidebar.subheader("Level setpoints")
low_setpoint = st.sidebar.slider(
    "Low setpoint (%)", 5.0, 85.0, 30.0, 1.0
)
high_setpoint = st.sidebar.slider(
    "High setpoint (%)", 10.0, 89.0, 80.0, 1.0
)

if st.sidebar.button("Reset high-high trip", use_container_width=True):
    st.session_state.reset_requested = True

if st.sidebar.button("Reset simulation", use_container_width=True):
    st.session_state.controller = TankLevelController()
    st.session_state.process = TankProcess(initial_level_pct=20.0)
    st.session_state.sim_time = 0.0
    st.session_state.history = []
    st.session_state.stop_circuit_healthy = True
    st.session_state.start_requested = False
    st.session_state.reset_requested = False
    st.rerun()


@st.fragment(run_every="500ms")
def render_process():
    """Run one controller scan and process step, then refresh the display."""
    dt_s = 0.5
    process = st.session_state.process
    controller = st.session_state.controller

    inputs = ControllerInputs(
        start=st.session_state.start_requested,
        stop_circuit_healthy=st.session_state.stop_circuit_healthy,
        auto_mode=auto_mode,
        manual_fill=manual_fill,
        alarm_reset=st.session_state.reset_requested,
        level_signal_ma=process.transmitter_current_ma,
        low_setpoint_pct=low_setpoint,
        high_setpoint_pct=high_setpoint,
        high_high_setpoint_pct=90.0,
    )

    # Start and reset are momentary operator commands.
    st.session_state.start_requested = False
    st.session_state.reset_requested = False

    outputs = controller.scan(inputs)
    process.step(outputs.pump_run_cmd, dt_s=dt_s)
    st.session_state.sim_time += dt_s

    st.session_state.history.append(
        {
            "time_s": st.session_state.sim_time,
            "level_pct": process.level_pct,
        }
    )
    st.session_state.history = st.session_state.history[-300:]

    st.divider()
    st.subheader("Process overview")
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Tank level", f"{process.level_pct:.1f}%")
    c2.metric("Pump", "RUNNING" if outputs.pump_run_cmd else "STOPPED")
    c3.metric("System", "RUNNING" if outputs.system_running else "STOPPED")
    c4.metric(
        "High-high trip",
        "TRIPPED" if outputs.high_high_trip else "NORMAL",
    )

    st.divider()
    st.subheader("Tank visualization")
    tank_col, equipment_col = st.columns(2)

    with tank_col:
        st.write("**Tank level**")
        st.progress(
            min(1.0, max(0.0, process.level_pct / 100.0)),
            text=f"{process.level_pct:.1f}% full",
        )
        st.caption("Low and high control setpoints")
        st.write(f"Low: {low_setpoint:.1f}%")
        st.write(f"High: {high_setpoint:.1f}%")
        st.write("High-high trip: 90.0%")

    with equipment_col:
        st.write("**Equipment and mode status**")
        st.write(
            "🟢 Pump running" if outputs.pump_run_cmd else "⚪ Pump stopped"
        )
        st.write(
            "🟢 Inlet valve open"
            if outputs.inlet_valve_open_cmd
            else "⚪ Inlet valve closed"
        )
        st.write(
            "🟢 Level transmitter healthy"
            if outputs.level_signal_valid
            else "🔴 Level transmitter fault"
        )
        st.write("Mode: AUTO" if auto_mode else "Mode: MANUAL")
        st.write(f"Simulation time: {st.session_state.sim_time:.1f} s")

    st.divider()
    st.subheader("Process trend")
    trend = pd.DataFrame(st.session_state.history)
    if not trend.empty:
        st.line_chart(
            trend,
            x="time_s",
            y="level_pct",
            x_label="Simulation time (s)",
            y_label="Tank level (%)",
        )

    st.divider()
    st.subheader("System alarms")
    active_alarms = []
    if outputs.high_high_trip:
        active_alarms.append("HIGH-HIGH LEVEL TRIP")
    if outputs.high_level_alarm:
        active_alarms.append("HIGH LEVEL")
    if outputs.low_level_alarm:
        active_alarms.append("LOW LEVEL")
    if outputs.instrument_fault:
        active_alarms.append("LEVEL TRANSMITTER FAULT")

    if active_alarms:
        for alarm in active_alarms:
            st.error(alarm)
    else:
        st.success("No active alarms.")

    with st.expander("Controller diagnostics"):
        st.write(f"Transmitter signal: {process.transmitter_current_ma:.2f} mA")
        st.write(f"Signal valid: {outputs.level_signal_valid}")
        st.write(f"Run latch: {outputs.system_running}")
        st.write(f"Fill demand: {outputs.fill_demand}")
        st.write(f"Pump command: {outputs.pump_run_cmd}")
        st.write(f"Common alarm: {outputs.common_alarm}")


render_process()

st.caption(
    "Industrial Automation Lab | Tank simulation v1.0 | "
    "Educational software simulation — not connected to physical PLC hardware."
)
