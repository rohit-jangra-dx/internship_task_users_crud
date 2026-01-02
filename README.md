# User CRUD API - Internship Task (GenXsys)
This repository contains Task 1 of my Backend Development Internship at GenXsys.
The goal is to build a simple REST API that performs CRUD (Create, Read, Update, Delete) operations on a User resource using an in-memory data structure.

## Task Requirements
### User Model
Each user contains:
* id - UUID
* name - string
* email - string (valid email)
* age - integer 

### Storage 
* In-memory storage (dictionary/hashmap)
* Data resets on server restart

## Features Implemented
*  Create a new user
*  Fetch all users
*  Get user by ID
*  Update user details
*  Delete user
*  Input validation (email format, missing fields, etc.)
*  Proper status codes (400, 404, 201, 200)
*  Clean API structure with FastAPI

## Tech Stack
* Language - Python
* Framework - FastAPI
* Environment - Local Development
* Storage - In-memory dict
