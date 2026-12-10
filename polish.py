"""Reviewed overrides, shared terminology, and Russian-only layout styles."""
TERM = {
    'spend':'Расходы', 'cost':'Стоимость', 'calls':'Вызовы', 'api calls':'Вызовы API',
    'call':'Вызов', 'input':'Вход', 'output':'Вывод', 'input tok':'Входные',
    'output tok':'Выходные', 'input tokens':'Входные токены', 'output tokens':'Выходные токены',
    'cache read':'Чтение кэша', 'cache reads':'Чтение кэша',
    'cache write':'Запись в кэш', 'cache writes':'Запись в кэш',
    'cache read tokens':'Токены из кэша', 'cache write tokens':'Токены в кэш',
    'cache hit':'Попадания в кэш', 'reasoning':'Рассуждение', 'reasoning tokens':'Токены рассуждения',
    'model':'Модель','models':'Модели','sessions':'Сессии','session':'Сессия',
    'tokens':'Токены','turns':'Ходы','providers':'Сервисы','provider':'Сервис',
    'project':'Проект','projects':'Проекты','branch':'Ветка','branches':'Ветки',
    'worktree':'Рабочее дерево','no data':'Нет данных','estimated':'Оценка',
    'retry tax':'Цена повторов','one-shot':'С первой попытки','settings':'Настройки',
    'compare':'Сравнить','loading…':'Загрузка…','refresh':'Обновить','off':'Выкл.',
    'budget':'Бюджет','export':'Экспорт','actions':'Действия','cohorts':'Группы',
    'save':'Сохранить','cancel':'Отмена','close':'Закрыть','back':'Назад',
}
OVERRIDES = {
 'common.subject.usage':'данные об использовании','common.subject.spend':'данные о расходах',
 'common.subject.sessions':'список сессий','common.subject.modelUsage':'статистику по моделям',
 'common.subject.tokenAudit':'разбор токенов','common.subject.optimize':'рекомендации по экономии',
 'common.asOf':'на {time}','common.asOfDate':'на {date}, {time}',
 'overview.chart.modelLed':'Основная модель: {name}','overview.chart.noModel':'нет данных о модели',
 'overview.models.cacheReadTooltip':'Входные токены, повторно использованные из кэша сервиса.',
 'overview.models.periodTitle':'Модели за период',
 'overview.coach.pacingLead':'Расходы ',
 'overview.coach.pacingClause':'на {percent}% {direction}, чем за предыдущие 7 дней',
 'overview.coach.higher':'выше','overview.coach.lower':'ниже',
 'overview.coach.alsoDriverSuffix':' — основная статья расходов',
 'overview.coach.driverSuffixRange':' — самая затратная модель за этот период',
 'overview.coach.noDriverRange':'Нет модели с явно преобладающей долей расходов',
 'overview.coach.noBaseline':'Пока нет данных за предыдущую неделю',
 'overview.coach.recoverableSuffix':' — возможная экономия.',
 'overview.coach.reviewCta':'Разобрать →',
 'overview.snapshot.earlier':'ранее','overview.snapshot.at':'в {time}',
 'overview.snapshot.dateAt':'{date} в {time}','overview.snapshot.exact':'точные данные: {label}',
 'overview.snapshot.cachedAria':'Последняя сохранённая статистика',
 'overview.snapshot.sessionsUpdating':'обновляем сессии','overview.snapshot.scanningSessions':'Читаем сессии…',
 'overview.snapshot.updatingDrillDowns':'Обновляем детализацию…',
 'overview.workflow.pricedChip':'{percent}% с известной стоимостью',
 'overview.workflow.correctionRateLabel':'Доля запросов с поправками',
 'overview.workflow.timeToFirstEditLabel':'До первой правки','overview.workflow.median':'медиана',
 'overview.workflow.topRework':'Чаще всего переделывали: ',
 'overview.workflow.defaultCaption':'Поправки к запросам, время до первой правки и повторные правки файлов.',
 'overview.workflow.correctionNote':'Поправки понадобились в {percent}% запросов ({times}). Укажите требования сразу, чтобы сократить число уточнений.',
 'overview.workflow.reworkNote':'Файл {path} правили повторно в нескольких сессиях ({sessions}; {edits}). Отдельный проход по нему может сэкономить время и токены.',
 'overview.workflow.ttfeNote':'Медианное время до первой правки — {duration}. Укажите нужный файл, чтобы агент меньше времени тратил на поиск.',
 'overview.signals.wins':'Что хорошо','overview.signals.improvements':'Где сэкономить',
 'overview.signals.risks':'Риски','overview.signals.aria':'Советы по расходам',
 'overview.signals.win.cacheHit':'{percent}% попаданий в кэш. Большинство запросов используют кэш.',
 'overview.signals.win.oneShot':'{percent}% правок с первой попытки',
 'overview.signals.win.spendDown':'Расходы на {percent}% ниже, чем за предыдущие 7 дней',
 'overview.signals.win.streak':'Дней подряд с активностью: {count}',
 'overview.signals.win.localSavings':'Экономия на локальных моделях: {amount}',
 'overview.signals.improve.lowCacheHit':'Только {percent}% попаданий в кэш. Часто оплачивается полный запрос.',
 'overview.signals.improve.lowOneShot':'Только {percent}% правок с первой попытки. Много повторов.',
 'overview.signals.improve.retryTax':'На повторы ушло {percent}% расходов',
 'overview.signals.risk.spikeToday':'Расходы сегодня в {ratio} раза выше обычного уровня ({weekday})',
 'overview.signals.risk.spendUp':'Расходы на {percent}% выше, чем за предыдущие 7 дней',
 'overview.signals.risk.pace':'Прогноз на месяц: {amount}, на {percent}% выше прошлого',
 'overview.outcome.yieldChip':'Результативность',
 'overview.outcome.yieldUnavailable':'Нет данных о результативности за этот период.',
 'overview.outcome.correlating':'Сопоставляем сессии с Git…',
 'overview.outcome.noOutcomes':'За этот период нет результатов, связанных с Git.',
 'overview.outcome.costPerCommit':'$ за коммит','overview.outcome.costPerProductiveSession':'$ за результативную сессию',
 'overview.outcome.productive':'с результатом','overview.outcome.reverted':'с откатом',
 'overview.outcome.abandoned':'без результата',
 'overview.outcome.caption':'По данным Git. Расходы на отменённые и незавершённые правки не дали результата.',
 'overview.activities.title':'Основные задачи','overview.activities.oneShotSuffix':'с первой попытки',
 'overview.activities.noActivity':'За этот период активности не было.',
 'overview.common.sortedByCost':'По стоимости','overview.common.na':'нет данных',
 'overview.routing.label':'Если сменить модель','overview.routing.prefix':'Переход на ',
 'overview.routing.middle':' мог бы сэкономить около ','overview.routing.suffix':' за этот период.',
 'plans.quota.panelTitle':'Текущие лимиты','plans.quota.unavailable':'Нет данных о текущих лимитах.',
 'plans.quota.loading':'Проверяем лимиты…','plans.quota.rateLimited':'{owner} ограничил частоту запросов. Повторим через несколько минут.',
 'plans.quota.used':'Использовано {percent}%','plans.quota.usedWithReset':'Использовано {percent}% · сброс {reset}',
 'plans.reset.now':'сейчас','plans.reset.daysHours':'через {days} дн. {hours} ч',
 'plans.reset.days':'через {days} дн.','plans.reset.hoursMinutes':'через {hours} ч {minutes} мин',
 'plans.reset.hours':'через {hours} ч','plans.reset.minutes':'через {minutes} мин',
 'settings.pricing.inputAriaLabel':'Цена входных токенов','settings.pricing.outputAriaLabel':'Цена выходных токенов',
 'settings.pricing.cacheReadAriaLabel':'Цена чтения кэша',
 'settings.pricing.ratesRequired':'Укажите цены входных и выходных токенов.',
 'settings.pricing.hint':'Цены в USD за миллион токенов. Входные и выходные токены обязательны, чтение и запись кэша — нет. Для известной модели цена заменится, неизвестная будет добавлена.',
 'sessions.why.part.output':'выходные токены: {amount} ({tokens} токенов)',
 'sessions.why.part.cacheWrite':'запись в кэш: {amount} ({tokens} токенов)',
 'sessions.why.part.input':'вход без кэша: {amount} ({tokens} токенов)',
 'sessions.why.f.failed.commandExit':'Команда {what} завершилась с кодом {code}',
 'sessions.why.f.failed.also':'Также в выводе: {lines}',
 'sessions.why.f.carry.lever':'Каждый следующий вызов снова читает весь контекст. Сузьте чтение или ограничьте объём вывода, чтобы не раздувать контекст.',
 'sessions.why.f.slowCall.line':'От запроса до последней части ответа получено {tokens} выходных токенов.',
 'sessions.why.rules.reread':'Повторное чтение: чтение кэша составляет не менее {share}% сессии за {calls} вызовов или больше.',
 'sessions.why.rules.parts':'Итог складывается из входных токенов без кэша, выходных токенов, чтения и записи кэша и веб-поиска. Запись в часовой кэш тарифицируется отдельно.',
 'sessions.why.rules.carry':'Оценка для результата инструмента или вставки размером от {tokens} тыс. токенов (символы ÷ 4). Запись в кэш при следующем вызове, затем чтение при каждом вызове до следующего сжатия контекста.',
 'sessions.why.rules.reconcile':'Итоги считаются тем же способом, что и в списке сессий, по всем вызовам в журнале. Ответы помощников, уведомления и вывод команд относятся к запросу, при котором они получены.',
 'sessions.why.chart.title':'Расходы по запросам',
 'sessions.why.agents.legend.out':'Вывод',
 'sessions.why.agents.saved':'Чтение из кэша сэкономило около {amount} по сравнению с отправкой тех же токенов без кэша.',
 'sessions.why.step.output':'Вывод: первая и последняя строки','sessions.why.step.noOutput':'(нет вывода)',
 'sessions.why.step.input':'Входные данные','sessions.why.step.exit':'Код завершения: {code}',
 'models.audit.unloggedNote':'Claude Code выставляет счёт за некоторые вызовы, которые не попадают в журнал. Это, например, вызовы советников и ответы субагентов с неполной статистикой. Поэтому оценка CodeBurn может быть ниже.',
 'compare.cohort.band.contextProxy':'Оценка контекста: вход + кэш',
 'compare.cohort.sample.tokensTooltip':'Входные токены, выходные токены и оценка контекста',
 'compare.cohort.volume.contextProxyTooltip':'Входные токены плюс прочитанные из кэша. Это оценка, а не измеренный размер окна контекста.',
 'compare.periodCompare.normalized.costPer100Calls':'Стоимость 100 вызовов',
 'compare.periodCompare.summary.costPer100Calls':'Стоимость 100 вызовов',
 'compare.periodCompare.view.per100Calls':'На 100 вызовов',
 'shared.branch.tokens.in':'вход','shared.branch.tokens.out':'вывод',
 'shared.branch.tokens.reasoning':'рассуждение','shared.branch.tokens.cacheRead':'из кэша',
 'shared.branch.tokens.cacheWrite':'в кэш',
}

