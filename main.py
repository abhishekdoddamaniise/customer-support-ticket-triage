
import csv
import io

from fastapi import FastAPI, HTTPException, UploadFile, File
from fastapi.staticfiles import StaticFiles

from schemas import (
    TicketInput,
    TicketBatchResponse,
    TicketResponse,
    BatchTicketError,
    ReplyUpdateRequest
)

from ai_engine import analyze_ticket

from database import (
    initialize_database,
    save_ticket,
    get_all_tickets,
    update_reply,
    get_category_counts
)


app = FastAPI(
    title="Customer Support Ticket Triage",
    description="Automated ticket classification system",
    version="2.0.0"
)


@app.on_event("startup")
def startup():
    initialize_database()


@app.get("/api/health")
def health_check():
    return {"status": "healthy"}


# Process one ticket
@app.post("/api/triage", response_model=TicketResponse)
def triage_ticket(ticket: TicketInput):

    try:
        analysis = analyze_ticket(ticket.message)

        result = {
            "ticket_id": ticket.ticket_id,
            "message": ticket.message,
            **analysis.model_dump()
        }

        saved = save_ticket(result)

        result.update(saved)

        return result

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Ticket processing failed: {str(error)}"
        )


# Process multiple tickets from a CSV file
@app.post("/api/triage/batch", response_model=TicketBatchResponse)
async def triage_batch(file: UploadFile = File(...)):

    if not file.filename.lower().endswith(".csv"):
        raise HTTPException(
            status_code=400,
            detail="Please upload a CSV file"
        )

    try:
        contents = await file.read()
        text = contents.decode("utf-8-sig")

        reader = csv.DictReader(io.StringIO(text))

        if not reader.fieldnames or "message" not in reader.fieldnames:
            raise HTTPException(
                status_code=400,
                detail="CSV must contain a 'message' column"
            )

        results = []
        errors = []

        for row_number, row in enumerate(reader, start=2):
            try:
                message = (row.get("message") or "").strip()

                if len(message) < 5:
                    raise ValueError(
                        "Message must contain at least 5 characters"
                    )

                ticket_id = (row.get("ticket_id") or "AUTO").strip()

                analysis = analyze_ticket(message)

                result = {
                    "ticket_id": ticket_id or "AUTO",
                    "message": message,
                    **analysis.model_dump()
                }

                saved = save_ticket(result)
                result.update(saved)

                results.append(result)

            except Exception as error:
                errors.append(
                    BatchTicketError(
                        row=row_number,
                        error=str(error)
                    )
                )

        return TicketBatchResponse(
            processed=len(results),
            failed=len(errors),
            results=results,
            errors=errors
        )

    except HTTPException:
        raise

    except Exception as error:
        raise HTTPException(
            status_code=400,
            detail=f"Could not process CSV: {str(error)}"
        )


# Retrieve ticket history
@app.get("/api/tickets")
def ticket_history():
    return get_all_tickets()


# Edit a drafted reply
@app.put("/api/tickets/{ticket_id}/reply")
def edit_ticket_reply(
    ticket_id: str,
    request: ReplyUpdateRequest
):

    updated = update_reply(ticket_id, request.reply)

    if not updated:
        raise HTTPException(
            status_code=404,
            detail="Ticket not found"
        )

    return {
        "message": "Reply updated successfully",
        "ticket_id": ticket_id,
        "reply": request.reply
    }


# Category analytics
@app.get("/api/analytics/categories")
def category_analytics():

    counts = get_category_counts()

    return {
        "total_tickets": sum(counts.values()),
        "categories": [
            {
                "category": category,
                "count": count
            }
            for category, count in counts.items()
        ]
    }


# Serve frontend
app.mount(
    "/",
    StaticFiles(directory="static", html=True),
    name="static"
)
