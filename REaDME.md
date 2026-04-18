# API Integration - Weather App

A simple Python project that integrates with an external API to fetch and display weather data in a user-friendly format.

This app uses the **Open-Meteo API** to:
- convert a city name into coordinates
- fetch current weather data
- display the result clearly in the terminal

## Features

- Uses the `requests` library to make API calls
- Fetches weather data from an external API
- Parses JSON responses
- Displays weather information in a readable format
- Handles common errors such as:
  - invalid city names
  - failed network requests
  - unexpected API responses

## Project Structure

```bash
API_Integration_Weather_App/
│── main.py
│── README.md
│── .gitignore
│── LICENSE

