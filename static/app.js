
let currentTicketId = null;

// 1. Process a single ticket
async function triageTicket() {
    const message = document.getElementById("message").value.trim();
    const ticketId = document.getElementById("ticketId").value.trim();
    const status = document.getElementById("status");

    if (!message) {
        status.textContent = "Please enter a ticket message.";
        return;
    }

    status.textContent = "Processing ticket...";

    try {
        const response = await fetch("/api/triage", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({
                ticket_id: ticketId || "AUTO",
                message: message
            })
        });

        const data = await response.json();
        if (!response.ok) throw new Error(data.detail || "Processing failed");

        displayResult(data);
        status.textContent = "Ticket processed successfully!";

        loadAnalytics();
        loadTickets();

    } catch (error) {
        status.textContent = error.message;
    }
}

// 2. Display classification result
function displayResult(data) {
    currentTicketId = data.ticket_id;

    document.getElementById("resultId").textContent = data.ticket_id;
    document.getElementById("category").textContent = data.category;
    document.getElementById("priority").textContent = data.priority;
    document.getElementById("sentiment").textContent = data.sentiment;
    document.getElementById("team").textContent = data.team;
    document.getElementById("reply").value = data.reply;

    document.getElementById("result").hidden = false;
}

// 3. Load sample ticket
function loadSample() {
    document.getElementById("ticketId").value = "";
    document.getElementById("message").value =
        "I was charged twice for my subscription. Please refund the extra payment.";
}

// 4. Copy drafted reply
async function copyReply() {
    const reply = document.getElementById("reply").value;

    try {
        await navigator.clipboard.writeText(reply);
        document.getElementById("replyStatus").textContent = "Reply copied!";
    } catch {
        document.getElementById("replyStatus").textContent = "Could not copy reply.";
    }
}

// 5. Save edited reply
async function saveReply() {
    if (!currentTicketId) return;

    const reply = document.getElementById("reply").value;

    try {
        const response = await fetch(
            `/api/tickets/${encodeURIComponent(currentTicketId)}/reply`,
            {
                method: "PUT",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ reply: reply })
            }
        );

        const data = await response.json();
        if (!response.ok) throw new Error(data.detail || "Save failed");

        document.getElementById("replyStatus").textContent =
            "Reply saved successfully!";

        loadTickets();

    } catch (error) {
        document.getElementById("replyStatus").textContent = error.message;
    }
}

// 6. Upload and process CSV
async function uploadCSV() {
    const file = document.getElementById("csvFile").files[0];
    const status = document.getElementById("batchStatus");

    if (!file) {
        status.textContent = "Please select a CSV file.";
        return;
    }

    const formData = new FormData();
    formData.append("file", file);

    status.textContent = "Processing CSV...";

    try {
        const response = await fetch("/api/triage/batch", {
            method: "POST",
            body: formData
        });

        const data = await response.json();
        if (!response.ok) throw new Error(data.detail || "CSV processing failed");

        status.textContent =
            `Processed: ${data.processed} | Failed: ${data.failed}`;

        const container = document.getElementById("batchResults");
        container.innerHTML = "";

        data.results.forEach(ticket => {
            const item = document.createElement("div");
            item.className = "ticket-item";
            item.textContent =
                `${ticket.ticket_id} | ${ticket.category} | ${ticket.priority} | ${ticket.team}`;
            container.appendChild(item);
        });

        data.errors.forEach(error => {
            const item = document.createElement("p");
            item.textContent = `Row ${error.row}: ${error.error}`;
            container.appendChild(item);
        });

        loadAnalytics();
        loadTickets();

    } catch (error) {
        status.textContent = error.message;
    }
}

// 7. Load category analytics
async function loadAnalytics() {
    try {
        const response = await fetch("/api/analytics/categories");
        if (!response.ok) throw new Error("Analytics unavailable");

        const data = await response.json();
        const container = document.getElementById("analyticsData");

        container.innerHTML = `<p><strong>Total Tickets: ${data.total_tickets}</strong></p>`;

        data.categories.forEach(item => {
            const p = document.createElement("p");
            p.textContent = `${item.category}: ${item.count} tickets`;
            container.appendChild(p);
        });

    } catch (error) {
        document.getElementById("analyticsData").textContent = error.message;
    }
}

// 8. Load recent ticket history
async function loadTickets() {
    try {
        const response = await fetch("/api/tickets");
        if (!response.ok) throw new Error("Could not load tickets");

        const tickets = await response.json();
        const container = document.getElementById("ticketHistory");

        container.innerHTML = "";

        tickets.forEach(ticket => {
            const item = document.createElement("div");
            item.className = "ticket-item";

            const title = document.createElement("h3");
            title.textContent = ticket.ticket_id;

            const message = document.createElement("p");
            message.textContent = ticket.message;

            const details = document.createElement("p");
            details.textContent =
                `${ticket.category} | ${ticket.priority} | ${ticket.sentiment} | ${ticket.team}`;

            const reply = document.createElement("p");
            reply.textContent = `Reply: ${ticket.reply}`;

            item.append(title, message, details, reply);
            container.appendChild(item);
        });

    } catch (error) {
        document.getElementById("ticketHistory").textContent = error.message;
    }
}

// Load dashboard data when page opens
document.addEventListener("DOMContentLoaded", () => {
    loadAnalytics();
    loadTickets();
});
