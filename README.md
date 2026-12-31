# 🦾 Dr. Doom AI — Virtual Assistant Studio

### Your Personal AI Assistant. Your Virtual Physician. One Intelligent Platform.

<p align="center">
  <b>Designed, Developed & Maintained by Er. Pankaj Kumar</b>
  <br>
  <i>© 2026 Er. Pankaj Kumar. All Rights Reserved.</i>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/AI-Powered-8A2BE2?style=for-the-badge&logo=probot&logoColor=white" alt="AI Powered">
  <img src="https://img.shields.io/badge/Google-Gemini-4285F4?style=for-the-badge&logo=google&logoColor=white" alt="Google Gemini">
  <img src="https://img.shields.io/badge/Python-FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white" alt="Python FastAPI">
  <img src="https://img.shields.io/badge/JavaScript-Frontend-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black" alt="JavaScript">
  <img src="https://img.shields.io/badge/Deployment-Render-success?style=for-the-badge&logo=render&logoColor=white" alt="Render">
  <img src="https://img.shields.io/badge/License-MIT-green?style=for-the-badge" alt="MIT License">
</p>

---

## 🌐 Live Demo

<p align="center">
  <a href="https://dr-doom.onrender.com/">
    <img src="https://img.shields.io/badge/🚀_LIVE_DEMO-Launch_Dr._Doom_AI-8A2BE2?style=for-the-badge&logo=googlechrome&logoColor=white" alt="Launch Dr. Doom AI">
  </a>
  <br><br>
  <b>Experience Dr. Doom AI directly in your browser!</b>
  <br>
  <a href="https://dr-doom.onrender.com/">https://dr-doom.onrender.com/</a>
</p>

---

## 🚀 About the Project

**Dr. Doom AI — Virtual Assistant Studio** is an AI-powered virtual assistant platform developed by **Er. Pankaj Kumar**. It combines everyday AI conversations with a specialized virtual physician experience in one interactive application.

The platform provides two intelligent experiences:

- 🧠 **Normal AI Assistant Mode:** An everyday AI companion for general conversations, answering questions, date and time assistance, jokes, and casual interactions.
- 🩺 **Virtual Physician Mode:** A healthcare-oriented conversational environment featuring 19 virtual medical specialist personas, including a Psychologist, with individual doctor identities, customized voices, and interactive consultation interfaces.

Built with modern web technologies and Google's Gemini AI, Dr. Doom AI explores the practical applications of conversational AI, voice interaction, speech processing, and digital assistant experiences.

> **One AI Platform. Two Experiences. Nineteen Virtual Specialists.**

## ✨ Key Features

### 🧠 1. AI Assistant Mode

Your everyday AI-powered virtual companion.

- Intelligent AI-powered conversations.
- General questions and answers.
- Date and time assistance.
- Jokes, entertainment, and casual conversations.
- Interactive chat experience.
- Voice-enabled interaction.

### 🩺 2. Virtual Physician Mode — 19 Specialist Personas

An interactive virtual physician environment featuring 19 specialized medical personas, including a Psychologist.

- 19 virtual medical specialist profiles.
- Individual doctor names and logos.
- Dedicated specialist identities.
- Gender-matched voice tuning.
- Specialist-oriented conversational experiences.
- Interactive virtual consultation interface.

### 🎙️ 3. Advanced Voice Interaction

Experience hands-free interaction with voice-enabled functionality.

- Voice input and speech recognition.
- Text-to-speech responses.
- Gender-matched voice customization.
- `AUTO ON` hands-free listening mode.
- Automatic listening and voice interaction.
- Microphone-based audio fallback when browser speech recognition repeatedly fails.
- Gemini-powered audio transcription and response workflow.

### 📹 4. Interactive Voice & Video Call Interface

An interactive consultation-style communication experience.

- Voice-call interface.
- Video-call interface.
- Doctor-focused consultation screen.
- Interactive call controls.
- Engaging virtual consultation experience.

*The interface does not represent a verified connection to a licensed medical professional.*

