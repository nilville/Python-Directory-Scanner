import requests
from termcolor import colored

target_url = input(colored('[+] Enter target Url : ', 'cyan'))
wordlist = input(colored('[+] Enter your wordlist : ', 'cyan'))
clean_url = target_url.rstrip('/')

with open(wordlist, 'r') as f:
    lines = f.readlines()

line_number = 1
for line in lines:
    directory = line.strip()
    hidden_derectory = f'{clean_url}/{directory}'
    status_code = requests.get(hidden_derectory).status_code
    print(f'[-] Trying {line_number} : {hidden_derectory} -> {status_code}')
    line_number += 1
    if requests.get(hidden_derectory).status_code == 200:
        print(colored(f'[+] Found one :  {hidden_derectory}', 'green'))