def polish(en, ru):
    import re
    # Match the English source, not imperfect Russian machine output.
    for key, text in en.items():
        term = TERM.get(text.strip().casefold())
        if term:
            if text[:1].islower():
                term = term[:1].lower() + term[1:]
            ru[key] = re.match(r'^\s*', text)[0] + term + re.search(r'\s*$', text)[0]
    ru.update(OVERRIDES)

CSS = """
/* Preserve source-language layout; Russian labels may need another line. */
html[lang=ru] .ov-coach-tx { min-width:0; overflow-wrap:anywhere }
html[lang=ru] .ov-coach-cta { flex:none; }
html[lang=ru] .ov-coach-age { display:inline-block; white-space:nowrap; }
html[lang=ru] .ov-signal { flex-wrap:wrap; column-gap:6px; row-gap:1px }
html[lang=ru] .ov-signal>span:first-child { flex:1 0 100%; white-space:normal; overflow:visible; overflow-wrap:anywhere }
html[lang=ru] .ov-signal-age { white-space:nowrap }
html[lang=ru] .chart-tip { max-width:min(360px, calc(100vw - 16px)); white-space:normal }
html[lang=ru] .chart-tip-row span { min-width:0; overflow-wrap:anywhere }
html[lang=ru] .chart-tip-row b { flex:none; white-space:nowrap }
html[lang=ru] .ov-models th { white-space:normal; line-height:1.15; padding-top:4px; padding-bottom:4px }
"""

