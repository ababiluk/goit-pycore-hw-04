import sys
from pathlib import Path
from colorama import Fore, Style, init

init(autoreset=True)

def visualize_directory(path, indent=""):
    try:
        base_path = Path(path)
        
        if not base_path.exists() or not base_path.is_dir():
            print(f"{Fore.RED}Помилка: Шлях не існує або це не директорія.")
            return

        for item in sorted(base_path.iterdir()):
            if item.name in ['venv', '.git', '__pycache__']:
                continue
                
            if item.is_dir():
                print(f"{indent}{Fore.BLUE}📂 {item.name}")
                visualize_directory(item, indent + "  ")
            else:
                print(f"{indent}{Fore.GREEN}📜 {item.name}")
                
    except Exception:
        print(f"{Fore.RED}Виникла помилка при читанні директорії.")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(f"{Fore.YELLOW}Використання: python task_3.py /шлях/до/директорії")
    else:
        visualize_directory(sys.argv[1])