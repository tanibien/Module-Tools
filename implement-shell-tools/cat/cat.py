import argparse
import sys
import os

def main():
    parser = argparse.ArgumentParser(description='Python implementation of cat')
    # Добавляем флаги
    parser.add_argument('-n', '--numbers', action='store_true', help='number all output lines')
    parser.add_argument('-b', '--non-empty', action='store_true', help='number non-empty output lines')
    # Добавляем файлы (один или несколько)
    parser.add_argument('files', nargs='*', help='files to display')

    args = parser.parse_args()

    line_count = 1

    for file_path in args.files:
        if not os.path.exists(file_path):
            print(f"cat: {file_path}: No such file or directory", file=sys.stderr)
            continue

        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                for line in f:
                    # Убираем лишний перевод строки в конце, чтобы контролировать вывод
                    clean_line = line.rstrip('\n')
                    
                    if args.non_empty:
                        if clean_line.strip():
                            print(f"{line_count:>6}\t{clean_line}")
                            line_count += 1
                        else:
                            print(clean_line)
                    elif args.numbers:
                        print(f"{line_count:>6}\t{clean_line}")
                        line_count += 1
                    else:
                        print(clean_line)
        except Exception as e:
            print(f"cat: {file_path}: {e}", file=sys.stderr)

if __name__ == "__main__":
    main()