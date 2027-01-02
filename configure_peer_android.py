#!/usr/bin/env python3
# -*- coding: utf-8 -*-

# =====================================================================================
# === ANDROID WIREGUARD PEER CONFIGURATION SCRIPT (v2.1 - Strategic Migration Phase 1) ===
# === SKRYPT KONFIGURACJI PEERA WIREGUARD DLA ANDROID (v2.1 - Faza 1 Migracji Strategicznej) ===
# =====================================================================================

import os
import subprocess
import yaml
import sys
import json
import re

# --- Configuration ---
# --- Konfiguracja ---
CONFIG_FILE = 'config.yaml'
QR_CODE_PATH = './'


# =====================================================================================
# === HELPER FUNCTIONS ===
# === FUNKCJE POMOCNICZE ===
# =====================================================================================

def run_ssh_command(host_ip, user, command):
    """
    Executes a command on a remote machine using standard ssh.
    """
    full_command = ['ssh', '-o', 'StrictHostKeyChecking=no', '-o', 'ConnectTimeout=10', f'{user}@{host_ip}', command]
    try:
        process = subprocess.Popen(full_command, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True,
                                   encoding='utf-8')
        stdout, stderr = process.communicate()
        if process.returncode != 0:
            print(f"❌ Error executing SSH command on {host_ip}: {stderr.strip()}")
            print(f"❌ Błąd wykonania polecenia SSH na {host_ip}: {stderr.strip()}")
        return process.returncode, stdout.strip()
    except Exception as e:
        print(f"❌ An unexpected error occurred during SSH: {e}")
        print(f"❌ Wystąpił nieoczekiwany błąd podczas SSH: {e}")
        return 1, ""


def run_local_command(command, command_input=None):
    """
    Executes a local command, optionally with input data.
    """
    try:
        process = subprocess.run(command, input=command_input, capture_output=True, text=True, encoding='utf-8',
                                 check=True)
        return process.returncode, process.stdout.strip()
    except subprocess.CalledProcessError as e:
        print(f"❌ Error executing local command '{' '.join(e.cmd)}': {e.stderr.strip()}")
        print(f"❌ Błąd wykonania lokalnego polecenia '{' '.join(e.cmd)}': {e.stderr.strip()}")
        return e.returncode, ""
    except Exception as e:
        print(f"❌ An unexpected error occurred: {e}")
        print(f"❌ Wystąpił nieoczekiwany błąd: {e}")
        return 1, ""


def load_config():
    """
    Loads the main configuration file.
    """
    if not os.path.exists(CONFIG_FILE):
        print(f"❌ Config file '{CONFIG_FILE}' not found.")
        print(f"❌ Plik konfiguracyjny '{CONFIG_FILE}' nie został znaleziony.")
        return None
    try:
        with open(CONFIG_FILE, 'r', encoding='utf-8') as f:
            return yaml.safe_load(f) or {}
    except (IOError, yaml.YAMLError) as e:
        print(f"❌ Error loading config file '{CONFIG_FILE}': {e}")
        print(f"❌ Błąd ładowania pliku konfiguracyjnego '{CONFIG_FILE}': {e}")
        return None


def save_config(config_data):
    """
    Saves configuration data back to the YAML file.
    """
    try:
        with open(CONFIG_FILE, 'w', encoding='utf-8') as f:
            yaml.dump(config_data, f, default_flow_style=False, sort_keys=False)
    except (IOError, yaml.YAMLError) as e:
        print(f"❌ Error saving config file '{CONFIG_FILE}': {e}")
        print(f"❌ Błąd zapisu pliku konfiguracyjnego '{CONFIG_FILE}': {e}")


# =====================================================================================
# === MAIN SCRIPT LOGIC ===
# =====================================================================================

