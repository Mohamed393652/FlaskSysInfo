from flask import Flask, render_template
import socket
import os
import subprocess

app = Flask(__name__)

@app.route("/")
def index():
    hostname = socket.gethostname()
    ip = socket.gethostbyname(hostname)
    uptime = subprocess.check_output("uptime -p", shell=True).decode().strip()
    name = "Hamza"   
    return render_template("index.html", hostname=hostname, ip=ip, uptime=uptime,name = name)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
