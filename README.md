<div align="center">

# SSO Auth for GDG on Campus Universitas Indonesia

🔵🔴🟡🟢

</div>

A small FastAPI service that signs students in with **SSO UI** and sends them to a Google Form with their details already filled in.

## How it works

1. A visitor opens `/`, which redirects to `/member`.
2. `/member` sends them to the SSO UI (CAS) login page.
3. SSO UI redirects back with a `ticket`, which the service validates.
4. The service looks up the faculty and study program in `parsed.json` using the student's organizational code.
5. The visitor lands on the Google Form with name, email, faculty, major, and batch prefilled.

Batch is derived from the first two digits of the NPM. Only 2024, 2025, and 2026 are filled in automatically.

## Endpoints

| Method | Path        | Description                                                      |
| ------ | ----------- | ---------------------------------------------------------------- |
| `GET`  | `/`         | Redirects to `/member`, keeping the query string                 |
| `GET`  | `/member`   | Runs the SSO login flow and redirects to the prefilled form      |
| `GET`  | `/validate` | Decodes a signed token (`?token=`) and returns its values as CSV |

## Getting started

You need Python 3 and an SSO UI account to complete the login flow.

1. Clone the repository:

```bash
git clone https://github.com/gdg-ui/sso-auth-gdg.git
cd sso-auth-gdg
```

2. Create a virtual environment and activate it:

```bash
python -m venv .venv
source .venv/bin/activate      # macOS / Linux
.venv\Scripts\activate         # Windows
```

3. Install the dependencies:

```bash
pip install -r requirements.txt
```

4. Copy `.env.example` to `.env` and fill in the values (see [Configuration](#configuration)).

5. Start the server from the project root:

```bash
uvicorn main:app --reload
```

The app runs at `http://127.0.0.1:8000`.

## Configuration

| Variable     | Description                                               |
| ------------ | --------------------------------------------------------- |
| `SECRET_KEY` | Key used to sign and verify tokens (HS256)                |
| `FORM_LINK`  | Base URL of the Google Form, without the `/viewform` part |

Always set `SECRET_KEY` to a long, random value. The fallback in the code is public, so tokens signed with it can be forged. You can generate a key with:

```bash
python -c "import secrets; print(secrets.token_urlsafe(32))"
```

If you use a different Google Form, update the entry IDs in `FORM_FIELD_ENTRIES` in `main.py`.

## Project structure

| File               | Purpose                                          |
| ------------------ | ------------------------------------------------ |
| `main.py`          | The FastAPI application                          |
| `parsed.json`      | Organizational codes mapped to faculty and major |
| `decode.py`        | Offline helper that verifies tokens from a file  |
| `requirements.txt` | Python dependencies                              |
| `vercel.json`      | Vercel deployment configuration                  |

## Deployment

The project is configured for [Vercel](https://vercel.com/) through `vercel.json`. Set `SECRET_KEY` and `FORM_LINK` in the project's environment variables before deploying.

## License

Released under the [MIT License](LICENSE).
