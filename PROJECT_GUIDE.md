# Cold Email Generator: Project Guide for Two People

## 1. What are we building?

A small web page that runs on your own computer. You enter an HR person's email address, and the project:

1. reads your resume,
2. writes a short cold email based on it,
3. shows you the email so you can check it,
4. sends it from your Gmail with your resume attached.

## 2. Who does what?

| | Person A: Frontend | Person B: Backend |
|---|---|---|
| **In one line** | Everything you see and click | Everything that happens behind the page |
| **Builds** | Form, draft editor, buttons, messages, history table | Resume reader, AI writer, email sender, history, server |
| **Uses** | HTML, CSS, JavaScript | Python |
| **Works in** | The `frontend` folder | The `backend` folder |
| **Needs secrets?** | No | Yes: an Anthropic API key and a Gmail app password |

Think of a restaurant. The frontend is the dining area and menu. The backend is the kitchen. The API is the waiter who carries orders in and food out.

## 3. How does it work?

```
 FRONTEND (Person A)                    BACKEND (Person B)

 You fill in the form
 and click Generate   --- request --->  Read the resume
                                        Ask Claude to write the email
 Show the draft       <-- response ---  Return subject + message

 You check and edit it
 and click Send       --- request --->  Send it through Gmail
                                        Save it in history
 Show "Email sent"    <-- response ---  Return "sent"
```

The frontend never talks to Claude or Gmail directly. Only the backend does, so your secrets stay out of the web page.

## 4. The agreement between A and B

This is the most important section. If both people follow it, you can work separately and your parts will fit together. If one person wants to change it, both must agree first.

| Action | Address | Frontend sends | Backend returns |
|---|---|---|---|
| Write a draft | `POST /api/generate` | `hr_email`, `company`, `role`, `job_description` | `subject`, `message`, `already_emailed` |
| Send the email | `POST /api/send` | `hr_email`, `company`, `role`, `subject`, `message` | `status` |
| Show history | `GET /api/history` | Nothing | A list with `hr_email`, `company`, `role`, `date` |

- Only `hr_email` must be filled in on the form. `company`, `role` and `job_description` can be empty.
- `already_emailed` is `true` or `false`. If it is `true`, the page shows a warning.
- If anything goes wrong, the backend returns `error` with a message the page can show.

**Example: the frontend sends**

```
{ "hr_email": "priya@acme.com", "company": "Acme",
  "role": "Backend Developer", "job_description": "" }
```

**Example: the backend returns**

```
{ "subject": "Backend Developer application",
  "message": "Hi Priya, ...",
  "already_emailed": false }
```

**Example: something went wrong**

```
{ "error": "Resume file not found." }
```

## 5. Words you will meet

| Word | Simple meaning |
|---|---|
| **Frontend** | The part of the project you see in the browser |
| **Backend** | The part that does the work behind the page |
| **Server** | A program that waits for requests and answers them |
| **API** | A set of addresses one program uses to ask another for something |
| **Request / response** | The question sent, and the answer that comes back |
| **JSON** | The text format used for the examples in section 4 |
| **Fake data** | Made-up answers used for testing before the real part is ready |
| **Library** | Code someone else wrote that we can use |
| **Virtual environment** | A private box that holds this project's Python libraries |
| **Prompt** | The instructions we send to the AI |
| **SMTP** | The standard way programs send email |
| **App password** | A special Gmail password for one program, separate from your normal one |
| **`.env` file** | A file on your computer that holds your secrets |
| **Git / GitHub** | Git tracks changes to code. GitHub lets two people share it |

## 6. Tools we will use

| Tool | Who | Used for |
|---|---|---|
| HTML | A | What is on the page |
| CSS | A | How the page looks |
| JavaScript | A | What happens when you click |
| Python | B | All backend code |
| Flask | B | The server that answers the frontend |
| `pypdf` | B | Reading the resume PDF |
| `anthropic` | B | Asking Claude to write the email |
| `smtplib` | B | Sending through Gmail (comes with Python) |
| `python-dotenv` | B | Loading secrets from `.env` |
| CSV file | B | Saving history (you can open it in Excel) |
| Git and GitHub | Both | Sharing code |

## 7. What the folder will look like at the end

```
cold email generator/
  PROJECT_GUIDE.md        this guide
  .gitignore              tells Git which files must stay private

  frontend/               PERSON A
    index.html            Phase A1: the page
    style.css             Phase A2: the design
    script.js             Phase A3-A5: buttons, messages, history
    api.js                Phase A3: fake data now, real backend later

  backend/                PERSON B
    requirements.txt      Phase 0: list of libraries
    resume_reader.py      Phase B1
    email_writer.py       Phase B2
    email_sender.py       Phase B3
    app.py                Phase B4: the server
    history.py            Phase B5
    resume.pdf            private, never upload
    .env                  private, never upload
    history.csv           private, created by the program
```

## 8. The plan at a glance

| Phase | Person A: Frontend | Person B: Backend |
|---|---|---|
| **0** | **Together:** setup and agreement | **Together:** setup and agreement |
| **1** | Build the page | Read the resume |
| **2** | Make it look good | Write the email with AI |
| **3** | Make the buttons work with fake data | Send an email |
| **4** | Show loading, errors and warnings | Build the server |
| **5** | Show the history table | Save the history |
| **6** | **Together:** connect both parts | **Together:** connect both parts |
| **7** | **Together:** test and go live | **Together:** test and go live |

In Phases 1-5 you can both work at the same time. Neither person has to wait for the other.

## 9. Phase 0: Setup (together)

