# 🌐 Threat Analyst Crew - Web Application Guide

## ✅ Your Web App is Ready!

You now have a fully functional web application that runs your Threat Analyst Crew!

## 🚀 How to Use:

### Step 1: Start the Flask Server

The server is already running! If you need to restart it:

```bash
cd "/home/saleha-mehmood/Downloads/crew ai class assignment"
source .venv/bin/activate
python app.py
```

You should see:
```
Starting Threat Analyst Crew Web Application
Flask server starting on http://localhost:5000
```

### Step 2: Open the Web Interface

**Option 1: Direct File Access**
```bash
# Open index.html in your browser
firefox index.html
# or
google-chrome index.html
# or
xdg-open index.html
```

**Option 2: Manual**
1. Open your web browser
2. Press `Ctrl+O` (or Cmd+O on Mac)
3. Navigate to: `/home/saleha-mehmood/Downloads/crew ai class assignment/index.html`
4. Click "Open"

### Step 3: Use the Application

1. **Enter a Threat Topic** in the input field
   - Examples:
     - "Analyze the recent Akira Ransomware attack"
     - "Log4Shell vulnerability CVE-2021-44228 exploitation"
     - "MOVEit Transfer vulnerability by Cl0p ransomware"

2. **Click "Generate Security Bulletin"**
   - The app will show a loading spinner
   - The crew runs in the background (1-3 minutes)
   - Progress: Threat Researcher → Vulnerability Analyst → Report Writer

3. **View Your Security Bulletin**
   - Automatically formatted with:
     - **SUMMARY** section
     - **TECHNICAL IMPACT** section  
     - **RECOMMENDED ACTIONS** section

4. **Export Your Results**
   - Click "Copy to Clipboard" to copy the text
   - Click "Download as TXT" to save as a file
   - Click "New Analysis" to analyze another threat

## 📁 Files Created:

### 1. `app.py` (Flask Backend)
- Hosts the Crew.AI logic
- POST endpoint: `/run_crew`
- Health check endpoint: `/health`
- CORS enabled for frontend access
- Uses Groq AI (FREE, fast, reliable)

### 2. `index.html` (Frontend)
- Modern, responsive UI with Tailwind CSS
- Clean, professional design
- Loading spinner during analysis
- Error handling
- Export functions (copy, download)

### 3. `web_requirements.txt` (Dependencies)
- All necessary packages listed
- Already installed in your .venv

## 🔧 Architecture:

```
┌─────────────────┐
│  Web Browser    │
│  (index.html)   │
└────────┬────────┘
         │ HTTP POST /run_crew
         ▼
┌─────────────────┐
│  Flask Server   │
│    (app.py)     │
└────────┬────────┘
         │
         ▼
┌─────────────────────────────┐
│  Crew.AI Multi-Agent System │
├─────────────────────────────┤
│ 1. Threat Researcher        │ ← Google Search
│ 2. Vulnerability Analyst    │
│ 3. Security Report Writer   │
└────────┬────────────────────┘
         │
         ▼
┌─────────────────┐
│ Security        │
│ Bulletin        │
│ (JSON Response) │
└─────────────────┘
```

## 🌟 Features:

✅ **Real-time Threat Research** - Uses Google Search API
✅ **3-Agent Collaboration** - Sequential task execution
✅ **Modern UI** - Tailwind CSS responsive design
✅ **Loading Feedback** - User knows analysis is in progress
✅ **Error Handling** - Clear error messages
✅ **Export Options** - Copy or download results
✅ **Professional Output** - Executive-level bulletins

## 🧪 Testing the API Directly:

You can also test the API with curl:

```bash
curl -X POST http://localhost:5000/run_crew \
  -H "Content-Type: application/json" \
  -d '{"threat_topic": "Test ransomware analysis"}'
```

Or check health:
```bash
curl http://localhost:5000/health
```

## 🔍 Troubleshooting:

### "Failed to connect to server"
- Make sure Flask is running: `python app.py`
- Check if port 5000 is available
- Look for errors in the terminal

### "GROQ_API_KEY not set"
- Make sure your `.env` file has: `GROQ_API_KEY=gsk_...`
- Restart the Flask server after adding the key

### "SERPER_API_KEY not set"
- Make sure your `.env` file has: `SERPER_API_KEY=...`
- Restart the Flask server

### Analysis takes too long
- Normal! Can take 1-3 minutes
- The agents are doing real research
- Wait for the loading spinner to complete

### Port 5000 already in use
Edit `app.py` line 228:
```python
app.run(debug=True, host='0.0.0.0', port=5001)  # Change to 5001
```

And in `index.html` line 123:
```javascript
const response = await fetch('http://localhost:5001/run_crew', {
```

## 💡 Customization Ideas:

### Change the AI Model:
In `app.py`, line 26:
```python
llm = ChatGroq(
    model="llama-3.1-70b-versatile",  # Try different models
    temperature=0.7,
    groq_api_key=os.getenv("GROQ_API_KEY")
)
```

### Add More Threat Templates:
In `index.html`, add example buttons:
```html
<button onclick="document.getElementById('threatInput').value='Akira Ransomware'; generateReport()">
    Quick: Akira Ransomware
</button>
```

### Change the UI Colors:
Modify Tailwind classes in `index.html`:
- `bg-blue-600` → `bg-purple-600` (change button color)
- `from-blue-50 to-indigo-100` → your gradient colors

## 📊 API Response Format:

```json
{
  "success": true,
  "bulletin": "SECURITY BULLETIN\n\n...",
  "threat_topic": "Akira Ransomware attack"
}
```

## 🎓 For Your Assignment:

You can demonstrate:
1. ✅ Full-stack web application
2. ✅ RESTful API design
3. ✅ Modern frontend (Tailwind CSS)
4. ✅ Multi-agent AI system
5. ✅ Real-time data fetching
6. ✅ Professional UX/UI

## 🔗 URLs:

- **Web Interface**: Open `index.html` in your browser
- **API Health Check**: http://localhost:5000/health
- **API Endpoint**: http://localhost:5000/run_crew (POST)
- **API Info**: http://localhost:5000/ (GET)

---

**Your web application is LIVE and ready to use!** 🎊

