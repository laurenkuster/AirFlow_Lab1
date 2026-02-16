# Airflow Lab 1

## Overview
This lab demonstrates how to run Apache Airflow locally using Docker and execute a simple machine learning workflow.  
The DAG loads data, builds a small model, and saves the results.

The goal of the lab is to understand how Airflow schedules tasks, runs them inside containers, and tracks success or failure through the UI.

---

## Tools Used
- Apache Airflow  
- Docker Desktop  
- Python  
- scikit-learn  

---

## Project Structure
dags/               → contains DAG definitions  
docker-compose.yaml → defines Airflow services  
logs/               → Airflow task logs  

---

## How to Run the Lab

### 1. Start Docker Desktop
Make sure Docker is running before starting Airflow.

### 2. Initialize Airflow
From the project directory run:

docker compose up airflow-init

### 3. Start Airflow
docker compose up

### 4. Open the Airflow UI
Go to:

http://localhost:8080

Login with:

username: airflow  
password: airflow

---

## Running the DAG
Turn on the DAG in the UI and press the play button to trigger it.

You can monitor:
- task status  
- logs  
- execution time  

Green means success, red means failure.

---

## What I Changed / My Version
I configured Airflow locally, fixed dependency and path issues, and debugged errors related to model parameters.  
After corrections, the DAG ran successfully and the tasks completed.

---

## What I Learned
Through this lab I learned:
- how Airflow organizes workflows  
- how tasks are executed inside Docker containers  
- how to debug failed runs using logs  
- how orchestration tools manage ML pipelines  

