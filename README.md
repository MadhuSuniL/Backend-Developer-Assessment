# Backend Developer Technical Assessment

## Overview

This project demonstrates a complete backend data pipeline built as part of the Backend Developer Technical Assessment. The goal is to showcase backend fundamentals such as API design, pagination, data ingestion, database modeling, containerization, and service-to-service communication using Docker.

The system consists of three independent services that work together:

1. A Flask-based mock server that serves customer data from a JSON file.
2. A FastAPI-based pipeline service that ingests data from the Flask server and stores it in PostgreSQL.
3. A PostgreSQL database used for persistent storage and querying of customer data.

The overall data flow is:

Flask Mock API -> FastAPI Ingestion Service -> PostgreSQL Database -> FastAPI Query APIs

This design simulates a real-world data ingestion pipeline where data is fetched from an external service, processed, stored, and then exposed via APIs.

---

## Technology Stack

* Python 3.10
* Flask
* FastAPI
* SQLAlchemy
* PostgreSQL 15
* Docker
* Docker Compose
* Requests
* Uvicorn

---

## Project Structure

```
project-root/
├── docker-compose.yml
├── README.md
├── mock-server/
│   ├── app.py
│   ├── data/customers.json
│   ├── Dockerfile
│   └── requirements.txt
└── pipeline-service/
   ├── main.py
   ├── database.py
   ├── models/customer.py
   ├── services/ingestion.py
   ├── Dockerfile
   └── requirements.txt
```

Each service is isolated and runs in its own Docker container, allowing independent development, testing, and scaling.

---

## Service Descriptions

### Flask Mock Server

The Flask mock server acts as a data provider. It reads customer records from a JSON file and exposes them through REST APIs.

Responsibilities:

* Load customer data from a JSON file at startup
* Provide paginated access to customer data
* Provide access to individual customer records
* Expose a health check endpoint

The data is always read from the JSON file, ensuring flexibility and maintainability.

---

### FastAPI Pipeline Service

The FastAPI service is responsible for ingesting customer data from the Flask server and storing it in PostgreSQL. It also exposes APIs to query the stored data.

Responsibilities:

* Fetch customer data from the Flask API using pagination
* Insert or update records in PostgreSQL using upsert logic
* Expose APIs to retrieve customers from the database
* Handle errors and return appropriate HTTP responses

The service is designed to be idempotent, meaning ingestion can be run multiple times without creating duplicate records.

---

### PostgreSQL Database

PostgreSQL is used as the persistent data store. It stores customer records in a structured relational format.

The database schema is created automatically by SQLAlchemy when the FastAPI service starts.

---

## Database Schema

Table name: customers

Columns:

* customer_id: VARCHAR(50), Primary Key
* first_name: VARCHAR(100), Not Null
* last_name: VARCHAR(100), Not Null
* email: VARCHAR(255), Not Null
* phone: VARCHAR(20)
* address: TEXT
* date_of_birth: DATE
* account_balance: DECIMAL(15,2)
* created_at: TIMESTAMP

The customer_id column is used as the unique identifier and is the basis for upsert operations.

---

## API Specifications

### Flask Mock Server APIs

#### GET /api/health

Returns the health status of the mock server.

```
{
  "status": "ok"
}
```

---

#### GET /api/customers

Returns a paginated list of customers.

Query parameters:

* page: Page number (default: 1)
* limit: Number of records per page (default: 10)

Response format:

```
{
  "data": [...],
  "total": 20,
  "page": 1,
  "limit": 10
}
```

---

#### GET /api/customers/{id}

Returns a single customer by customer_id. If the customer does not exist, a 404 response is returned.

---

### FastAPI Pipeline APIs

#### POST /api/ingest

Fetches all customer data from the Flask mock server and upserts it into PostgreSQL.

Behavior:

* Automatically handles pagination from the Flask server
* Inserts new records or updates existing records based on customer_id
* Commits data in batches

Response example:

```
{
  "status": "success",
  "records_processed": 20
}
```

---

#### GET /api/customers

Returns a paginated list of customers from the database.

Query parameters:

* page: Page number
* limit: Number of records per page

Response format:

```
{
  "data": [...],
  "total": 20,
  "page": 1,
  "limit": 10
}
```

---

#### GET /api/customers/{id}

Returns a single customer from the database by customer_id. If not found, a 404 response is returned.

---

## Data Ingestion Logic