### 📚 5. Personal Productivity & Management

Organize your AI interactions with integrated workspace features.

| Feature | Description |
|---|---|
| 📓 Notebook | Maintain personal notes and important information. |
| 📚 Library | Organize and access saved resources. |
| 📅 Schedule | Manage schedules and planned activities. |
| 🕘 History | Review previous conversations. |
| 💬 WhatsApp Sharing | Share supported content through WhatsApp. |

### 🎨 6. Interactive User Experience

- Dual-mode assistant environment.
- Dedicated virtual physician identities and branding.
- Responsive web interface.
- Interactive voice and video call screens.
- Integrated assistant and productivity experience.
- Visual assets and interactive frontend components.

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| HTML5 | Application structure |
| CSS3 | Styling and responsive interface |
| JavaScript | Frontend functionality |
| Python | Backend development |
| FastAPI | Backend API services |
| Google Gemini API | AI-powered conversations |
| Speech Recognition | Voice input |
| Text-to-Speech | Spoken AI responses |
| Web Audio | Microphone audio processing |
| Render | Full-stack application deployment |
| Vercel | Static frontend hosting |

---

## 📂 Project Structure

```text
dr_doom_ai_project/
│
├── index.html
├── server.py
├── requirements.txt
├── .env.example
├── vercel.json
├── render.yaml
├── .gitignore
├── LICENSE
├── README.md
│
├── tests/
│   └── Backend regression tests
│
└── assets/
    ├── doctor_avatar.png
    └── doom_bg.png
```

| File / Folder | Description |
|---|---|
| `index.html` | Main frontend application |
| `server.py` | FastAPI backend and Gemini integration |
| `requirements.txt` | Python dependencies |
| `.env.example` | Environment variable template |
| `vercel.json` | Vercel hosting configuration |
| `render.yaml` | Render deployment configuration |
| `.gitignore` | Git exclusion rules |
| `tests/` | Backend regression tests |
| `assets/` | Application images and visual resources |
| `LICENSE` | MIT License |

---

## 💻 Installation & Local Setup

Follow these steps to run Dr. Doom AI locally on your computer.

