import subprocess
import threading

def ping():
    count = 0
    process = subprocess.Popen(['ping', 'google.com', '-n', '10'], stdout=subprocess.PIPE, text=True) #'-t' for continuous ping
    for line in process.stdout:
      if(len(line.strip())>0 and count>1 and count<12):
          print(f"[{count-1}]{line.strip()}")
      count += 1

# Create and start the thread
ping_thread = threading.Thread(target=ping)
ping_thread.start()

# Main thread continues
print("Ping started in background thread...")

# Wait for thread to complete
ping_thread.join()

# Continue after thread is done
print("Background thread done. Moving to next step...")

# Run
# python Thread.py