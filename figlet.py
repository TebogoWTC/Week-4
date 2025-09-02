import sys
import random
import pyfiglet

def main():
    fonts = pyfiglet.FigletFont.getFonts()
    
    if len(sys.argv) == 1:
        font = random.choice(fonts)
    elif len(sys.argv) == 3 and (sys.argv[1] == '-f' or sys.argv[1] == '--font') and sys.argv[2] in fonts:
        font = sys.argv[2]
    else:
        sys.exit("Error: Invalid arguments. Use -f or --font followed by a valid font name.")
    
    text = input("Enter text: ")
    figlet = pyfiglet.Figlet(font=font)
    print(figlet.renderText(text))

if __name__ == "__main__":
    main()