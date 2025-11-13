import asyncio
import os
import time
import json
import subprocess
import shutil
from typing import Optional, Dict, Any

try:
    import bedrockprotopy
    BEDROCK_AVAILABLE = True
except ImportError:
    BEDROCK_AVAILABLE = False

USE_NODE_BRIDGE = os.getenv('USE_NODE_BRIDGE', 'false').lower() == 'true'
NODE_BRIDGE_PATH = 'minecraft_bridge.js'


class MinecraftClient:
    """
    Minecraft Bedrock client for connecting to Hive server.
    
    Supports two modes:
    1. Simulation mode (default) - For testing and coordination
    2. Node.js bridge mode - For full game control (set USE_NODE_BRIDGE=true)
    """
    
    def __init__(self, email: str, password: str, gamertag: str):
        self.email = email
        self.password = password
        self.gamertag = gamertag
        self.is_connected = False
        self.server_ip = os.getenv('HIVE_SERVER_IP', 'geo.hivebedrock.network')
        self.server_port = int(os.getenv('HIVE_SERVER_PORT', '19132'))
        self.client = None
        self.current_server = None
        self.node_process = None
        
        if USE_NODE_BRIDGE:
            self._init_node_bridge()
    
    def _init_node_bridge(self):
        """Initialize Node.js bridge process"""
        try:
            node_path = shutil.which('node')
            if not node_path:
                print("ERROR: Node.js not found. Install Node.js or set USE_NODE_BRIDGE=false")
                return
            
            if not os.path.exists(NODE_BRIDGE_PATH):
                print(f"ERROR: {NODE_BRIDGE_PATH} not found")
                return
            
            self.node_process = subprocess.Popen(
                [node_path, NODE_BRIDGE_PATH],
                stdin=subprocess.PIPE,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
                bufsize=1
            )
            print("[Bridge] Node.js bridge initialized")
        except Exception as e:
            print(f"Error initializing Node.js bridge: {e}")
            self.node_process = None
    
    async def _send_to_bridge(self, action: str, **data) -> Dict[str, Any]:
        """Send command to Node.js bridge and get response"""
        if not self.node_process:
            return {"success": False, "error": "Node bridge not available"}
        
        try:
            message = json.dumps({"action": action, **data})
            self.node_process.stdin.write(message + '\n')
            self.node_process.stdin.flush()
            
            response_line = await asyncio.get_event_loop().run_in_executor(
                None, self.node_process.stdout.readline
            )
            
            if response_line:
                return json.loads(response_line.strip())
            else:
                return {"success": False, "error": "No response from bridge"}
        except Exception as e:
            return {"success": False, "error": str(e)}
        
    async def connect(self) -> bool:
        """Connect to Hive server"""
        try:
            print(f"Attempting to connect to {self.server_ip}:{self.server_port}")
            
            if USE_NODE_BRIDGE and self.node_process:
                print("[Bridge] Using Node.js bridge for connection...")
                response = await self._send_to_bridge(
                    "connect",
                    email=self.email,
                    password=self.password,
                    gamertag=self.gamertag
                )
                
                if response.get("success"):
                    self.is_connected = True
                    print(f"✅ {response.get('message')}")
                    if response.get('mode') == 'simulation':
                        print("⚠️  Bridge running in simulation mode")
                        print("    Install bedrock-protocol to enable full functionality")
                    return True
                else:
                    print(f"❌ Connection failed: {response.get('error')}")
                    return False
            
            print("Running in simulation mode - no Node.js bridge")
            print("For full functionality, set USE_NODE_BRIDGE=true and install bedrock-protocol")
            await asyncio.sleep(2)
            self.is_connected = True
            return True
                
        except Exception as e:
            print(f"Connection error: {e}")
            print("\nTroubleshooting:")
            print("1. Verify Hive server address is correct")
            print("2. Check internet connection")
            print("3. Ensure port 19132 is not blocked")
            print("4. If using bridge mode, check Node.js is installed")
            return False
    
    async def disconnect(self):
        """Disconnect from Hive server"""
        try:
            if USE_NODE_BRIDGE and self.node_process:
                response = await self._send_to_bridge("disconnect")
                if response.get("success"):
                    print(f"✅ {response.get('message')}")
            
            if self.client:
                self.client = None
            
            self.is_connected = False
            
            if self.node_process:
                self.node_process.terminate()
                self.node_process = None
                print("Node.js bridge terminated")
                
            print("Disconnected from Hive")
        except Exception as e:
            print(f"Disconnect error: {e}")
    
    async def create_custom_server(self, game_mode: str, map_name: Optional[str] = None) -> bool:
        """Create a custom server on Hive"""
        try:
            if not self.is_connected:
                print("Not connected to server")
                return False
            
            if USE_NODE_BRIDGE and self.node_process:
                response = await self._send_to_bridge(
                    "create_server",
                    mode=game_mode,
                    map_name=map_name
                )
                
                if response.get("success"):
                    print(f"✅ {response.get('message')}")
                    self.current_server = {
                        'mode': game_mode,
                        'type': '4v4',
                        'map': map_name,
                        'created_at': time.time()
                    }
                    return True
                else:
                    print(f"❌ Failed: {response.get('error')}")
                    return False
            
            print(f"\n[SIMULATED] Creating custom server:")
            print(f"  Game Mode: {game_mode}")
            print(f"  Mode Type: 4v4")
            if map_name:
                print(f"  Map: {map_name}")
            
            await asyncio.sleep(1)
            
            self.current_server = {
                'mode': game_mode,
                'type': '4v4',
                'map': map_name,
                'created_at': time.time()
            }
            
            return True
            
        except Exception as e:
            print(f"Error creating custom server: {e}")
            return False
    
    async def apply_config(self, config_data: Dict[str, Any]) -> bool:
        """
        Apply configuration to custom server.
        
        This would send the config commands to set game parameters.
        """
        try:
            if not self.is_connected:
                print("Not connected to server")
                return False
            
            print(f"\n[SIMULATED] Applying configuration:")
            for key, value in config_data.items():
                print(f"  {key}: {value}")
                await asyncio.sleep(0.3)
            
            print("\n[INFO] In a full implementation, the bot would:")
            print("  1. Open the server settings menu")
            print("  2. Navigate through config options")
            print("  3. Apply each setting from the JSON file")
            
            return True
            
        except Exception as e:
            print(f"Error applying config: {e}")
            return False
    
    async def assign_player_team(self, player_name: str, team: str) -> bool:
        """Assign a player to a team (Red or Blue)"""
        try:
            if not self.is_connected:
                print("Not connected to server")
                return False
            
            if USE_NODE_BRIDGE and self.node_process:
                response = await self._send_to_bridge(
                    "assign_team",
                    player=player_name,
                    team=team
                )
                
                if response.get("success"):
                    print(f"✅ {response.get('message')}")
                    return True
                else:
                    print(f"❌ Failed: {response.get('error')}")
                    return False
            
            print(f"\n[SIMULATED] Team Assignment:")
            print(f"  Player: {player_name}")
            print(f"  Team: {team.upper()}")
            await asyncio.sleep(0.5)
            
            return True
            
        except Exception as e:
            print(f"Error assigning team: {e}")
            return False
    
    async def send_chat_message(self, message: str) -> bool:
        """Send a chat message or command"""
        try:
            if not self.is_connected:
                print("Not connected to server")
                return False
            
            if USE_NODE_BRIDGE and self.node_process:
                response = await self._send_to_bridge(
                    "send_command",
                    command=message
                )
                
                if response.get("success"):
                    print(f"✅ {response.get('message')}")
                    return True
                else:
                    print(f"❌ Failed: {response.get('error')}")
                    return False
            
            print(f"\n[SIMULATED] Sending: {message}")
            return True
            
        except Exception as e:
            print(f"Error sending message: {e}")
            return False


class MinecraftClientAdvanced:
    """
    Advanced implementation notes for future development:
    
    For full bot functionality, you would need:
    
    1. Microsoft/Xbox Live Authentication:
       - OAuth 2.0 flow with Microsoft
       - Xbox Live token exchange
       - XSTS token generation
       
    2. Bedrock Protocol Implementation:
       - Packet serialization/deserialization
       - Encryption (if required)
       - Login packet sequence
       - Keep-alive packets
       
    3. Game Control:
       - Player movement packets
       - Entity interaction
       - Inventory management
       - Menu navigation (for custom server creation)
       
    4. Recommended Approach:
       - Use Node.js with bedrock-protocol library (most mature)
       - Or use a headless Minecraft client like MineFlayer's Bedrock version
       - Or interface with Minecraft through subprocess control
       
    5. Alternative Solutions:
       - Use Termux + Minecraft PE + automation scripts
       - Remote desktop control of actual Minecraft app
       - Use Minecraft Bedrock Dedicated Server API (if available)
    """
    pass
