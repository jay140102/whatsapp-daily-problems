# WhatsApp Daily Problem Sender 🚀

Automatically send coding problems with solutions to WhatsApp every morning - even when your computer is off!

## 📁 Project Structure

```
whatsapp-daily-problems/
├── src/                        # Source code modules
│   ├── config.py              # Configuration management
│   ├── leetcode_api.py        # LeetCode API integration
│   ├── solution_generator.py  # Swift solution templates
│   ├── message_formatter.py   # WhatsApp message formatting
│   └── whatsapp_sender.py     # WhatsApp sending logic
├── logs/                       # Auto-created log directory
├── main.py                     # Main application entry point
├── scheduler.py                # Cloud scheduler (APScheduler)
├── requirements.txt            # Python dependencies
├── .env.example                # Environment variable template
├── Procfile                    # Cloud deployment config
└── README.md                   # This file
```

## ✨ Features

- 📱 Sends daily LeetCode problems to WhatsApp
- 🌅 Scheduled to run every morning at 8:00 AM
- 💡 Includes Swift solution templates
- 📊 Comprehensive logging for debugging
- 🔄 Fallback questions if API fails
- ☁️ Cloud-ready for 24/7 operation
- 🔧 Modular, maintainable codebase

## 🚀 Quick Start (Local Testing)

### 1. Install Dependencies

```bash
cd C:\Users\jay\.gemini\antigravity\scratch\whatsapp-daily-problems
pip install -r requirements.txt
```

### 2. Test the Script

```bash
python main.py
```

**Note:** The script will open WhatsApp Web in your browser in 2 minutes. Make sure you're logged in!

## ☁️ Cloud Deployment (Recommended)

To send messages even when your computer is shut down, deploy to a cloud platform.

### Option 1: PythonAnywhere (FREE - Easiest)

**Pros:** Free tier, built-in scheduler, browser support for WhatsApp Web  
**Cons:** Requires manual WhatsApp Web login on their server

#### Steps:

1. **Create Account**
   - Go to [pythonanywhere.com](https://www.pythonanywhere.com)
   - Sign up for a free account

2. **Upload Your Code**
   - Click "Files" tab
   - Upload all project files OR clone from GitHub

3. **Install Dependencies**
   - Click "Consoles" → "Bash"
   - Run:
     ```bash
     pip3 install --user -r requirements.txt
     ```

4. **Configure Environment**
   - Edit `src/config.py` with your phone number
   - Or create `.env` file with your settings

5. **Setup Scheduled Task**
   - Click "Tasks" tab
   - Add new task:
     - Time: `08:00` (or your preferred time)
     - Command: `/home/yourusername/main.py`

6. **First Run - WhatsApp Login**
   - Run manually first time to login to WhatsApp Web
   - After that, it runs automatically daily

### Option 2: Railway (FREE $5/month credit)

**Pros:** Auto-deploy from GitHub, easy setup  
**Cons:** Requires credit card, pywhatkit may not work (no browser)

> [!WARNING]
> Railway and Render don't support browser automation well. PythonAnywhere is recommended for `pywhatkit`.

### Option 3: Use WhatsApp Business API (Fully Automated)

For true cloud automation without browser requirements:

1. **Twilio WhatsApp API** (Paid but reliable)
2. **WhatsApp Business API** (Official, requires approval)

Let me know if you want help setting up either option!

## 🔧 Configuration

### Environment Variables

Copy `.env.example` to `.env` and customize:

```bash
# WhatsApp Configuration
WHATSAPP_PHONE=+919979548193

# Schedule (24-hour format)
SEND_HOUR=8
SEND_MINUTE=0

# Problem Settings
PROBLEM_DIFFICULTY=MEDIUM
PROBLEM_TAGS=array,string,dynamic-programming,hash-table

# Logging
LOG_LEVEL=INFO
```

### Change Send Time

Edit `src/config.py`:
```python
SEND_HOUR = 9  # 9 AM
SEND_MINUTE = 30  # 9:30 AM
```

### Change Problem Difficulty

Edit `src/config.py`:
```python
PROBLEM_DIFFICULTY = "EASY"  # or "MEDIUM", "HARD"
```

## 🔍 Troubleshooting

### Encoding Errors (Windows)

The new version removes emojis to fix Windows encoding issues. If you still see errors, check that:
- Log files use UTF-8 encoding ✅ (already configured)
- Console output is set to UTF-8

### Message Not Sending

1. **Check WhatsApp Web:** Make sure you're logged in
2. **Check logs:** Look in `logs/` folder
3. **Check phone number:** Must include country code (e.g., `+91`)
4. **Browser issues:** pywhatkit requires Chrome

### Cloud Deployment Issues

**PythonAnywhere:**
- Make sure file paths are absolute
- Check task is enabled in "Tasks" tab
- View task logs for errors

**Railway/Render:**
- pywhatkit may not work (no browser support)
- Consider switching to WhatsApp Business API

## 📝 Logs

Logs are saved in `logs/daily_problem_YYYY-MM-DD.log`

Each log contains:
- Execution timestamp
- Question fetched
- Send status
- Any errors

## 🛠️ Development

### Project Structure

- **`src/config.py`**: All configuration and environment variables
- **`src/leetcode_api.py`**: Fetches problems from LeetCode GraphQL API
- **`src/solution_generator.py`**: Generates Swift solution templates
- **`src/message_formatter.py`**: Formats WhatsApp messages
- **`src/whatsapp_sender.py`**: Sends messages via pywhatkit
- **`main.py`**: Main entry point
- **`scheduler.py`**: Cloud scheduler using APScheduler

### Running the Scheduler

For cloud deployment:
```bash
python scheduler.py
```

This runs continuously and executes the task daily at the configured time.

## ⚠️ Important Notes

### Local Deployment (Windows Task Scheduler)
- ✅ Works perfectly
- ❌ Computer must be on at scheduled time
- ✅ Easy WhatsApp Web login

### Cloud Deployment (PythonAnywhere)
- ✅ Runs 24/7 even when your PC is off
- ✅ Free tier available
- ⚠️ Requires one-time WhatsApp Web login on their server
- ✅ Best option for this project

### Cloud Deployment (Railway/Render)
- ❌ No browser support for pywhatkit
- ⚠️ Would need to switch to WhatsApp Business API
- ✅ Good for other types of automation

## 🔄 Migration from Old Script

The old `daily_ios_question.py` has been reorganized into:
- Modular architecture (easier to maintain)
- Environment-based configuration
- Fixed encoding issues
- Cloud-ready deployment
- Better error handling and logging

## 📞 Support

If you need help:
1. Check logs in `logs/` folder
2. Review the implementation plan
3. Test locally first before deploying to cloud

## 🎯 Next Steps

1. ✅ Test locally: `python main.py`
2. ☁️ Deploy to PythonAnywhere for 24/7 operation
3. 📱 Enjoy daily coding problems automatically!

---

**Want to deploy to cloud?** I can provide step-by-step instructions for PythonAnywhere or help you set up WhatsApp Business API for fully automated cloud deployment.
