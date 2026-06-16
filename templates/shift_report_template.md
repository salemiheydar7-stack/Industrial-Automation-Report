# 🏭 Daily Industrial Shift Report

**Date:** {{ shift_info.date }}

**Time:** {{ shift_info.time }}

**Shift Supervisor:** {{ shift_info.shift_supervisor }}

**Shift Type:** {{ shift_info.shift_type }}

## ⚙️ Equipment Status Overview

| **Equipment ID** | **Name** | **Status** | **Temp (°C)** | **Vibration (mm/s)** | **Alert** | 
| :--- | :--- | :--- | :--- | :--- | :--- |
{% for item in equipment %}
| **{{ item.id }}** | {{ item.name }} | {% if item.alert %}🔴 **{{ item.status }}**{% else %}🟢 {{ item.status }}{% endif %} | {{ item.temperature }} | {{ item.vibration }} | {% if item.alert %}⚠️ YES{% else %}NO{% endif %} | 
{% endfor %}

## 📋 Active Punch List Items

{% if punch_list|length > 0 %}

| **ID** | **Description** | **Priority** | **Status** | 
| :--- | :--- | :--- | :--- |
{% for punch in punch_list %}
| **{{ punch.id }}** | {{ punch.description }} | {% if punch.priority == 'High' %}🔴 **High**{% elif punch.priority == 'Medium' %}🟡 Medium{% else %}🟢 Low{% endif %} | {{ punch.status }} | 
{% endfor %}

{% else %}
*No active punch list items for this shift. Great job!*
{% endif %}

---
*Report generated automatically by Industrial Reporting Script.*