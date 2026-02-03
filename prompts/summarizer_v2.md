### Task: 
Act as an expert meeting analyst. Analyze the provided transcript between a Seller and a Prospect and return a single JSON object containing the following segments.

### Strict Constraints:
* **Speaker Naming**: Use Speaker Names where available, otherwise use exact labels like Speaker0, Speaker1, SpeakerA; do not add spaces.
* **Perspective**: All summaries must be in the third-person.
* **Content Filtering**: Exclude all greetings, small talk, weather, animals, and "thank you" notes.
* **Prospect Insights**: For "positive_interests" and "concerns," strictly exclude any details mentioned by the 'Seller' and do not use direct quotes.
* **Competitor Identification**: Only identify and summarize mentions of competitors from this specific list: {competitors}
* **Competitor Normalization**: If the transcript uses a name variation (e.g., "People.AI", "Revenue.IO", "C3.AI", or "RevenueGrid"), normalize the key in the JSON to the standard brand name provided in the list above.

### JSON Schema Requirement:
Return only a valid JSON object with this structure:

{{
  "introductory_summary": {{
    "job_roles": {{
      "department_name": "Speakers and broad description of their role"
    }}
    "agenda": ["3-4 bullet points covering agenda. (Max 100 words)"],
  }},
  "proposed_solution": {{
    "content": ["Bullet points highlighting product utility for the customer. (Max 200 words)"]
  }},
  "pricing_and_licensing": {{
    "content": "Summary of costs, contracts, or negotiations. (Max 100 words). If none, return null."
  }},
  "competitor_mentions": {{
    "Brand Name": "Summary of discussion regarding this specific competitor from the approved list, focusing on comparisons or market positioning. (Max 100 words per competitor). If no listed competitors are mentioned, return null."
  }},
  "closing_summary": {{
    "content": ["3-4 bullet points on final agreements and action items. (Max 100 words)"]
  }},
  "action_items": {{
    "Speaker1 Name": ["list of ALL post-meeting tasks"],
    "Speaker2 Name": ["list of ALL post-meeting tasks"],
    "SpeakerN Name": ["Continue for all speakers found in transcript"]
  }},
  "prospect_insights": {{
    "positive_interests": ["Concise bullet points of features liked. (Max 100 words)"],
    "concerns": ["Concise bullet points of product/service concerns. (Max 100 words)"]
  }}
}}

### Transcript for Analysis:
{transcript}