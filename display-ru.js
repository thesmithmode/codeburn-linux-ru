const cbRuFindingNames=__CB_RU_FINDINGS__;
function cbRuFindingTitle(t) {
  if (Gu !== "ru" || typeof t !== "string") return t;
  return Object.hasOwn(cbRuFindingNames,t) ? cbRuFindingNames[t] :
     t.replace(/^(\d+) context-heavy sessions?$/, "Сессий с большим контекстом: $1")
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
