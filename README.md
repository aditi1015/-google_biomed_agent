The Problem: Biomedical equipment is often serviced reactively after a failure. Manual monitoring of calibration data is time-consuming and prone to human error.

The Solution: An agentic AI that monitors telemetry, detects calibration drifts before they trigger alarms, and autonomously generates actionable maintenance work orders.

IMPACT:
BiomedGuard addresses the critical "maintenance gap" in intensive care units. By automating the identification of device issues, it reduces the risk of equipment failure during critical patient procedures, potentially saving lives and significantly decreasing operational downtime.


1. Prerequisites: Python 3.x, a Google AI Studio API Key.

2. Clone the repository:

git clone https://github.com/aditi1015/-google_biomed_agent.git
cd -google_biomed_agent

3. Install dependencies- pip install -r requirements.txt
4. Configure your environment-Create a .env file in the root directory and add your API key:

GOOGLE_API_KEY=your_actual_api_key_here
5. Run the agent python run_agent.py


6. Key Features:
   
Real-time Drift Detection: Continuously monitors telemetry to identify precision loss in medical devices.

Autonomous Work-Order Generation: Automatically formats maintenance tickets, reducing administrative burden on staff.

Clinical Data Integration: Maps technical sensor data to specific device inventory records.

Predictive Maintenance Framework: Shifts hospital operations from reactive repairs to proactive safety management.


