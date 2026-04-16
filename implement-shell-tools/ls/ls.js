const fs = require('fs');
const path = require('path');

const args = process.argv.slice(2);
const flags = args.filter(arg => arg.startsWith('-'));
const paths = args.filter(arg => !arg.startsWith('-'));

const showHidden = flags.includes('-a');
// В данной задаче -1 подразумевается по умолчанию, так как мы пишем в stdout построчно

// Если путь не указан, используем текущую директорию '.'
const targetDir = paths.length > 0 ? paths[0] : '.';

try {
    if (!fs.existsSync(targetDir)) {
        console.error(`ls: ${targetDir}: No such file or directory`);
        process.exit(1);
    }

    const stats = fs.statSync(targetDir);

    if (stats.isDirectory()) {
        // Читаем содержимое папки
        let files = fs.readdirSync(targetDir);

        // Если есть флаг -a, добавляем текущую и родительскую директории
        if (showHidden) {
            files.unshift('.', '..');
        } else {
            // По умолчанию скрываем файлы, начинающиеся с точки
            files = files.filter(f => !f.startsWith('.'));
        }

        // Выводим каждый файл на новой строке (поведение -1)
        files.forEach(file => {
            console.log(file);
        });
    } else {
        // Если это файл, а не папка, просто выводим его имя
        console.log(targetDir);
    }
} catch (err) {
    console.error(`ls: cannot access '${targetDir}': ${err.message}`);
}