import argparse
import sys
import os

def main():
    parser = argparse.ArgumentParser(description='Python implementation of wc')
    parser.add_argument('-l', '--lines', action='store_true', help='print the newline counts')
    parser.add_argument('-w', '--words', action='store_true', help='print the word counts')
    parser.add_argument('-c', '--bytes', action='store_true', help='print the byte counts')
    parser.add_argument('files', nargs='*', help='files to process')

    args = parser.parse_args()

    # Если флаги не указаны, показываем всё по умолчанию
    show_all = not (args.lines or args.words or args.bytes)

    total_l, total_w, total_c = 0, 0, 0

    for file_path in args.files:
        if not os.path.exists(file_path):
            print(f"wc: {file_path}: No such file or directory", file=sys.stderr)
            continue

        try:
            with open(file_path, 'rb') as f:
                content = f.read()
                
            # Считаем байты (размер объекта bytes)
            c = len(content)
            
            # Декодируем для подсчета строк и слов
            text = content.decode('utf-8', errors='ignore')
            l = text.count('\n')
            w = len(text.split())

            total_l += l
            total_w += w
            total_c += c

            print_line(l, w, c, file_path, args, show_all)
            
        except Exception as e:
            print(f"wc: {file_path}: {e}", file=sys.stderr)

    if len(args.files) > 1:
        print_line(total_l, total_w, total_c, "total", args, show_all)

def print_line(l, w, c, name, args, show_all):
    res = []
    if show_all or args.lines: res.append(f"{l:8}")
    if show_all or args.words: res.append(f"{w:8}")
    if show_all or args.bytes: res.append(f"{c:8}")
    print(f"{''.join(res)} {name}")

if __name__ == "__main__":
    main()