# Hive Custom Server Discord Bot

## Project Overview

This is a Discord bot that controls a Minecraft Bedrock account to create and manage custom servers on The Hive for Treasure Wars 4v4 games. The bot provides Discord slash commands for:

- Connecting to Hive server using your Minecraft account
- Creating custom Treasure Wars 4v4 servers
- Loading premade game configurations
- Assigning players to Red/Blue teams
- Monitoring connection status

## Recent Changes

**November 13, 2025** - Initial Implementation
- Created Discord bot with 10 slash commands
- Implemented Minecraft Bedrock client framework using bedrockprotopy
- Added team management system (Red/Blue teams)
- Created config system with JSON files
- Added comprehensive error handling and status monitoring

## Project Architecture

### Main Components

1. **main.py** - Discord bot with slash commands
   - 10 slash commands for server management
   - Team assignment tracking
   - Integration with Minecraft client

2. **minecraft_client.py** - Minecraft Bedrock client wrapper
   - Connection to Hive server (geo.hivebedrock.network)
   - Custom server creation
   - Config application
   - Team assignment
   - Chat command sending

3. **configs/** - JSON configuration files
   - `default_tw4v4.json` - Standard Treasure Wars 4v4 settings
   - `quick_match.json` - Fast-paced game settings

### Technology Stack

- **Python 3.11**
- **discord.py 2.6.4** - Discord bot framework
- **bedrockprotopy** - Minecraft Bedrock protocol library
- **python-dotenv** - Environment variable management
- **aiohttp** - Async HTTP requests

### Environment Variables

Required secrets (configured in Replit Secrets):
- `DISCORD_BOT_TOKEN` - Discord bot authentication
- `MCPE_EMAIL` - Microsoft/Xbox account email
- `MCPE_PASSWORD` - Microsoft/Xbox account password
- `MCPE_GAMERTAG` - Minecraft gamertag

Optional:
- `HIVE_SERVER_IP` - Hive server address (default: geo.hivebedrock.network)
- `HIVE_SERVER_PORT` - Hive server port (default: 19132)

## Discord Commands

### Connection Management
- `/connect` - Connect to Hive server
- `/disconnect` - Disconnect from Hive
- `/status` - Check connection status

### Server Management
- `/createcs` - Create Treasure Wars 4v4 custom server
- `/loadconfig <name>` - Load premade configuration
- `/sendcmd <command>` - Send custom Minecraft command

### Team Management
- `/assignteam <player> <red/blue>` - Assign player to team
- `/teams` - View team assignments
- `/clearteams` - Clear all team assignments

### Help
- `/help` - Show all commands

## Important Notes

### Minecraft Connection Limitations

The current implementation uses `bedrockprotopy` which provides basic connectivity but has limitations:

**What Works:**
- Discord bot with all slash commands ✅
- Server ping/status checking ✅
- Command structure and team management ✅
- Config loading and validation ✅

**What Needs Enhancement:**
- Full Microsoft/Xbox Live authentication ⚠️
- Complete Bedrock protocol packet handling ⚠️
- Automated in-game menu navigation ⚠️
- Real-time game state synchronization ⚠️

**Current Behavior:**
The bot runs in "simulation mode" where it:
- Successfully connects to Discord
- Provides all slash commands
- Simulates Minecraft actions with detailed console output
- Tracks team assignments and configurations

**For Production Use:**
Consider using Node.js with `bedrock-protocol` library for full functionality, as it has more mature Minecraft Bedrock protocol implementation with Microsoft authentication support.

## User Preferences

- Official Hive partner with custom server permissions
- Needs Discord command interface for managing Hive custom servers
- Requires team assignment (Red/Blue) functionality
- Wants config loading for premade game settings

## File Structure

```
.
├── main.py                  # Discord bot with slash commands
├── minecraft_client.py      # Minecraft Bedrock client
├── configs/                 # Game configuration files
│   ├── default_tw4v4.json  # Standard settings
│   └── quick_match.json    # Quick match settings
├── README.md               # User documentation
├── replit.md              # Project documentation
├── .env.example           # Example environment variables
└── .gitignore            # Git ignore rules
```

## Next Steps / Future Enhancements

1. **Microsoft Authentication** - Implement full OAuth2 flow for Microsoft/Xbox Live
2. **Protocol Enhancement** - Complete Bedrock protocol packet handling
3. **Menu Navigation** - Automated in-game menu navigation for custom server creation
4. **Player Management** - Automated player invitation system
5. **Statistics Tracking** - Game stats and leaderboard display
6. **Scheduling** - Scheduled game sessions
7. **Notifications** - Webhook notifications for game events
8. **Auto Team Balance** - Automatic team balancing based on player count

## Troubleshooting

### Bot won't start
- Verify DISCORD_BOT_TOKEN is set correctly in Secrets
- Check that all required secrets are present

### Commands not showing
- Wait a few minutes for Discord command sync
- Make sure bot has proper permissions in server
- Try kicking and re-inviting the bot

### Minecraft connection issues
- Verify credentials are correct
- Ensure Hive server address is correct
- Check that account has Hive custom server permissions

## Dependencies

See `pyproject.toml` for full dependency list. Key packages:
- discord.py (Discord bot framework)
- python-dotenv (environment management)
- aiohttp (async HTTP)
- bedrockprotopy (Minecraft Bedrock protocol)
