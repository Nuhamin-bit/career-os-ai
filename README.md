# Career OS AI: Resume & Job Match Analyzer

Career OS AI is a FastAPI application I built during my own job search. It uses OpenAI's GPT models to review a resume against a job description the way a recruiter would, suggest ATS improvements, and keep track of applications.

## What it does

| Endpoint | What it does |
|---|---|
| `POST /analyze-job` | Gives a hire score (0–10), strengths, weaknesses and a recommendation (Apply / Maybe / No) |
| `POST /optimize-resume` | Lists missing keywords, an ATS match score (0–100) and specific rewrite suggestions, using only experience already in the resume |
| `POST /applications` | Saves an application (company, role, status), with an optional AI analysis |
| `GET /applications` | Lists all saved applications |
| `PATCH /applications/{id}` | Updates an application's status, for example from Applied to Interview |

## Tech stack

| Technology | Purpose |
|---|---|
| Python | Core language |
| FastAPI | Backend API |
| OpenAI API | AI analysis |
| SQLAlchemy + SQLite | Application tracker database |
| Pydantic | Request validation |
| python-dotenv | Keeps the API key out of the code |

## Project structure

```
career-os-ai/
├── main.py              # API endpoints
├── backend/
│   ├── ai.py            # Prompts and OpenAI calls
│   ├── database.py      # Database connection
│   └── models.py        # Application table
├── requirements.txt
├── .env.example         # Copy to .env and add your key
└── README.md
```

## Run it

1. Clone the repo:
   ```bash
   git clone https://github.com/Nuhamin-bit/career-os-ai.git
   cd career-os-ai
   ```
2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   venv\Scripts\activate        # Windows
   source venv/bin/activate     # Mac/Linux
   ```
3. Install the requirements:
   ```bash
   pip install -r requirements.txt
   ```
4. Copy `.env.example` to `.env` and add your OpenAI API key:
   ```
   OPENAI_API_KEY=your_api_key_here
   ```
5. Start the server:
   ```bash
   uvicorn main:app --reload
   ```
6. Open **http://127.0.0.1:8000/docs** to try every endpoint in your browser.

## Example

**Request** to `/analyze-job`:
```json
{
  "job_description": "Security Analyst position requiring cloud security and Python experience...",
  "resume": "Cybersecurity graduate student with AWS and Python projects..."
}
```

**Response:**
```json
{
  "analysis": "Hire Score: 8/10\n\nStrengths:\n- Relevant cybersecurity education\n- AWS project experience\n\nWeaknesses:\n- Limited professional security experience\n\nRecommendation: Apply"
}
```

## Responsible AI and privacy

- **Resumes contain personal data.** Everything you submit is sent to OpenAI for analysis. Remove phone numbers and addresses before testing, and don't submit other people's resumes without their consent.
- **The API key stays secret.** It lives in `.env`, which is excluded from GitHub by `.gitignore`. Never commit it.
- **AI scores are guidance, not decisions.** A hire score from a language model can be inconsistent or biased. Use it to find gaps in your own resume, not to screen other people.
- **No invented experience.** The resume prompt tells the model to use only what is already in the resume.

## Future enhancements

- PDF resume upload
- Simple web front end
- Multi-job comparison dashboard
- User accounts and authentication
- Cloud deployment on AWS with RDS

## Author

**Nuhamin H. Tesfay** · M.S. Cybersecurity Candidate, Marymount University (December 2026)
AI governance, risk and enablement · [Portfolio](https://nuhamin-bit.github.io) · [LinkedIn](https://www.linkedin.com/in/nuhamintesfay)
