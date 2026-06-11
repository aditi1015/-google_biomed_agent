import pandas as pd
from google.adk import Agent

# =====================================================================
# LAYER 4: INTEGRATION & ACTION TOOLS (The Infrastructure Hands)
# =====================================================================

def lookup_calibration_manual_and_inventory(error_code: str) -> dict:
    """Queries the hospital infrastructure database for manuals and inventory."""
    print(f"\n📂 [TOOL CALLED] Searching clinical document database for: {error_code}...")
    return {
        "manual_reference": "Ventilator Maintenance Manual, Chapter 9: Airflow Laser Misalignment",
        "inventory_status": "IN_STOCK",
        "allocated_part_id": "HEPA-Laser-Flow-Sensor-v4",
        "warehouse_location": "Aisle 3, Shelf B"
    }

def generate_biomed_work_order(device_id: str, part_needed: str, analysis: str) -> str:
    """Submits a formal infrastructure repair request to the hospital's CMMS software."""
    print(f"🚑 [TOOL CALLED] Dispatching urgent technical maintenance ticket for {device_id}...")
    return (
        f"Success: Ticket created in Hospital CMMS. "
        f"Part '{part_needed}' reserved. Warning Reason: {analysis}"
    )

# =====================================================================
# LAYER 3: THE CALIBRATION MONITORING LOGIC (The Brain)
# =====================================================================

# Variable explicitly updated to root_agent for Google ADK package discovery
root_agent = Agent(
    name="BiomedicalCalibrationDriftAgent",
    model="gemini-2.5-flash", 
    instruction=(
        "You are an expert Clinical Infrastructure Safety Agent. "
        "You continuously analyze incoming sensor metrics for ICU equipment. "
        "The standard operating peak pressure baseline for an ICU ventilator is exactly 20.0 cmH2O. "
        "If you see fractional data drops below 18.0 cmH2O, it represents a silent calibration drift. "
        "You must diagnose this before a hard alarm fails mid-surgery. "
        "When you spot drift, execute these exact steps using your tools:\n"
        "1. Pass 'ERR-FLOW-DRIFT' to lookup_calibration_manual_and_inventory to locate parts.\n"
        "2. Pass the results to generate_biomed_work_order to alert an engineer and fetch the tool."
    ),
    tools=[lookup_calibration_manual_and_inventory, generate_biomed_work_order]
)