def main():
    os.system("clear || cls")
    print("=" * 70)
    print("=== ANDROID WIREGUARD PEER WIZARD (v2.1 - PSK ENABLED) ===")
    print("=== KREATOR PEERA WIREGUARD DLA ANDROID (v2.1 - Obsługa PSK) ===")
    print("=== PHASE 1: IMMEDIATE TACTICAL COUNTERMEASURE (2026/2027) ===")
    print("=" * 70)

    config = load_config()
    if not config: return

    # --- Krok 1: Wczytaj ustawienia ---
    global_settings = config.get('GLOBAL_SETTINGS', {})
    gcp_settings = global_settings.get('gcp', {})
    vm_settings = global_settings.get('vm', {})
    vpn_settings = global_settings.get('vpn', {})

    if not all([gcp_settings, vm_settings, vpn_settings]):
        print("\n❌ ERROR: 'GLOBAL_SETTINGS' section in config.yaml is incomplete.")
        print("❌ BŁĄD: Sekcja 'GLOBAL_SETTINGS' w config.yaml jest niekompletna.")
        return

    ADMIN_USER = vm_settings.get('admin_user', 'blox_tak_server_admin')
    EUD_SUBNET_PREFIX = vpn_settings.get('eud_subnet_prefix')
    SERVER_SUBNET_CIDR = vpn_settings.get('server_subnet')

    # --- Krok 2: Wybierz serwer ---
    servers = {k: v for k, v in config.items() if isinstance(v, dict) and 'name' in v}
    if not servers:
        print(f"\n❌ No server machine configurations found in '{CONFIG_FILE}'.")
        return

    print("\nAvailable servers / Dostępne serwery:")
    for key, data in servers.items():
        print(f"  - {key}: {data['name']}")

    server_key = input("\nSelect server / Wybierz serwer:\n> ").strip().upper()
    if server_key not in servers:
        print(f"\n❌ ERROR: Key '{server_key}' not found.")
        return

    server_data = servers[server_key]
    instance_name = server_data.get('name')
    ssh_host_ip = server_data.get('internal_ip')
    server_external_ip = server_data.get('external_ip')

    if not all([instance_name, ssh_host_ip, server_external_ip]):
        print(f"\n❌ ERROR: Configuration for '{server_key}' is incomplete. Run configure_peer.py first.")
        return

    # --- Krok 3: Przygotuj adresację IP ---
    vm_number_match = re.search(r'\d+', server_key)
    if not vm_number_match:
        print(f"❌ ERROR: Cannot determine server number from key '{server_key}'.")
        return
    vm_number = vm_number_match.group(0)

    server_ip_prefix = '.'.join(SERVER_SUBNET_CIDR.split('.')[:3]) + '.'
    server_vpn_ip = f"{server_ip_prefix}{vm_number}"

    last_octet = server_data.get('last_eud_octet', 0)
    new_octet = last_octet + 1
    client_name = f"EUD{new_octet}"
    client_vpn_ip = f"{EUD_SUBNET_PREFIX}{new_octet}"

    print(f"\n🚀 Configuring new peer '{client_name}' with IP {client_vpn_ip} and PSK protection...")

    # --- Krok 4: Pobieranie klucza publicznego serwera ---
    print("\n--- Step 4: Retrieving server's public key ---")
    code, server_public_key = run_ssh_command(ssh_host_ip, ADMIN_USER, "sudo cat /etc/wireguard/server_public.key")
    if code != 0 or not server_public_key:
        print("❌ ERROR: Failed to retrieve server's public key.")
        return
    print("✅ Server public key retrieved.")

    # --- Krok 5: Generowanie kluczy i PSK ---
    print("\n--- Step 5: Generating client keys and Unique PSK ---")
    # Private/Public Keys
    code, client_private_key = run_local_command(['wg', 'genkey'])
    if code != 0: return
    code, client_public_key = run_local_command(['wg', 'pubkey'], command_input=client_private_key)
    if code != 0: return

    # Phase 1: 256-bit PresharedKey per EUD (Noise_IKpsk2)
    code, client_psk = run_local_command(['wg', 'genpsk'])
    if code != 0: return
    print("✅ Client keys and unique PSK generated.")

    # --- Krok 6: Dodawanie peera do konfiguracji serwera ---
    print("\n--- Step 6: Adding peer to server config ---")
    # Added PresharedKey to server config string
    peer_config_content = f"printf '\\n# Peer: {client_name}\\n[Peer]\\nPublicKey = {client_public_key}\\nPresharedKey = {client_psk}\\nAllowedIPs = {client_vpn_ip}/32\\n'"
    remote_command = f"sudo bash -c \"{peer_config_content} >> /etc/wireguard/wg0.conf\""
    code, _ = run_ssh_command(ssh_host_ip, ADMIN_USER, remote_command)
    if code != 0: return
    print("✅ Peer with PSK added to server configuration.")

    # --- Krok 7: Restartowanie usługi WireGuard ---
    print("\n--- Step 7: Restarting WireGuard service ---")
    code, _ = run_ssh_command(ssh_host_ip, ADMIN_USER, "sudo systemctl restart wg-quick@wg0")
    if code != 0: return
    print("✅ WireGuard service restarted.")

    # --- Krok 8: Generowanie kodu QR ---
    print("\n--- Step 8: Creating QR code ---")
    allowed_ips = f"{ssh_host_ip}/32, {server_vpn_ip}/32"

    # Client config including the PresharedKey
    client_conf_content = f"""[Interface]
PrivateKey = {client_private_key}
Address = {client_vpn_ip}/32
DNS = 8.8.8.8

[Peer]
PublicKey = {server_public_key}
PresharedKey = {client_psk}
Endpoint = {server_external_ip}:51820
AllowedIPs = {allowed_ips}
PersistentKeepalive = 25
"""
    qr_filename = os.path.join(QR_CODE_PATH, f"QR_{client_name}_{server_key}.png")
    code, _ = run_local_command(['qrencode', '-o', qr_filename, '-t', 'PNG'], command_input=client_conf_content)

    if code == 0:
        print("\n" + "=" * 70)
        print("✨ FINISHED SUCCESSFULLY! / ZAKOŃCZONO POMYŚLNIE! ✨")
        print(f"✅ QR code with PSK saved to: {os.path.abspath(qr_filename)}")
        print("\nOOB NOTICE: Distribute this QR code ONLY via secure physical scan.")
        print("UWAGA OOB: Dystrybuuj ten kod QR TYLKO poprzez bezpośredni skan z ekranu.")

        config[server_key]['last_eud_octet'] = new_octet
        save_config(config)
        print(f"\n✅ Updated config file counter.")
        print("=" * 70)
    else:
        print("\n❌ ERROR: Failed to generate QR code (check if 'qrencode' is installed).")


if __name__ == '__main__':
    main()