import argparse
import os
import sys

def main():
    parser = argparse.ArgumentParser(prog='ls', description='Python implementation of ls')
    parser.add_argument('-1', dest='one_column', action='store_true', help='list one file per line')
    parser.add_argument('-a', '--all', action='store_true', help='do not ignore entries starting with .')
    parser.add_argument('path', nargs='?', default='.', help='directory to list')

    args = parser.parse_args()

    try:
        # Проверка существования пути
        if not os.path.exists(args.path):
            print(f"ls: {args.path}: No such file or directory", file=sys.stderr)
            sys.exit(1)

        if os.path.isdir(args.path):
            files = os.listdir(args.path)
            
            # Обработка флага -a
            if args.all:
                files.extend(['.', '..'])
            else:
                files = [f for f in files if not f.startswith('.')]

            # Сортировка имен файлов
            files.sort()

            for f in files:
                print(f)
        else:
            # Если аргумент — это файл, просто печатаем его имя
            print(args.path)

    except Exception as e:
        print(f"ls: {e}", file=sys.stderr)

if __name__ == "__main__":
    main()