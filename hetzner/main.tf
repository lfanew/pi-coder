terraform {
  required_providers {
    hcloud = {
      source  = "opentofu/hcloud"
      version = "~> 1.66.0"
    }
  }
}

variable "hcloud_token" {
  type      = string
  sensitive = true
}

# This will securely prompt you in the terminal
variable "openrouter_api_key" {
  type        = string
  description = "Enter your OpenRouter API Key"
  sensitive   = true # Hides your key from showing up in console outputs or logs
}

provider "hcloud" {
  # IMPORTANT: Use the API token generated inside the "Vibes" project
  token = var.hcloud_token
}

# Look up your existing "SSH" firewall inside the Vibes project
data "hcloud_firewall" "ssh_fw" {
  name = "SSH"
}

resource "hcloud_server" "fedora_agent" {
  name        = "fedora-pi-agent-ashburn"
  image       = "fedora-44"
  server_type = "cpx11"
  location    = "ash" # Ashburn, VA, USA

  # Attach the lookup results from your existing firewall
  firewall_ids = [data.hcloud_firewall.ssh_fw.id]

  # Pass the Fedora cloud-config script
  # Pass the new variable into your setup.yml template
  user_data = templatefile("${path.module}/setup.yml", {
    openrouter_api_key = var.openrouter_api_key
  })
}

output "instance_ip" {
  value       = hcloud_server.fedora_agent.ipv4_address
  description = "The public IP address of your Fedora 44 agent in Ashburn."
}
