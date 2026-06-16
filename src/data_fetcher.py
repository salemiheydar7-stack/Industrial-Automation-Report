import random
from datetime import datetime

def get_shift_data():
    """
    Simulates raw data for a work shift.
    In a real project, this would connect to industrial databases (like SQL).
    """
    # 1. Basic shift information
    shift_info = {
        "date": datetime.now().strftime("%Y-%m-%d"),
        "time": datetime.now().strftime("%H:%M"),
        "shift_supervisor": "Eng. Ahmadi",
        "shift_type": "Day Shift"
    }

    # 2. Main equipment status (Sensor simulation)
    equipment_status = [
        {
            "id": "CMP-101",
            "name": "Main Gas Compressor",
            "status": "Running",
            "temperature": round(random.uniform(70.0, 85.0), 1),
            "vibration": round(random.uniform(1.2, 2.5), 2),
            "alert": False
        },
        {
            "id": "CMP-102",
            "name": "Reserve Gas Compressor",
            "status": "Standby",
            "temperature": 25.0,
            "vibration": 0.0,
            "alert": False
        },
        {
            "id": "PMP-201",
            "name": "Boiler Feed Pump",
            "status": "Needs Repair",
            # Simulating high temperature and abnormal vibration
            "temperature": round(random.uniform(95.0, 110.0), 1), 
            "vibration": round(random.uniform(4.5, 6.0), 2), 
            "alert": True
        }
    ]

    # 3. Punch list items
    punch_list = [
        {"id": "PL-001", "description": "Oil leak from Valve V-302", "priority": "High", "status": "Open"},
        {"id": "PL-002", "description": "Calibration of Pressure Sensor PT-105", "priority": "Medium", "status": "In Progress"},
        {"id": "PL-003", "description": "Replacement of Air Filter for Fan F-20", "priority": "Low", "status": "Open"}
    ]

    # Aggregate all data into a single structure
    return {
        "shift_info": shift_info,
        "equipment": equipment_status,
        "punch_list": punch_list
    }

# This block runs only when the script is executed directly (for testing)
if __name__ == "__main__":
    print("--- Fetching Simulated System Data ---")
    data = get_shift_data()
    print(f"Shift Supervisor: {data['shift_info']['shift_supervisor']}")
    print(f"Monitored Equipment Count: {len(data['equipment'])}")
    print(f"Recorded Punch List Items: {len(data['punch_list'])}")
    print("\nTest Successful! Data is ready to be sent to the template.")