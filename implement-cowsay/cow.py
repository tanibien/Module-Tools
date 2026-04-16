import argparse
import cowsay
import sys

def main():
    # Получаем список доступных персонажей
    chars = sorted(cowsay.char_names)

    parser = argparse.ArgumentParser(
        prog='cowsay',
        description='Make animals say things'
    )

    parser.add_argument(
        '--animal', 
        choices=chars,
        default='cow',
        help='The animal to be saying things.'
    )

    parser.add_argument(
        'message', 
        nargs='+', 
        help='The message to say.'
    )

    args = parser.parse_args()
    message_text = " ".join(args.message)

    # Используем универсальную функцию draw
    print(cowsay.get_output_string(args.animal, message_text))

if __name__ == "__main__":
    main()