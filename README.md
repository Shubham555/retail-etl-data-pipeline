
# Retail ETL Data Pipeline (Data Engineering Project)

## Overview
This project demonstrates a simple end-to-end ETL (Extract, Transform, Load) data pipeline for retail sales analytics.

## Problem Statement
Retail companies receive raw sales data daily. This pipeline ingests raw data, cleans and transforms it, and loads it into a SQL database for analytics.

## Architecture
Raw CSV Data → Ingestion (Python) → Transformation → Load to SQL Database → Analytics Queries

## Tech Stack
- Python
- Pandas
- SQL (SQLite)
- SQLAlchemy
- Git / GitHub

## Project Structure
retail-etl-data-pipeline
│
├── data
│   └── raw_sales.csv
├── src
│   ├── ingestion.py
│   ├── transformation.py
│   ├── load_db.py
│   └── pipeline.py
├── sql
│   └── analytics_queries.sql
├── database
│   └── retail.db
├── requirements.txt
└── README.md

## Run the Pipeline
python src/pipeline.py

## Example Analytics
Find top revenue generating product categories using SQL queries.
