# How to Enable Full Minecraft Bedrock Functionality

The current implementation works as a **proof-of-concept Discord bot** with simulated Minecraft actions. To get **actual game control**, you need to set this up on a system with proper build tools.

## Why Simulation Mode?

The `bedrock-protocol` npm package (the most mature Bedrock client library) requires:
- Native C++ compilation (cmake, gcc)
- System build tools not available in all cloud environments

## Option 1: Run on Your Local Machine (Recommended)

### Prerequisites
1. **Node.js 18+** - https://nodejs.org
2. **Python 3.11+** - https://python.org
3. **Build tools**:
   - **Windows**: Install "Desktop development with C++" in Visual Studio
   - **macOS**: `xcode-select --install`
   - **Linux**: `sudo apt install build-essential cmake` (Debian/Ubuntu)

### Setup Steps

1. **Clone/Download this project**
   ```bash
   git clone <your-repo> hive-bot
   cd hive-bot
   ```

2. **Install Python dependencies**
   ```bash
   pip install discord.py python-dotenv aiohttp
   ```

3. **Install Node.js dependencies**
   ```bash
   npm install bedrock-protocol
   ```

4. **Configure environment**
   Create a `.env` file:
   ```env
   DISCORD_BOT_TOKEN=your_discord_bot_token
   MCPE_EMAIL=your_microsoft_email@example.com
   MCPE_PASSWORD=your_password
   MCPE_GAMERTAG=YourGamertag
   HIVE_SERVER_IP=geo.hivebedrock.network
   HIVE_SERVER_PORT=19132
   
   # Enable Node.js bridge for real Minecraft control
   USE_NODE_BRIDGE=true
   ```

5. **Update minecraft_bridge.js** to disable simulation
   Edit `minecraft_bridge.js` line 16:
   ```javascript
   const SIMULATION_MODE = false;  // Change from true to false
   ```

6. **Run the bot**
   ```bash
   python main.py
   ```

### First Run - Microsoft Authentication

On first run, the Node.js bridge will display:
```
Microsoft Login Required:
  1. Go to: https://microsoft.com/link
  2. Enter code: ABCD1234
  3. Sign in with your Microsoft account
```

After signing in once, tokens are cached for future use.

## Option 2: Deploy to a VPS/Server

### Recommended Providers
- **DigitalOcean** - $4/month droplet
- **Linode** - $5/month VPS
- **AWS EC2** - Free tier eligible
- **Vultr** - $2.50/month starter

### VPS Setup (Ubuntu/Debian)

```bash
sudo apt update
sudo apt install -y build-essential cmake python3 python3-pip nodejs npm git

cd /opt
git clone <your-repo> hive-bot
cd hive-bot

pip3 install -r requirements.txt
npm install bedrock-protocol

cp .env.example .env
nano .env

python3 main.py
```

### Running as a Service

Create `/etc/systemd/system/hive-bot.service`:
```ini
[Unit]
Description=Hive Discord Bot
After=network.target

[Service]
Type=simple
User=YOUR_USER
WorkingDirectory=/opt/hive-bot
ExecStart=/usr/bin/python3 main.py
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

Start the service:
```bash
sudo systemctl enable hive-bot
sudo systemctl start hive-bot
sudo systemctl status hive-bot
```

## Option 3: Docker Container

Create `Dockerfile`:
```dockerfile
FROM node:20-bookworm

RUN apt-get update && apt-get install -y \
    python3 \
    python3-pip \
    build-essential \
    cmake \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

COPY package*.json ./
RUN npm install

COPY requirements.txt ./
RUN pip3 install --no-cache-dir -r requirements.txt

COPY . .

CMD ["python3", "main.py"]
```

Build and run:
```bash
docker build -t hive-bot .
docker run -d --env-file .env --name hive-bot hive-bot
```

## Option 4: Hybrid Approach (Current Setup + External Node)

If you want to keep the bot on Replit but run Minecraft control elsewhere:

1. **Run Discord bot on Replit** (current setup)
2. **Run Node.js bridge on your local machine/VPS**
3. **Connect them via WebSocket or HTTP API**

This way:
- Discord bot stays online 24/7 on Replit
- Minecraft control runs on your computer when needed
- You can turn off your computer when not creating servers

## What Works in Each Mode

| Feature | Simulation Mode (Current) | Full Mode (With bedrock-protocol) |
|---------|--------------------------|-----------------------------------|
| Discord commands | ✅ Yes | ✅ Yes |
| Connection status | ✅ Yes | ✅ Yes |
| Team tracking | ✅ Yes | ✅ Yes |
| Config loading | ✅ Yes | ✅ Yes |
| **Actual Minecraft connection** | ❌ No | ✅ **Yes** |
| **Create custom servers** | ❌ No | ✅ **Yes** |
| **Apply settings in-game** | ❌ No | ✅ **Yes** |
| **Assign teams in-game** | ❌ No | ✅ **Yes** |
| **Send chat commands** | ❌ No | ✅ **Yes** |

## Testing Your Setup

Once you have full functionality enabled:

1. Start the bot: `python main.py`
2. In Discord, use `/connect`
3. Complete Microsoft authentication (first time only)
4. Bot should join Hive server
5. Use `/status` to verify connection
6. Use `/createcs` to create a custom server
7. Use `/assignteam` to assign players

## Troubleshooting

### "bedrock-protocol not found"
- Make sure you ran `npm install bedrock-protocol` with build tools installed

### "Microsoft authentication failed"
- Check your Microsoft email/password
- Ensure 2FA is disabled or use app password
- Try deleting `.minecraft` folder to clear cached tokens

### "Connection timeout"
- Verify Hive server address: `geo.hivebedrock.network:19132`
- Check firewall isn't blocking port 19132
- Confirm your internet connection is stable

### Commands work but nothing happens in game
- You're still in simulation mode
- Check that `minecraft_bridge.js` is actually running
- Verify `minecraft_client.py` is calling the Node.js bridge

## Need Help?

1. Check the logs for detailed error messages
2. Ensure all dependencies are installed
3. Verify your credentials are correct
4. Make sure you have Hive custom server permissions

## Alternative: Manual Control

If full automation proves difficult, you can use a hybrid approach:
1. Bot handles Discord commands and team tracking
2. You manually create the server in Minecraft
3. Bot tells you which settings to apply
4. You apply them manually in-game

This still saves time coordinating with your team via Discord!
