const fs = require("fs");

// Получаем аргументы командной строки
const args = process.argv.slice(2);

// Отделяем флаги от путей к файлам
const flags = args.filter((arg) => arg.startsWith("-"));
const files = args.filter((arg) => !arg.startsWith("-"));

const showAllLineNumbers = flags.includes("-n");
const showNonEmptyLineNumbers = flags.includes("-b");

let globalLineCount = 1;

files.forEach((filePath) => {
  try {
    if (!fs.existsSync(filePath)) {
      console.error(`cat: ${filePath}: No such file or directory`);
      return;
    }

    const content = fs.readFileSync(filePath, "utf8");
    // Разделяем на строки. Используем регулярку, чтобы корректно работало с разными окончаниями строк
    const lines = content.split(/\r?\n/);

    // Если файл заканчивается переносом строки, split создаст лишний пустой элемент в конце. Убираем его.
    if (content.endsWith("\n") || content.endsWith("\r\n")) {
      lines.pop();
    }

    lines.forEach((line) => {
      let output = "";

      if (showNonEmptyLineNumbers) {
        // Флаг -b: нумеруем только НЕПУСТЫЕ строки
        if (line.trim().length > 0) {
          output = `${globalLineCount.toString().padStart(6, " ")}  ${line}`;
          globalLineCount++;
        } else {
          output = line;
        }
      } else if (showAllLineNumbers) {
        // Флаг -n: нумеруем ВЫЕ строки
        output = `${globalLineCount.toString().padStart(6, " ")}  ${line}`;
        globalLineCount++;
      } else {
        // Без флагов: просто строка
        output = line;
      }

      process.stdout.write(output + "\n");
    });
  } catch (err) {
    console.error(`cat: ${filePath}: Permission denied or error reading file`);
  }
});
