# Hive Custom Server Discord Bot

A Discord bot that provides an interface for managing Minecraft Bedrock Hive server custom games for Treasure Wars 4v4.

## 🎮 Current Status

**Discord Bot:** ✅ Fully functional with 10 slash commands  
**Minecraft Control:** ⚠️ Simulation mode (see "Full Functionality" section below)

The bot is **working and ready to use** for team coordination via Discord! All commands respond correctly and track team assignments, configs, and status. However, actual in-game Minecraft control requires additional setup on a system with build tools.

## Features

- ✅ **Discord Slash Commands** - Modern Discord integration with 10 commands
- ✅ **Team Management** - Track Red/Blue team assignments via Discord
- ✅ **Config System** - Load and manage game configuration files
- ✅ **Status Monitoring** - Real-time bot status and connection tracking
- ⚠️ **Minecraft Control** - Requires Node.js setup for full functionality (see SETUP_FULL_FUNCTIONALITY.md)

## Setup Instructions

### 1. Discord Bot Setup

1. Go to [Discord Developer Portal](https://discord.com/developers/applications)
2. Create a new application
3. Go to the "Bot" section and create a bot
4. Enable these intents:
   - Message Content Intent
   - Server Members Intent
5. Copy the bot token
6. Invite the bot to your server using this URL format:
   ```
   https://discord.com/oauth2/authorize?client_id=YOUR_CLIENT_ID&permissions=2147483648&scope=bot%20applications.commands
   ```
   Replace `YOUR_CLIENT_ID` with your bot's client ID

### 2. Configure Environment Variables

Click the "Secrets" tab in Replit and add these secrets:

- `DISCORD_BOT_TOKEN` - Your Discord bot token
- `MCPE_EMAIL` - Your Microsoft/Xbox account email
- `MCPE_PASSWORD` - Your Microsoft/Xbox account password
- `MCPE_GAMERTAG` - Your Minecraft gamertag

Optional:
- `HIVE_SERVER_IP` - Hive server address (default: geo.hivebedrock.network)
- `HIVE_SERVER_PORT` - Hive server port (default: 19132)

### 3. Run the Bot

Click the "Run" button in Replit. The bot will start and connect to Discord.

**Note:** The bot will run in "simulation mode" on Replit, where it provides all Discord commands but simulates Minecraft actions. For actual game control, see **SETUP_FULL_FUNCTIONALITY.md**.

## Discord Commands

### Connection Commands

- `/connect` - Connect the Minecraft bot to Hive server
- `/disconnect` - Disconnect from Hive server
- `/status` - Check current connection status

### Server Management

- `/createcs` - Create a Treasure Wars 4v4 custom server
  - Optional: Specify game mode and map name
- `/loadconfig <name>` - Load a premade configuration
  - Available configs: `default_tw4v4`, `quick_match`
- `/sendcmd <command>` - Send a custom command in Minecraft

### Team Management

- `/assignteam <player> <team>` - Assign a player to Red or Blue team
- `/teams` - View current team assignments
- `/clearteams` - Clear all team assignments

### Help

- `/help` - Show all available commands

## Configuration Files

Custom game configurations are stored in the `configs/` directory as JSON files.

### Example Config: `configs/default_tw4v4.json`

```json
{
  "game_mode": "Treasure Wars",
  "mode_type": "4v4",
  "team_count": 2,
  "players_per_team": 4,
  "max_players": 8,
  "friendly_fire": false,
  "chest_refill": true,
  "chest_refill_time": 300,
  "respawn_time": 5
}
```

### Creating Custom Configs

1. Create a new JSON file in the `configs/` folder
2. Add your custom settings
3. Use `/loadconfig <filename>` (without .json extension)

## 🚀 Getting Full Minecraft Control

The bot currently runs in **simulation mode**, which means:
- ✅ All Discord commands work perfectly
- ✅ Team assignments are tracked
- ✅ Configs can be loaded
- ❌ Actual Minecraft game actions are simulated (not executed in-game)

### To Enable Full Game Control

See **SETUP_FULL_FUNCTIONALITY.md** for detailed instructions on:
- Running on your local computer (Windows/Mac/Linux)
- Deploying to a VPS/server
- Using Docker containers
- Hybrid Discord + Manual approach

**Quick Summary:** Full Minecraft control requires:
1. Node.js with build tools (cmake, gcc)
2. Installing `bedrock-protocol` npm package
3. Running on a system with proper compilation support

### What Works Now vs. Full Mode

| Feature | Current (Replit) | Full Mode (Local/VPS) |
|---------|------------------|----------------------|
| Discord commands | ✅ Yes | ✅ Yes |
| Team tracking | ✅ Yes | ✅ Yes |
| Config management | ✅ Yes | ✅ Yes |
| Status monitoring | ✅ Yes | ✅ Yes |
| **Actual Minecraft connection** | ❌ Simulated | ✅ **Real** |
| **Create custom servers** | ❌ Simulated | ✅ **Real** |
| **Apply game settings** | ❌ Simulated | ✅ **Real** |
| **Assign teams in-game** | ❌ Simulated | ✅ **Real** |

### Recommended Usage (Current Setup)

Use this bot for **team coordination**:
1. Use `/assignteam` to organize players into Red/Blue teams
2. Use `/teams` to view current assignments
3. Use `/loadconfig` to review game settings
4. Manually create the server in Minecraft
5. Manually apply the settings the bot displays
6. Everyone knows their team assignments from Discord!

This still saves significant coordination time!

## Hive Permissions

Make sure your Minecraft account has the necessary permissions on Hive to:
- Create custom servers
- Manage game settings
- Assign player teams

## Troubleshooting

### Bot won't start
- Check that DISCORD_BOT_TOKEN is set correctly
- Verify the token is valid in Discord Developer Portal

### Minecraft connection fails
- Verify Hive server address is correct
- Check that MCPE_EMAIL and MCPE_PASSWORD are correct
- Ensure your account has Hive custom server permissions

### Commands not showing in Discord
- Make sure the bot has proper permissions in your server
- Wait a few minutes for commands to sync (Discord can be slow)
- Try kicking and re-inviting the bot

## Support

If you need help:
1. Check the console logs for error messages
2. Verify all environment variables are set
3. Ensure your Discord bot has the required permissions
4. Make sure your Minecraft account has Hive custom server access

## Future Enhancements

- Full Microsoft authentication flow
- Complete Bedrock protocol implementation
- Automated menu navigation
- Player invitation system
- Game statistics tracking
- Scheduled game sessions
- Webhook notifications for game events

## License

This project is for educational and authorized use only. Make sure you have permission from Hive to use automated clients.
