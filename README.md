# Embedded Sensor Monitoring Simulator

## Overview
This repository contains an Arduino firmware sketch and a Python simulation script for monitoring temperature sensor data. The Python script simulates hardware serial data for testing and validation without physical hardware.

## Features
- Arduino C++ firmware that reads analog sensor data and formats it as JSON over Serial.
- Python script that generates mock serial temperature data, saves it to a CSV file, and plots a real-time/historical line chart.
- Automated chart generation saved to `images/temp_monitor.png`.
