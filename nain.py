import random
import os
import time

# Windows komandlar satrida ranglarni yoqish uchun
os.system('')

# ANSI yorqin ranglar (Terminal uchun)
GREEN = '\033[92m'
RED = '\033[91m'
YELLOW = '\033[93m'
CYAN = '\033[96m'
MAGENTA = '\033[95m'
RESET = '\033[0m'

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def print_banner():
    clear_screen()
    print(CYAN + "==================================================")
    print(YELLOW + "      🚀 SUPER SON TOPISH O'YINI 🚀      ")
    print(CYAN + "==================================================" + RESET)
    print(MAGENTA + "  O'z omadingizni va intuitsiyangizni sinab ko'ring!\n" + RESET)

def play_game():
    level = 1
    score = 0
    
    while True:
        print_banner()
        print(GREEN + f"🌟 BOSQICH: {level}  |  🏆 BALL: {score}" + RESET)
        print("-" * 50 + "\n")
        
        max_num = level * 10
        bot = random.randint(1, max_num)
        attempts = 3 + (level // 2) # Har darajada urinishlar soni ortib boradi
        
        print(f"Men {CYAN}1{RESET} dan {CYAN}{max_num}{RESET} gacha bo'lgan bitta son o'yladim.")
        print(f"Sizda jami {YELLOW}{attempts}{RESET} ta urinish bor.\n")
        
        won = False
        
        while attempts > 0:
            try:
                javob = input(f"Soningizni kiriting (Qolgan urinishlar - {RED}{attempts}{RESET}): ")
                player = int(javob)
                
                if player == bot:
                    print(GREEN + "\n🎉 QOYILMAQOM! Siz sonni topdingiz! 🎉" + RESET)
                    score += (attempts * 10) * level
                    won = True
                    break
                elif player < bot:
                    print(YELLOW + "⬆️  Kattaroq son o'yladim..." + RESET)
                else:
                    print(YELLOW + "⬇️  Kichikroq son o'yladim..." + RESET)
                    
                attempts -= 1
                
            except ValueError:
                print(RED + "❌ Iltimos, faqat raqam kiriting!" + RESET)
                
        if won:
            level += 1
            print(CYAN + f"\nKeyingi bosqichga o'tyapmiz... (Joriy ballingiz: {score})" + RESET)
            time.sleep(2.5)
        else:
            print(RED + f"\n💀 Yutqazdingiz! Men o'ylagan son {CYAN}{bot}{RED} edi." + RESET)
            print(MAGENTA + f"Sizning yakuniy ballingiz: {score}" + RESET)
            
            print("\n" + "=" * 50)
            yana = input(YELLOW + "Yana o'ynaysizmi? (ha/yo'q): " + RESET).lower()
            if yana == 'ha':
                level = 1
                score = 0
            else:
                print(CYAN + "\nO'yin uchun rahmat! Xayr!" + RESET)
                break

if __name__ == "__main__":
    try:
        play_game()
    except KeyboardInterrupt:
        print(RED + "\n\nO'yin to'xtatildi. Xayr!" + RESET)