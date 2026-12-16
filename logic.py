import os

if os.name == 'nt': #Windows
    import msvcrt as ms
    
    def check(key: str) -> bool:
        if ms.kbhit():
            if ms.getch() == bytes(key):
                return True
        return False
        

else: #Mac/Linux/iOS
    import sys, termios, tty, select
    
    def check(key: str) -> bool:
        #Get keyboard:
        keyboard = sys.stdin.fileno()
        #Save terminal settings:
        default = termios.tcgetattr(keyboard)
        #Cbreak mode:
        try:
            tty.setcbreak(keyboard)
            #Read byte:
            ch = select.select([sys.stdin], [], [], 0.1)
            
        finally:
            termios.tcsetattr(keyboard, termios.TCSADRAIN, default)
        
        if len(ch[0]) > 0:
            if sys.stdin.read(1) == key:
                return True
        return False



#Test:
import time

if __name__ == "__main__":
    print("Presiona 'w' para ganar. Tienes 5 segundos.")
    start = time.time()
    while time.time() - start < 5:
        if check('w'):
            print("\n¡Presionaste W! Ganaste.")
            break
        time.sleep(0.1)
    else:
        print("\nSe acabó el tiempo.")
        
        

