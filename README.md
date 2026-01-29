# OPD Token Allocation Engine

## Overview
A FastAPI-based backend service to manage OPD token allocation with
priority handling, slot capacity enforcement, and real-time reallocation.

## Features
- Priority-based token allocation
- Emergency handling
- Cancellation & no-show support
- Multiple doctors & slots

## Tech Stack
- Python
- FastAPI

## Run
pip install -r requirements.txt  
uvicorn main:app --reload
