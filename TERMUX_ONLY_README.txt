BZ GLORY TERMUX-ONLY PANEL

Run in Termux:
  pkg update -y && pkg install python -y
  cd BZ-GLORYweb
  python termux_panel.py

Admin PIN defaults to 777666. You can set a different PIN for your own local panel with:
  ADMIN_PIN=yourpin python termux_panel.py

This CLI manages credit balance and an order ledger locally. Statuses are explicitly recordkeeping; it does NOT connect to or send squads to Free Fire.
