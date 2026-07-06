#!/bin/bash

# Redirect stdout (1) and stderr (2) to the log file
LOG_FILE="/home/exedev/setup.log"
exec > "$LOG_FILE" 2>&1

# Core
git config --global url."https://github-pat.int.exe.xyz".insteadOf https://github.com

# Mise
curl https://mise.run | sh
echo "eval \"\$(~/.local/bin/mise activate bash)\"" >> ~/.bashrc
/home/exedev/.local/bin/mise use -g maven
/home/exedev/.local/bin/mise use -g java@temurin-21
/home/exedev/.local/bin/mise use -g node
/home/exedev/.local/bin/mise use -g npm
eval "$(/home/exedev/.local/bin/mise activate bash)"

# Pi
/home/exedev/.local/bin/pi install npm:@gotgenes/pi-permission-system

mkdir -p ~/.pi/agent/extensions/pi-permission-system
PERM_FILE=~/.pi/agent/extensions/pi-permission-system/config.json
cat << 'EOF' > $PERM_FILE
{
  "permission": {
    "*": "allow",
    "path": {
      "*": "allow",
      "*.env": "deny",
      "*.env.*": "deny",
      "*.env.example": "allow"
    },
    "bash": {
      "*": "ask",
      "rm -rf *": "deny",
      "sudo *": "ask"
    },
    "external_directory": "ask"
  }
}
EOF