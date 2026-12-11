# Customer Support Ticket Triage Assistant

## 1. Project Overview

The Customer Support Ticket Triage Assistant is a Python-based application designed to automate the initial processing of customer support tickets.

It classifies incoming messages, assigns priority levels, detects customer sentiment, routes tickets to appropriate support teams, and generates draft responses.

The application supports both individual ticket submission and batch processing through CSV files.

## 2. Problem Statement

Customer support teams receive large volumes of requests across different categories. Manually reviewing, prioritizing, and assigning these tickets can be time-consuming.

This project aims to streamline the initial ticket-handling process through automated classification, prioritization, routing, and response generation.

## 3. Technologies Used

- **Python:** Core application logic
- **FastAPI:** Backend API development
- **Pydantic:** Data validation and schemas
- **SQLite:** Persistent ticket storage
- **HTML:** Frontend structure
- **CSS:** User interface styling
- **JavaScript:** Frontend interactions
- **CSV:** Batch ticket processing

## 4. Key Features

1. Individual ticket submission and classification.
2. CSV-based batch ticket processing.
3. Automatic category classification.
4. Priority assignment (P1–P4).
5. Customer sentiment detection.
6. Automatic support-team routing.
7. Template-based draft response generation.
8. Editing and saving drafted replies.
9. Persistent ticket history using SQLite.
10. Category-wise ticket analytics.

## 5. Classification Categories

| Category | Assigned Team |
|---|---|
| Billing | Payments |
| Bug Report | Engineering |
| Account | Account Support |
| Security | Security Team |
| Other | General Support |

## 6. System Architecture

The application follows a layered architecture:

- **Frontend Layer:** HTML, CSS and JavaScript provide the user interface.
- **API Layer:** FastAPI handles incoming requests and responses.
- **Processing Layer:** Python rule-based logic performs classification, prioritization, sentiment detection and routing.
- **Database Layer:** SQLite stores ticket records and drafted replies.

## 7. Installation and Execution

### Prerequisites

- Python 3.10 or later
- pip

### Install dependencies

```bash
pip install -r requirements.txt
```

### Start the application

```bash
python -m uvicorn main:app --reload
```

### Access the application

- Dashboard: http://127.0.0.1:8000
- API documentation: http://127.0.0.1:8000/docs
- Health check: http://127.0.0.1:8000/api/health

## 8. API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | /api/health | Check application health |
| POST | /api/triage | Process an individual ticket |
| POST | /api/triage/batch | Process CSV tickets |
| GET | /api/tickets | Retrieve ticket history |
| PUT | /api/tickets/{ticket_id}/reply | Update drafted reply |
| GET | /api/analytics/categories | Retrieve category statistics |

## 9. Current Implementation and Limitations

The current classification engine uses rule-based keyword matching and predefined response templates.

It does not currently integrate a Large Language Model (LLM) or a machine-learning classification model.

Classification accuracy depends on the keywords and rules defined in the processing engine.

## 10. Future Enhancements

- Integrate an LLM for contextual ticket understanding.
- Improve classification using machine-learning models.
- Generate context-aware customer responses.
- Introduce authentication and role-based access.
- Add advanced analytics and reporting.
- Implement ticket search and filtering.

## 11. Conclusion

The Customer Support Ticket Triage Assistant demonstrates how backend APIs, rule-based text processing, database persistence, and frontend technologies can be integrated into a practical support automation system.

The application provides a foundation for more advanced intelligent customer support infrastructure.