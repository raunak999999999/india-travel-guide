# 🇮🇳 India AI Travel Guide

A lightweight web app that generates practical, budget-aware travel itineraries across India—tailored by destination, duration, starting city, budget tier, travel month, food preference, and interests.

**Live App:** [indiatravelguide.streamlit.app](https://indiatravelguide.streamlit.app)

## Features
- **Seasonality & weather checks** for the chosen travel month
- **Practical transit guidance** (trains, buses, and flights from your starting city)
- **Grouped day-by-day plans** with morning, afternoon, and evening slots
- **Clickable Google Maps links** for attractions, viewpoints, and food spots
- **Food recommendations** matching dietary preferences (Vegetarian, Jain, Street-food explorer, or No preference)
- **INR (₹) budget breakdown**, permit/local tips, and a **packing checklist**
- **One-click download** to save any generated itinerary as a `.md` file

## Tech Stack
- **Frontend & Hosting:** Python + Streamlit (deployed on Streamlit Community Cloud)
- **AI Model:** Google Gemini API (`gemini-3.5-flash-lite` via `google-genai`)

## Run Locally
1. Clone this repository:
   ```bash
   git clone [https://github.com/raunak999999999/india-travel-guide.git](https://github.com/raunak999999999/india-travel-guide.git)
   cd india-travel-guide
