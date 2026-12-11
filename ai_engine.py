
from schemas import TicketAnalysis


def contains_any(text, keywords):
    return any(word in text for word in keywords)


def analyze_ticket(message: str) -> TicketAnalysis:
    text = message.lower()

    # 1. CATEGORY CLASSIFICATION
    if contains_any(text, [
        "hacked", "stolen", "fraud", "scammed",
        "unauthorized access", "security breach",
        "data leak", "account compromised"
    ]):
        category = "Security"

    elif contains_any(text, [
        "refund", "charged", "payment", "billing",
        "transaction", "invoice", "double charge"
    ]):
        category = "Billing"

    elif contains_any(text, [
        "bug", "error", "crash", "crashing",
        "not working", "broken", "failed", "glitch"
    ]):
        category = "Bug Report"

    elif contains_any(text, [
        "password", "login", "log in", "account",
        "locked", "sign in", "reset"
    ]):
        category = "Account"

    else:
        category = "Other"


    # 2. PRIORITY CLASSIFICATION
    if category == "Security":
        priority = "P1"

    elif contains_any(text, [
        "critical", "emergency",
        "completely down", "urgent"
    ]):
        priority = "P1"

    elif contains_any(text, [
        "refund", "charged twice",
        "locked", "cannot login",
        "cannot log in", "can't log in",
        "unable to login", "unable to log in",
        "not working", "crash", "crashing",
        "cannot reset my password",
        "can't reset my password",
        "unable to reset password",
        "password reset failed",
        "cannot access my account"
    ]):
        priority = "P2"

    elif contains_any(text, [
        "delay", "problem", "issue", "error"
    ]):
        priority = "P3"

    else:
        priority = "P4"

    # 3. SENTIMENT DETECTION
    if contains_any(text, [
        "furious", "angry", "terrible",
        "unacceptable", "hate", "hacked",
        "stole", "fraud", "scammed",
        "unauthorized"
    ]):
        sentiment = "Angry"

    elif contains_any(text, [
        "frustrated", "disappointed",
        "annoyed", "upset", "waiting"
    ]):
        sentiment = "Frustrated"

    elif contains_any(text, [
        "thank", "great", "excellent", "happy"
    ]):
        sentiment = "Positive"

    else:
        sentiment = "Neutral"

    # 4. TEAM ROUTING
    teams = {
        "Security": "Security Team",
        "Billing": "Payments",
        "Bug Report": "Engineering",
        "Account": "Account Support",
        "Other": "General Support"
    }

    team = teams[category]

    # 5. DRAFT REPLY GENERATION
    replies = {
        "Security": (
            "We take security incidents very seriously. "
            "Our security team will urgently investigate "
            "your report. Please secure your account "
            "and avoid sharing passwords or verification codes."
        ),
        "Billing": (
            "We apologize for the inconvenience. "
            "Our payments team will review your transaction "
            "and assist you with the issue."
        ),
        "Bug Report": (
            "Thank you for reporting this issue. "
            "Our engineering team will investigate "
            "the problem and work towards a resolution."
        ),
        "Account": (
            "We understand your concern. "
            "Our account support team will help "
            "you resolve this account-related issue."
        ),
        "Other": (
            "Thank you for contacting us. "
            "Our support team will review your request "
            "and get back to you."
        )
    }

    return TicketAnalysis(
        category=category,
        priority=priority,
        sentiment=sentiment,
        team=team,
        reply=replies[category]
    )