OVERRIDES.update({
 'common.session.atLeastOne':'Не менее 1 сессии','common.session.atLeastN':'Сессий: не менее {count}',
 'common.session.one':'1 сессия','common.session.n':'Сессий: {count}',
 'common.session.unavailable':'Нет данных о числе сессий',
 'shared.heatmap.activeDayCount.one':'Дней с активностью: {count}',
 'shared.heatmap.activeDayCount.other':'Дней с активностью: {count}',
 'common.count.correction.one':'Поправок: {count}','common.count.correction.other':'Поправок: {count}',
 'sessions.why.rules.alt':'Пересчёт по тарифу более дешёвой модели, с теми же вызовами и токенами (Fable → Opus 5.5, любая Opus, включая 4.x → Sonnet 5, Sonnet → Haiku 4.5). Это не прогноз расхода токенов на другой модели.',
 'sessions.why.f.carry.line.other':'Запись в кэш ({write}) и чтение из кэша ({read}) при каждом из {later} следующих вызовов. Примерно {amount}.',
 'sessions.why.step.helperFacts.other':'{type} · {models} · вызовов: {calls} · {amount}',
 'compare.periodCompare.coverage.shareKnownPrice':'Доля вызовов с известной стоимостью. A: {a}, B: {b}.',
 'compare.periodCompare.movers.per100CallsUnit':' · на 100 вызовов',
 'compare.periodCompare.movers.per100Caption':'Стоимость на 100 вызовов API в каждом периоде. Это сравнение эффективности, а не объёма. Если вызовов нет, вместо значения показано тире.',
 'compare.periodCompare.second.cheaperCalls':'Вызовы подешевели',
 'compare.periodCompare.second.moreExpensiveCalls':'Вызовы подорожали',
 'compare.periodCompare.second.farClause':'Сессии: {sessions}. Вызовы: {calls}. Стоимость вызова {direction} {softener} {percent}.',
 'settings.privacy.telemetry.detail':'Отправляет названия используемых моделей, инструментов, навыков и серверов MCP, частоту их использования, сведения о производительности и ошибках. Запросы, код, названия проектов и имена файлов не отправляются.',
 'onboarding.consent.body':'Можно отправлять анонимную статистику: модели и сервисы, успешность задач, производительность и ошибки. Ежедневный отчёт включает названия используемых моделей, инструментов, навыков и серверов MCP и частоту их использования. Запросы, код, названия проектов и имена файлов не отправляются.',
})

