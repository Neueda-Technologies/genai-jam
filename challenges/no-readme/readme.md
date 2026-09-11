# Compact Disc REST API

A Spring Boot REST API for managing a catalog of compact discs. This application provides endpoints to create, read, update, and delete CD information, including track listings.

## Table of Contents

- [Overview](#overview)
- [Architecture](#architecture)
- [Technology Stack](#technology-stack)
- [Database Schema](#database-schema)
- [API Endpoints](#api-endpoints)
- [Getting Started](#getting-started)
- [Running the Application](#running-the-application)
- [Deployment](#deployment)
- [Monitoring and Logging](#monitoring-and-logging)
- [API Documentation](#api-documentation)

## Overview

**Compact Disc REST Data Boot** is a microservice that maintains a catalog of compact discs with their associated metadata (title, artist, price, track count) and track information. It provides RESTful endpoints to manage this data and is designed to be easily deployable in containerized environments.

### Key Features
- CRUD operations for compact disc records
- Track management with relationships to parent CDs
- MySQL database persistence with JPA/Hibernate ORM
- Swagger UI for interactive API documentation
- Comprehensive logging with Log4j2
- CORS support for cross-origin requests
- Docker-ready deployment

## Architecture

The application follows a layered Spring Boot architecture:

```
┌─────────────────────────────────────┐
│     REST Controller Layer           │  (CompactDiscController.java)
│  - Handles HTTP requests/responses  │
│  - CORS enabled for all domains     │
└──────────────┬──────────────────────┘
               │
┌──────────────▼──────────────────────┐
│     Service Layer                   │  (CompactDiscService/Impl)
│  - Business logic & transactions    │
│  - Data validation & operations     │
└──────────────┬──────────────────────┘
               │
┌──────────────▼──────────────────────┐
│     Repository Layer (DAO)          │  (CompactDiscRepository)
│  - JPA/Hibernate abstractions       │
│  - Database queries                 │
└──────────────┬──────────────────────┘
               │
┌──────────────▼──────────────────────┐
│     Entity/Domain Layer             │  (CompactDisc, Track)
│  - JPA-annotated entity classes     │
│  - ORM mappings                     │
└──────────────┬──────────────────────┘
               │
┌──────────────▼──────────────────────┐
│     MySQL Database                  │
│  - compact_discs table              │
│  - tracks table                     │
└─────────────────────────────────────┘
```

### Data Flow

1. **HTTP Request** → REST Controller receives JSON payload
2. **Controller** → Validates input, calls Service layer
3. **Service** → Applies business logic and transactions
4. **Repository** → Delegates to JPA for database operations
5. **Entity** → ORM layer persists/retrieves data from MySQL
6. **Response** → Entity serialized to JSON and returned to client

## Technology Stack

| Component | Version | Purpose |
|-----------|---------|---------|
| Spring Boot | 2.5.3 | Framework & dependency injection |
| Spring Data JPA | Latest | ORM abstraction layer |
| Hibernate | Bundled | Object-relational mapping |
| MySQL Connector | 8.0.22 | Database driver |
| Log4j2 | Latest | Structured logging |
| Swagger/Springfox | 2.9.2 | API documentation & UI |
| JUnit | 5.x (Vintage) | Unit testing |
| Mockito | 2.22.0 | Mocking framework |
| H2 Database | 1.4.200 | In-memory test database |
| Maven | 3.x | Build automation |
| Java | 11 | Language/runtime |

## Database Schema

### Tables

#### `compact_discs` - Main catalog table
| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| id | INT | PRIMARY KEY, AUTO_INCREMENT | Unique identifier |
| title | VARCHAR(50) | | CD album title |
| artist | VARCHAR(30) | | Artist/band name |
| tracks | INT | | Number of tracks on CD |
| price | DOUBLE | | Retail price in USD |

#### `tracks` - Individual track information
| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| id | INT | PRIMARY KEY, AUTO_INCREMENT | Unique track identifier |
| cd_id | INT | FOREIGN KEY → compact_discs(id) | Reference to parent CD |
| title | VARCHAR(50) | | Track/song title |

### Sample Data
The database includes pre-populated CDs like:
- "Is This It" by The Strokes
- "Parachutes" by Coldplay
- "White Ladder" by David Gray
- "Spice World" by Spice Girls

## API Endpoints

### Base URL
```
http://localhost:8080/api/compactdiscs
```

### GET Endpoints

#### List All CDs
```
GET /api/compactdiscs
```
Returns all compact discs in the catalog.

**Response:**
```json
[
  {
    "id": 9,
    "title": "Is This It",
    "artist": "The Strokes",
    "tracks": 11,
    "price": 13.99
  },
  ...
]
```

#### Get CD by ID
```
GET /api/compactdiscs/{id}
```
Retrieves a specific CD by its ID.

**Example:** `GET /api/compactdiscs/9`

#### Get CD by ID with 404 Handling
```
GET /api/compactdiscs/404/{id}
```
Retrieves a CD with proper HTTP status codes. Returns 404 if not found, 200 if found.

### POST Endpoint

#### Add New CD
```
POST /api/compactdiscs
Content-Type: application/json
```

**Request Body:**
```json
{
  "title": "Sweet Caroline",
  "artist": "Neil Diamond",
  "price": 13.99,
  "tracks": 1
}
```

**Note:** The `id` is auto-generated by the database; do not include it in the request.

### DELETE Endpoints

#### Delete by ID
```
DELETE /api/compactdiscs/{id}
Content-Type: application/json
```
Removes a CD from the catalog using its numeric ID.

**Example:** `DELETE /api/compactdiscs/14`

#### Delete by Object
```
DELETE /api/compactdiscs
Content-Type: application/json
```
Removes a CD by sending the entire CD object in the request body.

**Request Body:**
```json
{
  "id": 14,
  "title": "Echo Park",
  "artist": "Feeder",
  "price": 13.99,
  "tracks": 12
}
```

## Getting Started

### Prerequisites
- **Java 11** or higher
- **Maven 3.6+**
- **MySQL 5.7+** running and accessible
- Git (for cloning)

### Installation Steps

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd CompactDiscRestDataBoot
   ```

2. **Set up the MySQL database**
   ```bash
   mysql -u root -p
   ```
   Execute the SQL initialization script:
   ```bash
   source sql/createTables.sql
   ```
   This creates the `conygre` database with pre-populated sample data.

3. **Configure database connection**
   Edit `src/main/resources/application.properties`:
   ```properties
   spring.datasource.url=jdbc:mysql://localhost:3306/conygre?useUnicode=true&useJDBCCompliantTimezoneShift=true&useLegacyDatetimeCode=false&serverTimezone=UTC
   spring.datasource.username=root
   spring.datasource.password=c0nygre1
   ```

4. **Build the project**
   ```bash
   mvn clean install
   ```

## Running the Application

### Development Mode

```bash
# From the project root
mvn spring-boot:run
```

The application will start on `http://localhost:8080`

### Production JAR

```bash
# Build executable JAR
mvn clean package

# Run the JAR
java -jar target/CompactDiscRestDataBoot-0.0.1-SNAPSHOT.jar
```

### Custom Port

To run on a different port, uncomment in `application.properties`:
```properties
server.port=8081
```

## Deployment

### Docker Deployment

A Docker-compatible configuration is provided via `application-docker.properties`:

```bash
# Build Docker image (requires Dockerfile in root)
docker build -t compactdisc-api .

# Run container (requires linked MySQL container)
docker run -p 8080:8080 \
  --link cddb:cddb \
  -e SPRING_DATASOURCE_URL=jdbc:mysql://cddb:3306/conygre \
  -e SPRING_DATASOURCE_USERNAME=root \
  -e SPRING_DATASOURCE_PASSWORD=secret123 \
  compactdisc-api
```

### Docker Compose (Recommended)

Create `docker-compose.yml`:
```yaml
version: '3'
services:
  db:
    image: mysql:5.7
    container_name: cddb
    environment:
      MYSQL_ROOT_PASSWORD: secret123
    volumes:
      - ./sql/createTables.sql:/docker-entrypoint-initdb.d/init.sql
    ports:
      - "3306:3306"
  
  api:
    build: .
    container_name: compactdisc-api
    ports:
      - "8080:8080"
    environment:
      SPRING_PROFILES_ACTIVE: docker
    depends_on:
      - db
    links:
      - db:cddb
```

Run with:
```bash
docker-compose up
```

## Monitoring and Logging

### Logging Configuration

The application uses Log4j2 for logging. Configuration is in `src/main/resources/log4j2.properties`.

**Log Output:**
- Console: INFO level and above
- File: `myapplication.log` in the application root directory

**Key Log Sources:**
- `com.conygre.spring.boot.rest.CompactDiscController`: REST endpoint calls
- `com.conygre.spring.boot.services.CompactDiscServiceImpl`: Service layer operations

### Enabling Debug Logging

Add to `application.properties`:
```properties
logging.level.com.conygre.spring.boot=DEBUG
```

### Health Checks

When running locally, use:
```bash
curl http://localhost:8080/actuator/health
```

## API Documentation

### Swagger UI

Once the application is running, access interactive API documentation at:

```
http://localhost:8080/swagger-ui.html
```

Features:
- Browse all endpoints
- View request/response schemas
- Try endpoints directly from the browser
- Generate client SDKs

### REST Client Testing

Use the provided `.rest` files in the `rest/` directory:
- `postcd.rest` - Example POST request to add a CD
- `deletecd.rest` - Example DELETE request

These are compatible with:
- VS Code REST Client extension
- IntelliJ IDEA HTTP client
- Postman (import as raw)

## Troubleshooting

### Database Connection Error
**Error:** `Access denied for user 'root'@'localhost'`
- Verify MySQL is running: `mysql -u root -p`
- Check credentials in `application.properties`
- Ensure the `conygre` database exists: `CREATE DATABASE IF NOT EXISTS conygre;`

### Port Already in Use
**Error:** `Address already in use: 8080`
- Change port in `application.properties` to `server.port=8081`
- Or kill the process: `lsof -i :8080` (Linux/Mac) or `netstat -ano | findstr :8080` (Windows)

### Tests Fail
**Solution:**
- Tests use H2 in-memory database automatically
- Ensure MySQL is NOT required to run tests
- Run tests with: `mvn test`

## Development Guidelines

### Adding New Endpoints

1. Add method to `CompactDiscService` interface
2. Implement in `CompactDiscServiceImpl`
3. Add controller method in `CompactDiscController`
4. Use `@RequestMapping` annotations for HTTP method/path
5. Add `@ApiOperation` for Swagger documentation

### Code Organization

- **Entities:** `src/main/java/com/conygre/spring/boot/entities/`
- **Services:** `src/main/java/com/conygre/spring/boot/services/`
- **Controllers:** `src/main/java/com/conygre/spring/boot/rest/`
- **Repositories:** `src/main/java/com/conygre/spring/boot/repos/`

### Running Tests

```bash
mvn test
```

Tests mock the service layer and use H2 in-memory database.