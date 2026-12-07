#!/usr/bin/env python3
# BZ GLORY Termux-only order/credit manager. Does not connect to Free Fire.
import json, os, time, getpass
from pathlib import Path
ROOT=Path(__file__).resolve().parent
DB=ROOT/'termux_orders.json'
ADMIN_PIN=os.getenv('ADMIN_PIN','777666')

def load():
    if DB.exists(): return json.loads(DB.read_text())
    return {'credits':{},'orders':[],'next_id':1}
def save(d): DB.write_text(json.dumps(d,indent=2,ensure_ascii=False))
def line(): print('-'*38)
def admin(): return getpass.getpass('Admin PIN: ') == ADMIN_PIN
def new_order(d):
    uid=input('Guild ID: ').strip()
    if not uid.isdigit(): print('Invalid Guild ID.'); return
    try: qty=int(input('Squad quantity (4/8/12 etc): ').strip())
    except ValueError: print('Enter a number.'); return
    if qty<=0 or qty%4: print('Quantity must be a positive multiple of 4.'); return
    cost=qty//4
    user=input('Member name/Telegram username: ').strip() or 'Member'
    bal=d['credits'].get(user,0)
    if bal<cost: print(f'Insufficient credits: need {cost}, balance {bal}.'); return
    d['credits'][user]=bal-cost
    oid=d['next_id']; d['next_id']+=1
    d['orders'].append({'id':oid,'guild_id':uid,'quantity':qty,'member':user,'credits_charged':cost,'status':'PENDING_MANUAL_ACTION','created':time.strftime('%Y-%m-%d %H:%M:%S')})
    save(d); print(f'Order #{oid} recorded. Status: PENDING_MANUAL_ACTION (not sent to game).')
def admin_menu(d):
    if not admin(): print('PIN incorrect.'); return
    while True:
        line(); print('ADMIN MENU | PIN 777666'); print('1) Add credits  2) Update order status  3) View orders  0) Back')
        c=input('Select: ').strip()
        if c=='0': return
        if c=='1':
            u=input('Member name: ').strip()
            try: n=int(input('Credits to add: ').strip())
            except ValueError: print('Invalid amount.'); continue
            if not u or n<=0: print('Use a name and positive amount.'); continue
            d['credits'][u]=d['credits'].get(u,0)+n; save(d); print('Credit updated.')
        elif c=='2':
            try: oid=int(input('Order ID: ').strip())
            except ValueError: print('Invalid ID.'); continue
            order=next((x for x in d['orders'] if x['id']==oid),None)
            if not order: print('Order not found.'); continue
            st=input('Status (APPROVED / REJECTED / COMPLETED): ').strip().upper()
            if st not in ('APPROVED','REJECTED','COMPLETED'): print('Unsupported status.'); continue
            order['status']=st; save(d); print('Status updated. Only recordkeeping; no game action is triggered.')
        elif c=='3': show(d)
        else: print('Invalid choice.')
def show(d):
    line(); print('ORDERS')
    for o in d['orders'][-30:]: print(f"#{o['id']} | Guild {o['guild_id']} | qty {o['quantity']} | {o['member']} | {o['status']} | {o['created']}")
    if not d['orders']: print('No orders yet.')
    line()
def main():
    d=load()
    while True:
        line(); print('BZ GLORY | TERMUX ONLY'); print('1) Create order  2) My credits  3) View order log  4) Admin panel  0) Exit')
        c=input('Select: ').strip()
        if c=='0': break
        elif c=='1': new_order(d); d=load()
        elif c=='2':
            u=input('Member name/Telegram username: ').strip(); print('Credits:',d['credits'].get(u,0))
        elif c=='3': show(d)
        elif c=='4': admin_menu(d); d=load()
        else: print('Invalid choice.')
if __name__=='__main__': main()