FINDING_TITLES = {
 'Shrink bash output limit':'Ограничить объём вывода Bash',
 'Auto-compact window blocks idle compaction':'Автосжатие в простое заблокировано',
 'Your CLAUDE.md is too long':'Файл CLAUDE.md слишком длинный',
 'Claude edits more than it reads':'Claude чаще правит, чем читает',
 'Session warmup is unusually large':'Слишком большой контекст при запуске сессии',
}

OVERRIDES.update({
 'shell.nav.compare':'Сравнение','plans.title':'Подписки','plans.addPlan':'Добавить подписку…',
 'plans.quota.status.connected':'подключено','plans.quota.status.disconnected':'не подключено',
 'plans.quota.status.notChecked':'не проверено','plans.quota.status.loading':'проверяем',
 'plans.quota.status.stale':'данные устарели','plans.quota.status.waiting':'ожидание',
 'plans.quota.status.error':'ошибка','plans.quota.status.locked':'нет доступа',
 'sessions.sort.recent':'По дате','models.lens.byModel':'По модели','models.lens.byTask':'По задаче',
 'models.headers.saved':'Экономия',
 'spend.optimize.tabTitle.waste':'Лишние расходы','spend.optimize.tabTitle.reverts':'Откаты',
 'spend.optimize.tabTitle.abandoned':'Незавершённое','spend.optimize.tabTitle.fixes':'Исправления',
 'spend.optimize.tabOption.waste':'Лишнее: {amount}','spend.optimize.tabOption.reverts':'Откаты: {amount}',
 'spend.optimize.tabOption.abandoned':'Незавершённое: {amount}','spend.optimize.tabOption.fixes':'Исправления: {count}',
 'spend.optimize.waste.summary':'{count} · экономия до {savings} · эффективность {health}/100',
 'spend.optimize.class.fix':'Можно исправить сразу','spend.optimize.class.nudge':'Что изменить в работе',
 'spend.optimize.class.keep':'Для сведения','spend.optimize.finding.tokensBasis':'{tokens} токенов · {basis}',
 'spend.optimize.findingDetailsAria':'Подробности: {title}',
 'spend.optimize.copy.label':'Копировать','spend.optimize.copy.done':'Скопировано',
 'spend.optimize.loading.scanning':'Ищем возможности сэкономить…',
 'spend.optimize.waste.scanning':'Ищем возможности сэкономить…',
 'spend.optimize.waste.empty':'За этот период лишних расходов не найдено.',
})

