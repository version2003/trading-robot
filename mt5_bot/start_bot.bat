cd "C:\Users\neert\Downloads\trading robot\mt5_bot"
start cmd /k "python telegram_controller.py"
timeout /t 5
start cmd /k "C:\Users\neert\Downloads\ngrok-v3-stable-windows-amd64\ngrok.exe http 5000"
