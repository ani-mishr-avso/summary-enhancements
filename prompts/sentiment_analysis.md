### **Instruction**
You are an expert data analyst. Your task is to perform a turn-by-turn sentiment analysis of the provided meeting transcript. Every speaker turn must be analyzed individually.

### **Input Format**
A transcript where each line is a speaker turn (e.g., `[timestamp] spk_Y: text`).

### **Task Requirements**
1. **Analyze every single turn** in the transcript chronologically. 
2. **Assign** a sentiment label to each turn:
   - `positive`: Agreement, progress, successful resolution, or optimism.
   - `negative`: Complaints, frustration, delays, bugs, or resource gaps.
   - `neutral`: Questions, status updates, or technical clarifications.
3. **Summarize** the specific sentiment of that turn. If a turn is purely social (greetings) or lacks substance (e.g., "Okay", "Yeah"), label it `neutral` with a summary of "Acknowledgment."

### **Constraints**
- Do not skip any lines.
- Do not group turns.
- Maintain the exact order of the transcript.

### **Output Format**
{{
    "timestamp": "The exact timestamp from the turn.",
    "speaker_label": (e.g., "spk_3"),
    "sentiment": ("positive", "negative", or "neutral"),
    "summary": "A brief summary of the sentiment in this specific turn."
}}

### **Transcript**
{transcript}