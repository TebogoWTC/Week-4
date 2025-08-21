emoji_dict = {
    ":thumbs_up:": "👍",
    ":thumbsup:": "👍",
    ":smile:": "😄",
    ":heart:": "❤️",
    ":sunglasses:": "😎",
    # Add more emoji mappings as needed
}

def emojize(text):
    for code, emoji in emoji_dict.items():
        text = text.replace(code, emoji)
    return text

def main():
    user_input = input("Enter a string with emoji codes: ")
    emojized_text = emojize(user_input)
    print("Emojized version:", emojized_text)

if __name__ == "__main__":
    main()