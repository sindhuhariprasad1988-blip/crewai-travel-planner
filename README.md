# CrewAI Travel Planner Agent

Week 4 Day 3 assignment (Social Eagle GenAI course): my first CrewAI agent.

The user types a city, and a **Local Travel Planner** agent suggests 3 places to visit there, each with a short practical tip.

## How it works

| Part | What it does |
|------|--------------|
| `Agent` | Local Travel Planner with a role, goal and backstory (writes for a first-time visitor with one day, avoids tourist traps, adds one tip). `verbose=True` shows the agent's work in the terminal. |
| `Task` | Asks for exactly 3 places in `{city}` (a historic place, a local experience, a view or nature spot). `expected_output` fixes the shape: 3 numbered lines, `<n>. <Place> - <why + tip>`, nothing else. |
| `Crew` | Puts the agent and task together. `crew.kickoff(inputs={"city": city})` fills the `{city}` placeholder and runs it. |

## Setup (Windows PowerShell)

CrewAI needs Python 3.13 (it does not install on 3.14 yet).

```powershell
py -3.13 -m venv venv
venv\Scripts\Activate.ps1
python -m pip install "crewai[google-genai]"

$env:GEMINI_API_KEY="your-key"
$env:MODEL="gemini/gemini-flash-lite-latest"

python travel_planner.py
```

I used the free Google Gemini API instead of OpenAI. CrewAI reads `MODEL` and the API key from environment variables, so no key is in the code. To use OpenAI, set `OPENAI_API_KEY` and `MODEL="openai/gpt-4o-mini"` instead.

## Sample runs

```
Which city? Jaipur
1. Amer Fort - hilltop fortress with a blend of Hindu and Mughal architecture and a mirror palace; go at 8:00 AM before the heat and crowds.
2. Jantar Mantar - UNESCO site with the world's largest stone astronomical instruments; late afternoon for softer light.
3. Johri Bazaar - traditional market for handmade jewellery and textiles; go just before sunset when the street food stalls come alive.
```

Tested with Jaipur, Goa, Madurai and Salem; the suggestions change for each city.

### Full verbose run (Goa)
![Goa verbose run](screenshots/run-goa-verbose.png)

### Jaipur
![Jaipur run](screenshots/run-jaipur.png)

### Madurai
![Madurai run](screenshots/run-madurai.png)

## What I learned

- **Backstory steers the output.** Saying who the planner writes for (first-time visitor, one day) gave short, practical answers with a tip each.
- **`expected_output` is an output contract.** Fixing the format to 3 numbered lines stopped the model from writing an essay.
- **Ambiguous input matters.** Typing just "Salem" gave Salem, Massachusetts (USA). The agent picks the most famous match unless the input says "Salem, Tamil Nadu".
- **Free APIs hit limits.** Gemini sometimes returned `503 high demand`; CrewAI retried and the next attempt worked.
- **Keys stay out of code.** The API key lives only in an environment variable.
