#!/usr/bin/env python3
import subprocess
import requests
from datetime import datetime

def check_service_status():
    """Check the status of all Chatterbox services"""
    print("🔍 Chatterbox Service Status Check")
    print("=" * 50)
    
    # Check Nginx
    try:
        nginx_status = subprocess.run(['systemctl', 'is-active', 'nginx'], 
                                 capture_output=True, text=True).stdout.strip()
        print(f"✅ Nginx: {nginx_status}")
    except:
        print("❌ Nginx: Error checking status")
    
    # Check Gradio English App
    try:
        result = subprocess.run(['netstat', '-tlnp'], capture_output=True, text=True)
        if ':7861' in result.stdout:
            print("✅ English TTS App: Running (port 7861)")
        else:
            print("❌ English TTS App: Not running")
    except:
        print("❌ English TTS App: Error checking")
    
    # Check Gradio Multilingual App
    try:
        result = subprocess.run(['netstat', '-tlnp'], capture_output=True, text=True)
        if ':7863' in result.stdout:
            print("✅ Multilingual TTS App: Running (port 7863)")
        else:
            print("❌ Multilingual TTS App: Not running")
    except:
        print("❌ Multilingual TTS App: Error checking")
    
    # Check External Access
    try:
        response = requests.get('http://69.62.72.117:7862/', timeout=10)
        if response.status_code == 200:
            print("✅ External Access: Working (http://69.62.72.117:7862)")
        else:
            print(f"⚠️  External Access: HTTP {response.status_code}")
    except Exception as e:
        print(f"❌ External Access: {e}")
    
    # Check Health Endpoint
    try:
        response = requests.get('http://69.62.72.117:7862/health', timeout=5)
        if response.text.strip() == "healthy":
            print("✅ Health Check: Passed")
        else:
            print("⚠️  Health Check: Unexpected response")
    except Exception as e:
        print(f"❌ Health Check: {e}")
    
    print("\n📊 Service URLs:")
    print("- Local English: http://localhost:7861")
    print("- Local Multilingual: http://localhost:7863") 
    print("- External Access: http://69.62.72.117:7862")
    print("- Health Check: http://69.62.72.117:7862/health")
    
    print(f"\n🕐 Last checked: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')} UTC")

if __name__ == "__main__":
    check_service_status()