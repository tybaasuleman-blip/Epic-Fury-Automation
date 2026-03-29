import requests
import time
import random

URL = "http://127.0.0.1:8000/fuse"

def run_sensor():
    print("[!] Unit 8200 Sensor Stream Active. Monitoring Pasteur St...")
    
    activities = ["Normal traffic", "Security shift change", "Black SUV Convoy", "Target vehicle detected"]
    
    while True:
        current_act = random.choice(activities)
        is_deviation = True if "Convoy" in current_act or "Target" in current_act else False
        
        data = {
            "source": "CCTV_HACK_ZONE_04",
            "activity": current_act,
            "pattern_deviation": is_deviation,
            "confidence": round(random.uniform(0.6, 0.99), 2)
        }
        
        try:
            r = requests.post(URL, json=data)
            res = r.json()
            
            print(f"[*] Intel: {current_act} | AI Decision: {res['decision']}")
            
            if res['strike_authorized']:
                print("\n" + "!"*50)
                print("CRITICAL: TARGET VULNERABLE. STRIKE AUTHORIZED.")
                print("!"*50 + "\n")
                
        except Exception as e:
            print(f"[-] Transmission Failure: {e}")
            
        time.sleep(4)

if __name__ == "__main__":
    run_sensor()