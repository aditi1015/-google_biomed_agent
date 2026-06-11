import os
from google import genai
from google.genai import types
from agent import lookup_calibration_manual_and_inventory, generate_biomed_work_order

print("🚀 Launching Biomedical Calibration Agent...")

# Ensure your working key is passed directly here
client = genai.Client(api_key="AQ.Ab8RN6Izc7YmgMPzwjNzXXbA7u_uE1NU9SXa7_tgl9VZmWgApQ")

instruction = (
    "You are an expert Clinical Infrastructure Safety Agent. "
    "You continuously analyze incoming sensor metrics for ICU equipment. "
    "The standard operating peak pressure baseline for an ICU ventilator is exactly 20.0 cmH2O. "
    "If you see fractional data drops below 18.0 cmH2O, it represents a silent calibration drift. "
    "You must diagnose this before a hard alarm fails mid-surgery. "
    "When you spot drift, execute these exact steps using your tools:\n"
    "1. Pass 'ERR-FLOW-DRIFT' to lookup_calibration_manual_and_inventory to locate parts.\n"
    "2. Pass the results to generate_biomed_work_order to alert an engineer and fetch the tool."
)

user_prompt = "Analyze current machine logs for unalarmed calibration drift. Asset Reference: VENT-402, Current Reading: 16.7 cmH2O"

try:
    response = client.models.generate_content(
        model='gemini-2.5-flash',
        contents=user_prompt,
        config=types.GenerateContentConfig(
            system_instruction=instruction,
            tools=[lookup_calibration_manual_and_inventory, generate_biomed_work_order],
            temperature=0.0
        )
    )
    
    print("\n================ AGENT EXECUTION OUTPUT ================")
    print(response.text)
    print("========================================================\n")
    
except Exception as e:
    print(f"\n❌ Execution Error: {e}")