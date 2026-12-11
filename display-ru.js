const cbRuFindingNames=__CB_RU_FINDINGS__;
function cbRuFindingTitle(t) {
  if (Gu !== "ru" || typeof t !== "string") return t;
  return Object.hasOwn(cbRuFindingNames,t) ? cbRuFindingNames[t] :
     t.replace(/^(\d+) possibly low-worth expensive sessions?$/, "Дорогие сессии, которые стоит проверить ($1)")
      .replace(/^(\d+) calls? crossed the long-context price line, (.+) extra$/, "Вызовов сверх порога длинного контекста: $1 · доплата $2")
      .replace(/^(\d+) context-heavy sessions?$/, "Сессий с большим контекстом: $1")
      .replace(/^(\d+) high-cost session outliers?$/, "Необычно дорогих сессий: $1")
      .replace(/^(\d+) sessions? with a low cache hit rate$/, "Сессий с низкой долей попаданий в кэш: $1");
}
function cbRuPeriod(t) {
  if (Gu !== "ru" || typeof t !== "string") return t;
  return t.replace(/^Today(?=\s|$)/, "Сегодня")
     .replace(/^Last (\d+) Days?$/i, "Последние $1 дн.")
     .replace(/^Last (\d+) Months?$/i, "Последние $1 мес.")
     .replace(/^This Month$/i,"Этот месяц")
     .replace(/^(Lifetime|All Time)$/i,"За всё время");
}
function cbRuReportLabel(t) {
  if (Gu !== "ru") return t;
  const labels = {"Weekly":"За неделю","Daily":"За сутки","Monthly":"За месяц","5-hour":"За 5 часов","5 hours":"За 5 часов","estimated":"оценка","measured":"измерено","derived":"расчёт"};
  return Object.hasOwn(labels,t) ? labels[t] : t;
}

// Translate report templates at render time. Leave file contents and shell commands intact.
function cbRuFixLabel(t) {
  if (Gu !== "ru" || typeof t !== "string") return t;
  return t.replace(/^Add to ~\/\.zshrc or ~\/\.bashrc:$/, "Добавьте в ~/.zshrc или ~/.bashrc")
    .replace(/^Paste at the start of your NEXT expensive thread \(one-time, do not add to (.+)\):$/, "Вставьте один раз в начале следующей ресурсоёмкой сессии. Не добавляйте в $1.")
    .replace(/^Keep the prompt cache valid:$/, "Как сохранить кэш запросов")
    .replace(/^Stay under the long-context price line:$/, "Как избежать доплаты за длинный контекст");
}

function cbRuFixText(fix) {
  const t = fix.text;
  if (Gu !== "ru" || typeof t !== "string" || !["session-opener", "manual"].includes(fix.destination)) return t;
  return t.replace(/^Before continuing, name the deliverable in one sentence \(PR title, file changed, command output you expect\)\. Stop and check with me if \(a\) you spend more than 10 minutes without an edit, or \(b\) the same approach fails twice\. Do not retry past two attempts on any single fix\.$/,
    "Сначала опиши ожидаемый результат одним предложением. Укажи заголовок PR, изменяемый файл или ожидаемый вывод команды. Если за 10 минут не будет ни одной правки или один подход дважды не сработает, остановись и согласуй со мной дальнейшие действия. На каждое исправление отводи не больше двух попыток.")
    .replace(/^Start fresh before continuing\. Use only the current goal, the relevant files, the failing command\/output, and the constraints below\. Restate the working context in under 10 bullets before editing\.$/,
      "Начни с чистого листа. Учитывай только текущую цель, нужные файлы, команду с ошибкой и её вывод, а также ограничения ниже. Перед правками кратко изложи контекст менее чем в 10 пунктах.")
    .replace(/^Stay on one model per session, and start a new session after editing instruction files or MCP config instead of continuing the old one\.$/,
      "Используйте одну модель в рамках сессии. После изменения инструкций или настроек MCP начните новую сессию.")
    .replace(/^Compact or start a fresh session before the prompt passes (.+)\.$/, (_, list) =>
      "Сожмите контекст или начните новую сессию до достижения порога в " + list.replace(/(\d+(?:\.\d+)?[KM]?) on /g, "$1 токенов для ") + ".");
}

