# PythonAnywhere Deployment Guide

Complete step-by-step guide to deploy your WhatsApp Daily Problem Sender to PythonAnywhere for 24/7 operation.

## Why PythonAnywhere?

- ✅ **FREE tier** with no credit card required
- ✅ **Browser support** for WhatsApp Web (pywhatkit works!)
- ✅ **Built-in scheduler** for daily tasks
- ✅ **Always online** - runs even when your PC is off
- ✅ **Easy to use** - beginner-friendly interface

## Prerequisites

- PythonAnywhere account (free)
- GitHub account (optional, for easier deployment)
- Your WhatsApp number with country code

## Deployment Steps

### Step 1: Create PythonAnywhere Account

1. Go to [https://www.pythonanywhere.com](https://www.pythonanywhere.com)
2. Click "Start running Python online in less than a minute!"
3. Sign up for a **Beginner (Free)** account
4. Verify your email

### Step 2: Upload Your Code

#### Option A: Upload Files Directly

1. Click the **"Files"** tab
2. Navigate to your home directory (e.g., `/home/yourusername/`)
3. Create a new directory: `whatsapp-daily-problems`
4. Upload all files from your local project:
   - `main.py`
   - `scheduler.py`
   - `requirements.txt`
   - `src/` folder (all files inside)
   - `.env.example`

#### Option B: Clone from GitHub (Recommended)

1. Push your code to GitHub first
2. Click **"Consoles"** → **"Bash"**
3. Run:
   ```bash
   git clone https://github.com/yourusername/whatsapp-daily-problems.git
   cd whatsapp-daily-problems
   ```

### Step 3: Install Dependencies

1. In the Bash console, run:
   ```bash
   cd ~/whatsapp-daily-problems
   pip3 install --user -r requirements.txt
   ```

2. Wait for installation to complete (may take 2-3 minutes)

### Step 4: Configure Your Settings

1. Edit `src/config.py`:
   ```bash
   nano src/config.py
   ```

2. Update your phone number:
   ```python
   PHONE_NUMBER = os.getenv("WHATSAPP_PHONE", "+919979548193")  # Your number
   ```

3. Save and exit (Ctrl+X, then Y, then Enter)

### Step 5: Test the Script

1. Run the script manually first:
   ```bash
   python3 main.py
   ```

2. **Important:** This will open WhatsApp Web
   - You'll need to login to WhatsApp Web on PythonAnywhere
   - This is a one-time setup
   - After this, messages will send automatically

3. Check the logs:
   ```bash
   cat logs/daily_problem_*.log
   ```

### Step 6: Setup Scheduled Task

1. Click the **"Tasks"** tab in PythonAnywhere
2. Scroll to **"Scheduled tasks"**
3. Add a new task:
   - **Time (UTC):** `02:30` (for 8:00 AM IST, adjust for your timezone)
   - **Command:** `/home/yourusername/whatsapp-daily-problems/main.py`
   - Click **"Create"**

> [!IMPORTANT]
> **Timezone Note:** PythonAnywhere uses UTC time. Convert your local time to UTC:
> - IST (UTC+5:30): 8:00 AM IST = 2:30 AM UTC
> - EST (UTC-5): 8:00 AM EST = 1:00 PM UTC
> - PST (UTC-8): 8:00 AM PST = 4:00 PM UTC

### Step 7: Verify It Works

1. Wait for the scheduled time OR
2. Run manually to test:
   ```bash
   cd ~/whatsapp-daily-problems
   python3 main.py
   ```

3. Check your WhatsApp - you should receive the message!

## Troubleshooting

### WhatsApp Web Login Issues

**Problem:** Can't login to WhatsApp Web on PythonAnywhere

**Solution:**
1. PythonAnywhere free tier has limited browser access
2. You may need to use the paid tier ($5/month) for full browser support
3. Alternative: Use WhatsApp Business API instead

### Task Not Running

**Problem:** Scheduled task doesn't execute

**Solutions:**
1. Check the task is **enabled** (green checkmark)
2. Verify the file path is absolute: `/home/yourusername/...`
3. Make `main.py` executable:
   ```bash
   chmod +x ~/whatsapp-daily-problems/main.py
   ```
4. Add shebang to top of `main.py`:
   ```python
   #!/usr/bin/env python3
   ```

### Import Errors

**Problem:** `ModuleNotFoundError`

**Solution:**
```bash
cd ~/whatsapp-daily-problems
pip3 install --user -r requirements.txt --force-reinstall
```

### Timezone Issues

**Problem:** Messages sent at wrong time

**Solution:**
- PythonAnywhere uses UTC
- Calculate your local time to UTC
- Update the scheduled task time accordingly

## Viewing Logs

### Check Task Execution Logs

1. Go to **"Tasks"** tab
2. Click on your task
3. View execution history and errors

### Check Application Logs

```bash
cd ~/whatsapp-daily-problems/logs
ls -la
cat daily_problem_2026-02-10.log
```

## Updating Your Code

### If Using Git

```bash
cd ~/whatsapp-daily-problems
git pull origin main
```

### If Uploading Files

1. Go to **"Files"** tab
2. Navigate to the file
3. Click to edit or upload new version

## Free Tier Limitations

- ✅ 1 scheduled task (perfect for this project!)
- ✅ 512 MB disk space
- ✅ 100 seconds CPU time per day
- ⚠️ Limited browser automation (may need paid tier for WhatsApp Web)

## Alternative: Use Paid Tier ($5/month)

If WhatsApp Web doesn't work on free tier:

1. Upgrade to **Hacker plan** ($5/month)
2. Full browser automation support
3. More CPU time and storage
4. Multiple scheduled tasks

## Next Steps

1. ✅ Deploy to PythonAnywhere
2. ✅ Test the scheduled task
3. ✅ Monitor logs for first few days
4. 🎉 Enjoy automatic daily problems!

## Need Help?

- PythonAnywhere Forums: [https://www.pythonanywhere.com/forums/](https://www.pythonanywhere.com/forums/)
- PythonAnywhere Help: [https://help.pythonanywhere.com/](https://help.pythonanywhere.com/)

---

**Pro Tip:** Set up email notifications in PythonAnywhere to get alerts if your task fails!
