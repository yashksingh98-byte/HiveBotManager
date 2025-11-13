# Hive Custom Server Discord Bot

A Discord bot that controls a Minecraft Bedrock account to create and manage Hive server custom games for Treasure Wars 4v4.

## Features

- **Discord Slash Commands** - Modern Discord integration with slash commands
- **Minecraft Connection** - Connect your Minecraft account to Hive server
- **Custom Server Creation** - Create Treasure Wars 4v4 custom servers
- **Config Management** - Load premade configurations for game settings
- **Team Assignment** - Assign players to Red or Blue teams
- **Real-time Status** - Monitor bot connection and game status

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

## Important Notes

### Minecraft Connection Limitations

Due to the complexity of Minecraft Bedrock's protocol and Microsoft authentication:

1. **Current Implementation**: The bot provides a framework with simulated actions
2. **Full Functionality**: Requires Microsoft OAuth2 authentication and complex protocol handling
3. **Recommended Alternative**: For production use, consider:
   - Using Node.js with `bedrock-protocol` library (more mature)
   - Manual game control with bot providing Discord interface
   - Hybrid approach: Bot for Discord commands, manual Minecraft control

### What Works

- ✅ Discord bot with all slash commands
- ✅ Server ping/status checking
- ✅ Command structure and team management
- ✅ Config loading and validation

### What Needs Enhancement

- ⚠️ Full Microsoft/Xbox Live authentication
- ⚠️ Complete Bedrock protocol packet handling
- ⚠️ Automated in-game menu navigation
- ⚠️ Real-time game state synchronization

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
