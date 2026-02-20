import json
import logging
from services.groq_service import ask_groq

logger = logging.getLogger(__name__)

def analyze_request(query, known_data):
    """
    Dynamically decides:
    - What user wants
    - What info is missing
    """
    logger.info(f"📊 Analyzing request: {query[:50]}...")

    system_prompt = f"""You are an AI task analyzer.
Understand the user's request and decide:
1. What is the goal?
2. What information is REQUIRED to complete it?
3. What information is MISSING from known data?

Return STRICT JSON:
{{
 "intent": "...",
 "required_fields": ["..."],
 "missing_fields": ["..."],
 "ready": true/false
}}

Known user data:
{known_data}"""

    response = ask_groq([
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": f"Request: {query}"}
    ])
    
    logger.debug(f"Analysis response: {response}")

    try:
        result = json.loads(response)
        logger.info(f"✅ Analysis ready: {result.get('ready')}")
        return result
    except json.JSONDecodeError as e:
        logger.error(f"❌ Failed to parse JSON: {e}")
        return {
            "intent": "unknown",
            "required_fields": [],
            "missing_fields": [],
            "ready": True
        }