CSS += """
html[lang=ru] .ov-stat-pill { column-gap:4px }
html[lang=ru] .ov-signal-age { margin-inline-end:2px }
html[lang=ru] .quota-window-labels { flex-wrap:wrap; column-gap:6px; row-gap:2px }
html[lang=ru] .opt-finding-titlewrap, html[lang=ru] .opt-finding-title { min-width:0; overflow-wrap:anywhere; white-space:normal }
"""

OVERRIDES.update({
 'common.count.finding.one':'Рекомендаций: {count}','common.count.finding.other':'Рекомендаций: {count}',
 'overview.chart.avgPerDay':'Среднее за день','overview.day.vsYesterday':'Ко вчера',
 'overview.day.vsPreviousDay':'К пред. дню','common.count.turn.one':'Ходов: {count}',
 'common.count.turn.other':'Ходов: {count}',
 'spend.optimize.class.summary':'{header} · токенов: {tokens} · {savings} · {findings}',
})

CSS += """
html[lang=ru] .ov-dashboard { grid-template-columns:minmax(0,1fr) }
@media (max-width:1080px) {
  html[lang=ru] .bar { flex-wrap:wrap; gap:4px 7px; }
  html[lang=ru] .bar .t { white-space:normal; overflow-wrap:anywhere; }
  html[lang=ru] .bar .seg { flex:0 1 auto; min-width:0; flex-wrap:wrap }
  html[lang=ru] .cb-ru-opt-panel .phead { flex-wrap:wrap; padding-block:8px }
  html[lang=ru] .cb-ru-opt-panel .phead .r { flex:1 1 100%; margin-inline-start:0; min-width:0 }
  html[lang=ru] .cb-ru-opt-panel .phead .seg { max-width:100%; flex-wrap:wrap }
}
"""

OVERRIDES.update({
 'shared.weekday.sun':'Вс','shared.weekday.mon':'Пн','shared.weekday.tue':'Вт',
 'shared.weekday.wed':'Ср','shared.weekday.thu':'Чт','shared.weekday.fri':'Пт','shared.weekday.sat':'Сб',
 'overview.chartWidget.noSpendYet':'Расходов пока нет.',
})