The ingestion process follows these steps:

1. The FastAPI service sends a request to the Flask API with page and limit parameters
2. The Flask server returns a page of customer data
3. The FastAPI service inserts or updates each record in PostgreSQL using an upsert operation
4. The process continues until an empty page is received
5. The total number of processed records is returned to the client

This approach ensures that the ingestion process is reliable and scalable.

---

## Docker and Containerization

Each service runs in its own Docker container:

* Flask mock server container
* FastAPI pipeline container
* PostgreSQL database container

Docker Compose is used to orchestrate the services and create a shared network so that containers can communicate using service names instead of IP addresses.

Example service communication:

* FastAPI accesses Flask using [http://mock-server:5000](http://mock-server:5000)
* FastAPI accesses PostgreSQL using postgres:5432

---

## Environment Configuration

The FastAPI service uses an environment variable for database configuration:

```
DATABASE_URL=postgresql://postgres:password@postgres:5432/customer_db
```

This avoids hardcoding credentials in the source code and follows best practices.

---

## Error Handling

* Flask returns 404 responses for missing customers
* FastAPI raises HTTP exceptions when records are not found
* Database sessions are properly opened and closed
* Ingestion handles empty pages safely

---

## Testing Instructions

Start all services:

```
docker-compose up --build
```

Test Flask APIs:

```
curl http://localhost:5000/api/customers?page=1&limit=5
```

Ingest data:

```
curl -X POST http://localhost:8000/api/ingest
```

Query data:

```
curl http://localhost:8000/api/customers?page=1&limit=5
```

---

## Design Considerations

* Clear separation of concerns between data provider and ingestion service
* Idempotent ingestion using upsert logic
* Pagination support for large datasets
* Containerized architecture for consistent environments
* Clean and readable code structure

---

## Possible Enhancements

* Add Pydantic schemas for response validation
* Add logging and monitoring
* Add authentication and authorization
* Add unit and integration tests
* Add database migrations using Alembic
* Add retry and timeout logic for external API calls

---

## Conclusion

This project demonstrates a complete backend data pipeline using modern Python frameworks and containerization tools. It follows real-world backend engineering practices and fulfills the requirements of the technical assessment.

The system can be started with a single command and provides a solid, extensible foundation for further development.
# Backend Developer Technical Assessment

## Overview

This project demonstrates a complete backend data pipeline built as part of the Backend Developer Technical Assessment. The goal is to showcase backend fundamentals such as API design, pagination, data ingestion, database modeling, containerization, and service-to-service communication using Docker.

The system consists of three independent services that work together:

1. A Flask-based mock server that serves customer data from a JSON file.
2. A FastAPI-based pipeline service that ingests data from the Flask server and stores it in PostgreSQL.
3. A PostgreSQL database used for persistent storage and querying of customer data.

The overall data flow is:

Flask Mock API -> FastAPI Ingestion Service -> PostgreSQL Database -> FastAPI Query APIs

This design simulates a real-world data ingestion pipeline where data is fetched from an external service, processed, stored, and then exposed via APIs.

---

## Technology Stack

* Python 3.10
* Flask
* FastAPI
* SQLAlchemy
* PostgreSQL 15
* Docker
* Docker Compose
* Requests
* Uvicorn

---

## Project Structure

```
project-root/
├── docker-compose.yml
├── README.md
├── mock-server/
│   ├── app.py
│   ├── data/customers.json
│   ├── Dockerfile
│   └── requirements.txt
└── pipeline-service/
   ├── main.py
   ├── database.py
   ├── models/customer.py
   ├── services/ingestion.py
   ├── Dockerfile
   └── requirements.txt
```

Each service is isolated and runs in its own Docker container, allowing independent development, testing, and scaling.

---

## Service Descriptions

### Flask Mock Server

The Flask mock server acts as a data provider. It reads customer records from a JSON file and exposes them through REST APIs.

Responsibilities:

* Load customer data from a JSON file at startup
* Provide paginated access to customer data
* Provide access to individual customer records
* Expose a health check endpoint

The data is always read from the JSON file, ensuring flexibility and maintainability.

---

### FastAPI Pipeline Service

The FastAPI service is responsible for ingesting customer data from the Flask server and storing it in PostgreSQL. It also exposes APIs to query the stored data.

Responsibilities:

* Fetch customer data from the Flask API using pagination
* Insert or update records in PostgreSQL using upsert logic
* Expose APIs to retrieve customers from the database
* Handle errors and return appropriate HTTP responses

The service is designed to be idempotent, meaning ingestion can be run multiple times without creating duplicate records.

---

### PostgreSQL Database

PostgreSQL is used as the persistent data store. It stores customer records in a structured relational format.

The database schema is created automatically by SQLAlchemy when the FastAPI service starts.

---

## Database Schema

Table name: customers

Columns:

* customer_id: VARCHAR(50), Primary Key
* first_name: VARCHAR(100), Not Null
* last_name: VARCHAR(100), Not Null
* email: VARCHAR(255), Not Null
* phone: VARCHAR(20)
* address: TEXT
* date_of_birth: DATE
* account_balance: DECIMAL(15,2)
* created_at: TIMESTAMP

The customer_id column is used as the unique identifier and is the basis for upsert operations.

---

## API Specifications

### Flask Mock Server APIs

#### GET /api/health

Returns the health status of the mock server.

```
{
  "status": "ok"
}
```

---

#### GET /api/customers

Returns a paginated list of customers.

Query parameters:

* page: Page number (default: 1)
* limit: Number of records per page (default: 10)

Response format:

```
{
  "data": [...],
  "total": 20,
  "page": 1,
  "limit": 10
}
```

---

#### GET /api/customers/{id}

Returns a single customer by customer_id. If the customer does not exist, a 404 response is returned.

---

### FastAPI Pipeline APIs

#### POST /api/ingest

Fetches all customer data from the Flask mock server and upserts it into PostgreSQL.

Behavior:

* Automatically handles pagination from the Flask server
* Inserts new records or updates existing records based on customer_id
* Commits data in batches

Response example:

```
{
  "status": "success",
  "records_processed": 20
}
```

---

#### GET /api/customers

Returns a paginated list of customers from the database.

Query parameters:

* page: Page number
* limit: Number of records per page

Response format:

```
{
  "data": [...],
  "total": 20,
  "page": 1,
  "limit": 10
}
```

---

#### GET /api/customers/{id}

Returns a single customer from the database by customer_id. If not found, a 404 response is returned.

---

## Data Ingestion Logic

The ingestion process follows these steps:

1. The FastAPI service sends a request to the Flask API with page and limit parameters
2. The Flask server returns a page of customer data
3. The FastAPI service inserts or updates each record in PostgreSQL using an upsert operation
4. The process continues until an empty page is received
5. The total number of processed records is returned to the client

This approach ensures that the ingestion process is reliable and scalable.

---

## Docker and Containerization

Each service runs in its own Docker container:

* Flask mock server container
* FastAPI pipeline container
* PostgreSQL database container

Docker Compose is used to orchestrate the services and create a shared network so that containers can communicate using service names instead of IP addresses.

Example service communication:

* FastAPI accesses Flask using [http://mock-server:5000](http://mock-server:5000)
* FastAPI accesses PostgreSQL using postgres:5432

---

## Environment Configuration

The FastAPI service uses an environment variable for database configuration:

```
DATABASE_URL=postgresql://postgres:password@postgres:5432/customer_db
```

This avoids hardcoding credentials in the source code and follows best practices.

---

## Error Handling

* Flask returns 404 responses for missing customers
* FastAPI raises HTTP exceptions when records are not found
* Database sessions are properly opened and closed
* Ingestion handles empty pages safely

---

## Testing Instructions

Start all services:

```
docker-compose up --build
```

Test Flask APIs:

```
curl http://localhost:5000/api/customers?page=1&limit=5
```

Ingest data:

```
curl -X POST http://localhost:8000/api/ingest
```

Query data:

```
curl http://localhost:8000/api/customers?page=1&limit=5
```

---

## Design Considerations

* Clear separation of concerns between data provider and ingestion service
* Idempotent ingestion using upsert logic
* Pagination support for large datasets
* Containerized architecture for consistent environments
* Clean and readable code structure

---

## Possible Enhancements

* Add Pydantic schemas for response validation
* Add logging and monitoring
* Add authentication and authorization
* Add unit and integration tests
* Add database migrations using Alembic
* Add retry and timeout logic for external API calls

---

## Conclusion

This project demonstrates a complete backend data pipeline using modern Python frameworks and containerization tools. It follows real-world backend engineering practices and fulfills the requirements of the technical assessment.

The system can be started with a single command and provides a solid, extensible foundation for further development.
