# 📱 Mobile Guide - Free & Easy Setup

## ✅ What Already Works on Mobile (FREE)

Your Discord bot is **already running** and works perfectly from your phone! Here's how to use it:

### Step 1: Get Discord on Your Phone
1. Download **Discord** from App Store (iOS) or Google Play (Android)
2. Sign in to your account
3. Join a server where you invited the bot

### Step 2: Use the Bot from Your Phone
Just type `/` in any channel and you'll see all 10 commands:

**Team Management:**
- `/assignteam` - Put players on Red or Blue team
- `/teams` - See who's on each team
- `/clearteams` - Reset teams

**Server Setup:**
- `/createcs` - Plan a Treasure Wars 4v4 game
- `/loadconfig` - Load game settings (try `default_tw4v4` or `quick_match`)
- `/status` - Check bot status

**Connection:**
- `/connect` - Connect to Hive (simulation mode)
- `/disconnect` - Disconnect
- `/sendcmd` - Send custom command

**Help:**
- `/help` - Show all commands

### Step 3: Organize Your Game
Use your phone to coordinate with friends:

1. **Before the game:**
   ```
   /assignteam player1 red
   /assignteam player2 red
   /assignteam player3 blue
   /assignteam player4 blue
   ```

2. **Check teams:**
   ```
   /teams
   ```

3. **Load settings:**
   ```
   /loadconfig quick_match
   ```

4. **Everyone joins Hive on Minecraft and you manually create the server**

5. **Apply the settings the bot showed you**

6. **Start playing - everyone already knows their team!**

---

## 🎮 Want Actual Minecraft Control from Mobile? (Advanced)

If you want the bot to **actually control Minecraft** and create servers automatically, here are your FREE options:

### Option A: Android Phone with Termux (100% Free)

**What you need:**
- Android phone (not iOS, sorry)
- Free app called Termux
- About 30 minutes setup time

**Setup Steps:**

1. **Install Termux** (free terminal for Android)
   - Download from F-Droid: https://f-droid.org/en/packages/com.termux/
   - Or GitHub releases (avoid Play Store version, it's outdated)

2. **Install required tools in Termux:**
   ```bash
   pkg update && pkg upgrade
   pkg install python nodejs-lts git
   ```

3. **Clone this project:**
   ```bash
   cd ~/
   git clone YOUR_REPLIT_GIT_URL hive-bot
   cd hive-bot
   ```

4. **Install dependencies:**
   ```bash
   pip install discord.py python-dotenv aiohttp
   npm install bedrock-protocol
   ```

5. **Create .env file:**
   ```bash
   nano .env
   ```
   
   Paste this and edit with your info:
   ```
   DISCORD_BOT_TOKEN=your_token_here
   MCPE_EMAIL=your_email@example.com
   MCPE_PASSWORD=your_password
   MCPE_GAMERTAG=YourGamertag
   USE_NODE_BRIDGE=true
   ```
   
   Press `Ctrl+X`, then `Y`, then `Enter` to save

6. **Edit minecraft_bridge.js:**
   ```bash
   nano minecraft_bridge.js
   ```
   
   Change line 16 from:
   ```javascript
   const SIMULATION_MODE = true;
   ```
   
   To:
   ```javascript
   const SIMULATION_MODE = false;
   ```
   
   Save and exit (Ctrl+X, Y, Enter)

7. **Run the bot:**
   ```bash
   python main.py
   ```

**First time:** The bot will show a Microsoft login code. Open your phone's browser, go to https://microsoft.com/link, enter the code, and sign in.

**Now your bot will actually join Hive and control Minecraft!**

---

### Option B: Free Cloud Server (Easier, No Phone Setup)

**Use a free tier VPS:**

1. **Google Cloud** - Free $300 credit (12 months)
   - Sign up: https://cloud.google.com/free
   - Create a VM instance (Ubuntu)
   - Follow the setup in SETUP_FULL_FUNCTIONALITY.md

2. **Oracle Cloud** - Always free tier
   - Sign up: https://www.oracle.com/cloud/free/
   - Create a free VM
   - Follow the setup in SETUP_FULL_FUNCTIONALITY.md

3. **AWS Free Tier** - 12 months free
   - Sign up: https://aws.amazon.com/free/
   - Launch EC2 instance
   - Follow the setup in SETUP_FULL_FUNCTIONALITY.md

---

## 🎯 Easiest Free Solution (My Recommendation)

**For Coordination Only (What Works Now):**
1. Keep bot running on Replit (FREE)
2. Use Discord on your phone to send commands
3. Manually create servers in Minecraft
4. Bot tracks teams and settings for you

This is **already working** and requires **zero additional setup**!

**For Full Automation:**
1. Use **Termux on Android** if you have an Android phone
2. Or use **Google Cloud free tier** if you want it running 24/7
3. Follow the setup steps above

---

## 💡 Pro Tips for Mobile

1. **Discord Mobile Tricks:**
   - Swipe right to see servers
   - Tap channel to type commands
   - Hold a message to pin important team assignments

2. **Quick Team Setup:**
   - Create a text file on your phone with player names
   - Copy/paste into Discord commands
   - Example: Save "player1, player2, player3, player4"

3. **Save Configs:**
   - Screenshot the config output from `/loadconfig`
   - Reference it when creating servers manually

4. **Voice Channel:**
   - Use Discord voice chat while organizing
   - Call out teams verbally as you assign them

---

## ❓ FAQ

**Q: Does the bot work on iPhone?**
A: Yes! Discord works on iPhone. For full automation, you'd need a computer or cloud server (Termux only works on Android).

**Q: Is Replit free?**
A: Yes! Your bot can run on Replit's free tier.

**Q: Will my bot stay online 24/7?**
A: On Replit free tier, it may sleep after inactivity. For 24/7, upgrade Replit or use a VPS.

**Q: Can I control the bot from multiple phones?**
A: Yes! Anyone in your Discord server can use the commands (if they have permissions).

**Q: Is this safe?**
A: Your credentials are stored in Replit Secrets (encrypted). Never share your .env file or bot token.

---

## 🚀 Ready to Go!

**Right now on your phone:**
1. Open Discord
2. Find a server with the bot
3. Type `/help`
4. Start organizing your Hive games!

**Your bot is already running and waiting for commands!**