- **Goal:** both people can run the project and share code.
- **You do:** create a private GitHub repository, the two folders and `.gitignore`. Person B also creates a virtual environment and `requirements.txt`.
- **You both learn:** how to save changes with Git and share them on GitHub.
- **Done when:** each person can upload a small change and the other can download it, and you have both read section 4.
- **Watch out:** add `.env`, `resume.pdf` and `history.csv` to `.gitignore` before the first upload.

## 10. Person A: Frontend phases

### Phase A1: Build the page

- **Goal:** put everything on the page, without any design yet.
- **You build:** `index.html`, with boxes for HR email, company, role and job description, a draft area, and Generate, Regenerate and Send buttons.
- **You learn:** HTML tags, forms and labels.
- **Done when:** you open the file in a browser and see every box and button.

### Phase A2: Make it look good

- **Goal:** make the page clear and easy to use.
- **You build:** `style.css`.
- **You learn:** colours, spacing, layout, and fitting a phone-sized screen.
- **Done when:** the page looks tidy in both a wide and a narrow window.

### Phase A3: Make the buttons work with fake data

- **Goal:** make the page behave like the finished project, without the backend.
- **You build:** `api.js`, which returns made-up answers in the format from section 4, and `script.js`, which handles the clicks.
- **You learn:** JavaScript functions, click events, and reading and filling boxes.
- **Done when:** Generate shows a fake draft you can edit, and Send shows "Email sent".

### Phase A4: Show loading, errors and warnings

- **Goal:** always tell the user what is happening.
- **You build:** a "Writing your email..." message, error messages, an "already emailed" warning, and a check that the HR email looks valid.
- **You learn:** showing and hiding parts of a page, and checking input.
- **Done when:** you can make each message appear using fake data.
- **Watch out:** turn the Send button off while sending, so a double click cannot send two emails.

### Phase A5: Show the history table

- **Goal:** show who has been emailed.
- **You build:** a table filled from fake history data.
- **You learn:** lists, loops, and adding rows with JavaScript.
- **Done when:** the table shows three fake rows, and a friendly message when the list is empty.

## 11. Person B: Backend phases

### Phase B1: Read the resume

- **Goal:** turn `resume.pdf` into text that Python can use.
- **You build:** `resume_reader.py`.
- **You learn:** functions, files, using a library, and handling a missing file.
- **Done when:** the resume's text appears in the terminal.
- **Watch out:** a scanned picture gives no text. Use a PDF exported from Word or Google Docs.

### Phase B2: Write the email with AI

- **Goal:** turn resume text and job details into a subject and a message.
- **You need:** an Anthropic API key. It is paid, based on how much you use.
- **You build:** `.env` and `email_writer.py`.
- **You learn:** using an API, keeping a key secret, and writing a good prompt.
- **Done when:** a draft appears in the terminal and every fact in it is true.
- **Watch out:** AI can invent things, so always check the draft.

### Phase B3: Send an email

- **Goal:** send an email with the resume attached.
- **You need:** a Gmail app password. Google requires 2-Step Verification to be on first.
- **You build:** `email_sender.py`.
- **You learn:** SMTP and attachments.
- **Done when:** a test email arrives in **your own inbox**.

### Phase B4: Build the server

- **Goal:** let a web page use your Python functions.
- **You build:** `app.py`, with the generate and send addresses from section 4.
- **You learn:** servers, requests, responses and JSON.
- **Done when:** a test request to each address returns the format from section 4.
- **Watch out:** run the server only on your own computer. Anyone who can reach it could send email as you.

### Phase B5: Save the history

- **Goal:** remember who was emailed.
- **You build:** `history.py` and the history address, and fill in `already_emailed`.
- **You learn:** saving data so it is still there after the program closes.
- **Done when:** a sent email appears in the history, and the same address then returns `already_emailed: true`.

## 12. Phase 6: Connect both parts (together)

- **Goal:** replace the fake data with the real backend.
- **Person A does:** change `api.js` so it calls the real addresses.
- **Person B does:** make the server also open the web page, and fix any answer that does not match section 4.
- **You both learn:** how to find out which side a problem is on.
- **Done when:** you can generate, edit and send a test email to yourselves from the page.

**At this point you have a working project.**

## 13. Phase 7: Test and go live (together)

- **Goal:** make it safe to use with real HR contacts.
- **You do:** test a wrong email format, a missing resume, a wrong app password and no internet. Swap roles, so each person tests the other's part.
- **Done when:** every mistake shows a helpful message instead of a crash. Then send your first real email.

## 14. How to work as a team

1. Work only in your own folder. This avoids changing the same file.
2. Download the latest code before you start, and upload your work when you finish.
3. Talk before you change anything in section 4.
4. After each phase, show your work and explain it to the other person. Both of you should understand the whole project.

## 15. Safety rules

1. **Never upload or share `.env`**, and never paste keys into code or chat.
2. **Test with your own address** until Phase 7 is finished.
3. **Read every email before sending.** A sent email cannot be taken back.
4. **Send a few good emails, not hundreds.** Bulk sending can get your Gmail limited or marked as spam.
5. **Know where your data goes.** The resume text is sent to Claude's API to write the email.

## 16. Progress

**Together**

- [ ] Phase 0: Setup and agreement
- [ ] Phase 6: Connect both parts
- [ ] Phase 7: Test and go live

**Person A: Frontend**

- [ ] A1: Build the page
- [ ] A2: Make it look good
- [ ] A3: Buttons with fake data
- [ ] A4: Loading, errors and warnings
- [ ] A5: History table

**Person B: Backend**

- [ ] B1: Read the resume
- [ ] B2: Write the email with AI
- [ ] B3: Send an email
- [ ] B4: Build the server
- [ ] B5: Save the history
