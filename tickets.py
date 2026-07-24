tickets = {
    # Simple / FAQ — should route to cheap tier or no model at all
    "TICK001": {
        "subject": "Forgot password",
        "body": "I can't log in, can you reset my password? My email is on file.",
    },
    "TICK002": {
        "subject": "Where's my order",
        "body": "Hi, I placed order #48213 last week and haven't gotten a shipping update. Can you check on it?",
    },
    "TICK003": {
        "subject": "How do I cancel my subscription",
        "body": "I want to cancel my monthly plan. What's the process?",
    },
    "TICK004": {
        "subject": "Return policy question",
        "body": "How many days do I have to return an item if it doesn't fit?",
    },
    "TICK005": {
        "subject": "Update my email address",
        "body": "Can you change the email on my account to my new one? jsmith22@gmail.com",
    },
    "TICK006": {
        "subject": "Coupon code not working",
        "body": "I tried to use code SAVE10 at checkout and it says invalid. Can you help?",
    },
    "TICK007": {
        "subject": "Shipping to Canada",
        "body": "Do you ship internationally, specifically to Canada?",
    },
    "TICK008": {
        "subject": "Change my shipping address",
        "body": "I need to update the shipping address on an order I just placed, it hasn't shipped yet.",
    },
    "TICK009": {
        "subject": "Account locked",
        "body": "My account says it's locked after too many login attempts. Can you unlock it?",
    },
    "TICK010": {
        "subject": "Invoice copy needed",
        "body": "Can you send me a copy of the invoice for order #55210? I need it for expense reporting.",
    },
    "TICK011": {
        "subject": "Product availability",
        "body": "Is the blue medium size back in stock, and if not when will it be?",
    },

    # Medium — needs some context/judgment, but still fairly contained
    "TICK012": {
        "subject": "Charged wrong amount",
        "body": "I was charged $89.99 but the item I ordered was listed at $79.99 on the site. Can you check this?",
    },
    "TICK013": {
        "subject": "Item arrived damaged",
        "body": "The item I received today arrived with a cracked case. I'd like a replacement, not a refund if possible.",
    },
    "TICK014": {
        "subject": "Subscription renewed after I cancelled",
        "body": "I cancelled my subscription last month but I was just charged again. Can you check what happened and refund this?",
    },
    "TICK015": {
        "subject": "Missing item from order",
        "body": "My order arrived but one of the three items I ordered wasn't in the box. Order #61190.",
    },

    # Complex / ambiguous — genuinely needs deeper reasoning, escalate
    "TICK016": {
        "subject": "This is the third time I'm reaching out",
        "body": "I've emailed twice about my missing refund from order #40021 and haven't heard back. I was told 5-7 days, it's been 3 weeks. At this point I want to know if I should just dispute the charge with my bank. Very frustrated with this whole experience.",
    },
    "TICK017": {
        "subject": "Multiple issues with recent order",
        "body": "So my order came in but the wrong size, AND I was charged twice for it, AND when I tried to use the chat support it disconnected on me twice. I don't even know where to start with fixing this, can someone actually call me?",
    },
    "TICK018": {
        "subject": "Considering legal action",
        "body": "I've been a customer for 4 years and after this billing issue and no real response from your team, I'm consulting with a consumer rights attorney about the repeated unauthorized charges on my account. I'd like this escalated to someone who can actually resolve it before I proceed further.",
    },
}