### Step 1: Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git
```

Navigate to the project directory:

```bash
cd YOUR_REPOSITORY
```

### Step 2: Install Python Dependencies

Make sure Python is installed on your system.

```powershell
py -m pip install -r requirements.txt
```

### Step 3: Configure Google Gemini API

Create a `.env` file in the root project directory.

Copy the contents of `.env.example` and configure your credentials:

```env
GEMINI_API_KEY=your_gemini_api_key_here
PORT=8000
```

Replace the placeholder with your actual Gemini API key.

**Important:**
- Never expose your API key in frontend JavaScript or HTML.
- Never upload your `.env` file to GitHub.
- Keep API credentials secure using environment variables.

### Step 4: Start the Backend Server

```powershell
py server.py
```

### Step 5: Open the Application

Visit the following URL in your browser:

```text
http://localhost:8000
```

Your Dr. Doom AI application should now be accessible locally.

**Voice interaction:** If browser speech recognition repeatedly fails, the application can use its microphone audio fallback, recording up to 8 seconds and sending audio to Gemini for transcription and response generation.

**Important:** Running `python -m http.server 8000` only serves static frontend files. It does not start the FastAPI backend or enable live Gemini API communication.

---

## 🧪 Run Backend Tests

The project includes backend regression tests.

Execute:

```powershell
py -m unittest discover -s tests
```

This command runs the available backend tests to help identify errors and regressions during development.

---

## 🚀 Deployment Guide

### Option 1: Deploy Full Application on Render (Recommended)

Render is the recommended deployment option because the included configuration supports hosting the FastAPI backend and frontend from the same service.

**Deployment steps:**

1. Push your project to GitHub.
2. Sign in to [Render](https://render.com).
3. Select **New → Blueprint**.
4. Connect your GitHub repository.
5. Allow Render to detect the `render.yaml` configuration.
6. Configure `GEMINI_API_KEY` in the service environment settings.
7. Start the deployment.
8. Wait for the `/health` endpoint check to pass.
9. Open your deployed application URL.

**Live Application:**

🔗 https://dr-doom.onrender.com/

**Deployment benefits:**

- Frontend and backend hosted together.
- Same-origin API communication.
- Gemini API integration.
- Backend-powered AI responses.
- Support for configured upload and streaming endpoints.

### Option 2: Deploy Frontend on Vercel

The included `vercel.json` supports static frontend hosting.

**Deployment steps:**

1. Push the repository to GitHub.
2. Open [Vercel](https://vercel.com).
3. Import your GitHub repository.
4. Configure the project settings.
5. Deploy the application.

**Important:** The current Vercel configuration only serves the static frontend. It does not automatically deploy the FastAPI backend. Live Gemini functionality requires a separately hosted backend, a configured frontend API URL, and appropriate CORS settings.

---

## 🔐 Security & Environment Configuration

Security is important when developing AI-powered applications.

- Store Gemini API credentials in environment variables.
- Never hardcode API keys in JavaScript or HTML.
- Never commit `.env` files.
- Keep `.env.example` free from actual secrets.
- Configure production credentials through hosting-provider environment settings.
- Avoid exposing sensitive user information in application logs.

---

## ⚠️ Medical Disclaimer

**Dr. Doom AI is an educational and demonstration-oriented virtual assistant.**

The virtual physician personas are AI-generated conversational experiences and do not replace:

- Professional medical diagnosis.
- Qualified healthcare professionals.
- Medical prescriptions.
- Emergency medical treatment.
- In-person clinical consultations.

AI-generated medical information may be inaccurate or incomplete. Always consult a qualified healthcare professional before making medical decisions.

**Emergency assistance in India:**

- Emergency Helpline: **112**
- Ambulance Service: **108**

---

## 🤝 Contributing

Contributions, suggestions, and improvements are welcome.

If you want to contribute:

1. Fork this repository.
2. Create a feature branch.
3. Implement your improvements.
4. Test your changes.
5. Submit a pull request.

```bash
git checkout -b feature/your-feature
git add .
git commit -m "Add: your feature description"
git push origin feature/your-feature
```

---

## 📌 Future Enhancements

Potential areas for future development:

- Enhanced conversational memory.
- Improved AI personalization.
- More advanced voice interaction.
- Improved specialist-specific response handling.
- Enhanced privacy and data management.
- Additional productivity integrations.
- Improved mobile experience.

---

## 👨‍💻 Developer & Project Credits

<p align="center">
  <b>Designed, Developed & Maintained by</b>
  <br><br>
  <h2>Er. Pankaj Kumar</h2>
  <b>Software Developer | Full Stack Developer | AI Enthusiast</b>
  <br><br>
  <a href="https://github.com/pankajkumar952">
    <img src="https://img.shields.io/badge/GitHub-Pankaj_Kumar-181717?style=for-the-badge&logo=github" alt="GitHub">
  </a>
  <a href="https://www.linkedin.com/in/pankaj-kumar-0b82a8238/">
    <img src="https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=for-the-badge&logo=linkedin" alt="LinkedIn">
  </a>
  <br><br>
  <b>© 2026 Er. Pankaj Kumar</b>
  <br>
  <i>Built with innovation, creativity, and a passion for AI.</i>
</p>

---

## 📜 License

This project is distributed under the **MIT License**.

See the [LICENSE](LICENSE) file for more information.

---

<p align="center">
  <b>🦾 DR. DOOM AI</b>
  <br>
  <i>Intelligence Meets Innovation.</i>
  <br><br>
  <a href="https://dr-doom.onrender.com/">
    <img src="https://img.shields.io/badge/TRY_IT_NOW-Visit_Live_Application-8A2BE2?style=for-the-badge" alt="Try Dr. Doom AI">
  </a>
  <br><br>
  ⭐ If you like this project, consider giving it a star on GitHub!
</p>