function cbRuExplanation(t) {
  if (Gu !== "ru" || typeof t !== "string") return t;
  const rows = s => s.replace(/ on (\d{4}-\d\d-\d\d):/g, " за $1 —")
    .replace(/; \+(\d+) more$/, ". Ещё $1")
    .replace(/\bno edit turns\b/g, "нет шагов с правками")
    .replace(/\bno one-shot edit turns\b/g, "нет правок с первой попытки")
    .replace(/(\d+) retries/g, "повторных попыток: $1")
    .replace(/ effective input\/cache vs ([\d.KMB]+) output/g, " входных токенов с учётом кэша и $1 выходных")
    .replace(/, ([\d.]+)x previous session input/g, ", вход в $1 раза больше, чем в предыдущей сессии")
    .replace(/% of ([\d.KMB]+) input/g, "% из $1 входных токенов");
  return t.replace(/^Your bash output cap is (.+?) chars( \(default\))?\. Most output fits in (.+?)\. The extra (.+?) tokens per bash call is trailing noise\.$/,
    (_, cap, def, typical, extra) => "Лимит вывода Bash — " + cap + " символов" + (def ? " по умолчанию" : "") + ". Обычно хватает " + typical + ". По оценке CodeBurn, лишний вывод занимает " + extra + " токенов на вызов.")
    .replace(/^Sessions with meaningful spend but weak delivery signals: (.+)\. This is a review candidate, not proof of waste: .+habit\.$/,
      (_, list) => "Дорогие сессии без явных признаков результата — " + rows(list) + ". Проверьте их вручную. CodeBurn учитывает отсутствие правок, повторные попытки и отсутствие команд Git для отправки изменений. Сами по себе эти признаки не доказывают, что расходы были лишними.")
    .replace(/^These sessions read less than (\d+)% of their input from the prompt cache: (.+)\. Healthy agent sessions usually sit above (\d+)%\. Low rates .+again\.$/,
      (_, threshold, list, target) => "В этих сессиях из кэша прочитано менее " + threshold + "% входных токенов — " + rows(list) + ". Обычно доля превышает " + target + "%. Смена модели или инструментов, правка инструкций и долгие паузы могут привести к повторной оплате всего запроса.")
    .replace(/^Effective input\/cache tokens swamp output in these sessions: (.+)\. This can come from .+overhead\.$/,
      (_, list) => "Объём входных данных с учётом кэша намного больше объёма ответов — " + rows(list) + ". Причиной может быть сложность задачи, накопленный контекст или прерванная работа. Чтобы сократить повторную передачу данных, начните новую сессию с текущей целью и нужными файлами.")
    .replace(/^(\d+) of (\d+) calls \(([\d.]+)%\) in (\d+) sessions? sent more prompt tokens than the model's long-context threshold \((.+)\), so each of those requests billed at the higher tier\. The context may have been needed; this is what it cost\.$/,
      (_, count, total, pct, sessions, list) => "Порог длинного контекста превысили " + count + " из " + total + " вызовов (" + pct + "%). Затронуто сессий: " + sessions + ". " + list.replace(/ above /g, " свыше ").replace(/: (\d+) calls?/g, " — вызовов: $1") + ". Для них применён повышенный тариф. Такой объём контекста мог быть необходим.");
}

function cbRuDuration(t) {
  if (Gu !== "ru") return t;
  const units = {ms:"мс",s:"с",m:"мин",h:"ч"};
  return t.replace(/(\d)(ms|s|m|h)\b/g, (_, n, unit) => n + "\u00a0" + units[unit]);
}
