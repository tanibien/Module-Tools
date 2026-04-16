const fs = require('fs');

const args = process.argv.slice(2);
const flags = args.filter(arg => arg.startsWith('-'));
const files = args.filter(arg => !arg.startsWith('-'));

const showLines = flags.includes('-l');
const showWords = flags.includes('-w');
const showBytes = flags.includes('-c');
// Если флаги не переданы, показываем всё (стандартное поведение wc)
const showAll = !showLines && !showWords && !showBytes;

let totalLines = 0;
let totalWords = 0;
let totalBytes = 0;

files.forEach(filePath => {
    try {
        if (!fs.existsSync(filePath)) {
            console.error(`wc: ${filePath}: No such file or directory`);
            return;
        }

        const stats = fs.statSync(filePath);
        const content = fs.readFileSync(filePath, 'utf8');
        
        const lineCount = content.split('\n').length - 1;
        const wordCount = content.trim() === '' ? 0 : content.trim().split(/\s+/).length;
        const byteCount = stats.size;

        totalLines += lineCount;
        totalWords += wordCount;
        totalBytes += byteCount;

        printStats(lineCount, wordCount, byteCount, filePath);
    } catch (err) {
        console.error(`wc: ${filePath}: Error reading file`);
    }
});

// Если файлов больше одного, выводим строку "total"
if (files.length > 1) {
    printStats(totalLines, totalWords, totalBytes, 'total');
}

function printStats(l, w, c, name) {
    let output = "";
    if (showAll || showLines) output += `${l.toString().padStart(8, ' ')}`;
    if (showAll || showWords) output += `${w.toString().padStart(8, ' ')}`;
    if (showAll || showBytes) output += `${c.toString().padStart(8, ' ')}`;
    console.log(`${output} ${name}`);
}