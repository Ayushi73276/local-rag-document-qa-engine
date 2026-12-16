SAMPLE_DOCUMENTS = [
    {
        "source": "Enterprise_Security_Policy_2026.pdf",
        "text": (
            "All employees working remotely must connect through the corporate WireGuard VPN before accessing internal staging or production databases. "
            "Hardware FIDO2 security keys or authenticator-based Multi-Factor Authentication (MFA) are mandatory for all cloud console logins. "
            "Confidential customer datasets must never be stored on unencrypted personal USB drives or public cloud storage buckets. "
            "Password rotation is enforced every 90 days with a minimum length of 14 characters, and suspected phishing emails must be reported to security-ops within 15 minutes."
        )
    },
    {
        "source": "Cloud_API_SLA_Architecture.pdf",
        "text": (
            "Our production inference API guarantees a 99.95% monthly uptime SLA for Enterprise tier subscribers. "
            "Standard tier API keys are rate-limited to 120 requests per minute, whereas Enterprise keys support up to 2,500 requests per minute with burst autoscaling. "
            "If an upstream microservice experiences latency exceeding 800 milliseconds, the circuit breaker automatically routes traffic to the warm standby cluster in Mumbai (ap-south-1). "
            "All REST payloads must use UTF-8 JSON encoding and include a valid Bearer JWT token in the Authorization header."
        )
    },
    {
        "source": "Employee_Expense_Handbook.pdf",
        "text": (
            "Employees traveling for client deployments are eligible for daily meal reimbursements up to INR 1,800 per day with itemized GST receipts. "
            "Domestic economy flight bookings must be submitted through the internal travel portal at least 10 days prior to departure for automatic manager approval. "
            "Home internet broadband bills are reimbursed up to INR 1,200 per month under the Hybrid Work Wellness allowance. "
            "Expense claims submitted more than 30 days after the transaction date require Vice President finance sign-off."
        )
    }
]
