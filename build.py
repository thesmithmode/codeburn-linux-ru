"""Build the RU archive from a verified upstream installation."""
import argparse
import hashlib
import json
import re
import struct
from pathlib import Path
from polish import polish, CSS, FINDING_TITLES

ROOT = Path(__file__).resolve().parent
EXPECTED = "66c2806e149df616923e620b81f357ddf38fe8d6d33fee29aa68f7833a454f47"
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--source", type=Path, default=Path("/opt/CodeBurn/resources/app.asar"))
mode = parser.add_mutually_exclusive_group(required=True)
mode.add_argument("--output", type=Path)
mode.add_argument("--catalog", action="store_true", help="print the effective Russian catalog")
args = parser.parse_args()
en=json.loads((ROOT / 'en.json').read_text())
ru=json.loads((ROOT / 'ru.json').read_text())
ru.update({
 'shell.nav.overview':'Обзор','shell.nav.sessions':'Сессии','shell.nav.pullRequests':'Пул-реквесты',
 'shell.nav.spend':'Расходы','shell.nav.optimize':'Оптимизация','shell.nav.models':'Модели',
 'shell.nav.compare':'Сравнение','shell.nav.periods':'Сравнение периодов','shell.nav.plans':'Подписки',
 'shell.nav.settings':'Настройки','shell.nav.plugins':'Плагины','shell.navGroup.usage':'Использование',
 'shell.navGroup.insight':'Аналитика','shell.navGroup.account':'Аккаунт','shell.sidebar.about':'О программе',
 'shell.period.today':'Сегодня','shell.period.week':'7 дней','shell.period.30days':'30 дней',
 'shell.period.month':'Месяц','shell.period.all':'6 мес.','shell.period.lifetime':'За всё время',
 'shell.provider.all':'Все сервисы','shell.project.all':'Все проекты','shell.action.refresh':'Обновить',
 'common.period.today':'Сегодня','common.period.week':'Последние 7 дней','common.period.month':'Этот месяц',
 'common.period.30days':'Последние 30 дней','common.period.all':'Последние 6 месяцев','common.period.lifetime':'За всё время',
 'settings.language.system':'Как в системе','settings.language.label':'Язык',
 'settings.language.hint':'Язык интерфейса CodeBurn.','settings.theme.label':'Тема',
 'settings.theme.option.system':'Как в системе','settings.theme.option.light':'Светлая','settings.theme.option.dark':'Тёмная',
 'overview.efficiency.label':'Эффективность','overview.efficiency.oneShotLabel':'С первой попытки',
 'overview.efficiency.cacheHitLabel':'Попадания в кэш','overview.efficiency.retryTaxLabel':'Цена повторных попыток',
 'overview.workflow.title':'Рабочий процесс','overview.outcome.title':'Стоимость результата',
 'overview.hero.sevenDayAvg':'В среднем за 7 дней','overview.hero.savedByFixes':'Экономия после исправлений',
})
ru.update({
 'common.count.call.one':'Вызовов: {count}', 'common.count.call.other':'Вызовов: {count}',
 'common.count.session.one':'Сессий: {count}', 'common.count.session.other':'Сессий: {count}',
 'overview.hero.streakSuffix':' дн. подряд',
 'overview.stats.monthToDate':'С начала месяца','overview.stats.projectedMonth':'Прогноз на месяц',
 'overview.stats.est':'оценка','overview.stats.toGo':'до конца месяца',
 'overview.stats.noMonthPaceYet':'Пока нет данных за {month}','overview.stats.vsMonthPace':'к темпу за {month}',
 'overview.chart.avgPerWeek':'В среднем за неделю','overview.chart.avgPerDay':'В среднем за день',
 'overview.chartWidget.dailySpend':'Расходы по дням','overview.day.vsYesterday':'по сравнению со вчера',
 'shell.hint.navigate':'Навигация','shell.refreshedAt.justNow':'Только что обновлено',
 'shell.refreshedAt.refreshing':'Обновление…','shell.refreshedAt.notYet':'Ещё не обновлялось',
 'shell.refreshedAt.seconds':'Обновлено {count} с назад','shell.refreshedAt.minutes':'Обновлено {count} мин назад',
 'shell.refreshedAt.hours':'Обновлено {count} ч назад','shell.refreshedAt.days':'Обновлено {count} дн. назад',
})

ru.update({
 'settings.rail.general':'Основные','settings.general.heading':'Основные','settings.rail.aliases':'Псевдонимы моделей',
 'settings.rail.pricing':'Тарифы моделей','settings.rail.plans':'Подписки','settings.rail.devices':'Устройства',
 'settings.rail.export':'Экспорт','settings.rail.privacy':'Конфиденциальность и данные','settings.rail.providers':'Сервисы',
 'settings.general.subtitle':'Внешний вид и параметры отображения приложения.',
 'settings.theme.hint':'Использовать системную тему или выбрать свою.',
 'settings.currency.reset':'Вернуть USD','settings.period.label':'Период по умолчанию',
 'settings.scope.label':'Источники данных','settings.scope.option.local':'Это устройство',
 'settings.scope.option.combined':'Все устройства',
 'settings.scope.hintDefault':'Можно смотреть данные только с этого устройства или со всех подключённых устройств.',
 'settings.refresh.label':'Интервал обновления',
 'settings.refresh.hint':'Данные обновляются автоматически. Чтобы обновить их сразу, нажмите {key}.',
 'settings.budget.option.off':'Выключен','settings.budget.hint':'Предупреждения при достижении 80% и 100% бюджета.',
 'settings.hint.navigate':'Навигация','settings.hint.refresh':'Обновить',
 'settings.hint.pairing':'Подключение устройств по взаимному TLS с подтверждением, без PIN-кода',
})

polish(en, ru)
assert ru.keys()==en.keys(), sorted(ru.keys()-en.keys())
tok=lambda s:sorted(re.findall(r'\{\w+\}',s))
assert all(tok(ru[k])==tok(v) for k,v in en.items())

if args.catalog:
 print(json.dumps(ru,ensure_ascii=False,indent=2))
 raise SystemExit(0)

src = args.source
if hashlib.sha256(src.read_bytes()).hexdigest() != EXPECTED:
    raise SystemExit("Неподдерживаемый app.asar. Нужен оригинальный CodeBurn Desktop 0.9.28, Linux amd64 (.deb).")
with src.open("rb") as f:
    _, header_size, _, json_size = struct.unpack("<4I", f.read(16))
    archive = json.loads(f.read(json_size))
    assets = archive["files"]["dist"]["files"]["renderer"]["files"]["assets"]["files"]
    renderer = next(v for k,v in assets.items() if k.startswith("index-") and k.endswith(".js"))
    f.seek(8 + header_size + int(renderer["offset"]))
    bundle = f.read(renderer["size"]).decode()

s=bundle
def replace(a,b):
 global s
 assert s.count(a)==1,a
 s=s.replace(a,b)
replace('kS=["en","fr","ja","ko","zh-CN","zh-TW"],SS={en:wx,fr:bS,ja:wS,ko:xS,"zh-CN":jS,"zh-TW":CS}', 'kS=["en","fr","ja","ko","zh-CN","zh-TW","ru"],SS={en:wx,fr:bS,ja:wS,ko:xS,"zh-CN":jS,"zh-TW":CS,ru:'+json.dumps(ru,ensure_ascii=False,separators=(',',':'))+'}')
replace('return a?a==="en"','return a?a==="ru"||a.startsWith("ru_")?"ru":a==="en"')
replace('function m6({children:t}){const[a,i]=N.useState("system")','function m6({children:t}){const[a,i]=N.useState("ru")')
replace('{value:"fr",label:"Français"}','{value:"ru",label:"Русский"},{value:"fr",label:"Français"}')
replace('text:_.title,trailing:K(_.savingsUSD)','text:cbRuFindingTitle(_.title),trailing:K(_.savingsUSD)')
replace('className:"opt-finding-title",children:f.title','className:"opt-finding-title",children:cbRuFindingTitle(f.title)')
replace('className:"opt-finding-title",children:i.title','className:"opt-finding-title",children:cbRuFindingTitle(i.title)')
replace('className:"opt-explanation",children:f.explanation','className:"opt-explanation",children:cbRuExplanation(f.explanation)')
replace('children:f.fix.label','children:cbRuFixLabel(f.fix.label)')
replace('return t.type==="file-content"?t.content:t.text}', 'return t.type==="file-content"?t.content:cbRuFixText(t)}')
replace('u("spend.optimize.findingDetailsAria",{title:f.title})','u("spend.optimize.findingDetailsAria",{title:cbRuFindingTitle(f.title)})')
replace('tokens:Ce(f.tokensSaved),basis:f.basis','tokens:Ce(f.tokensSaved),basis:cbRuReportLabel(f.basis)')
replace('className:"quota-window-labels",children:[n.jsx("span",{children:t.label})','className:"quota-window-labels",children:[n.jsx("span",{children:cbRuReportLabel(t.label)})')
replace('n.jsx(Ye,{title:qR(w,','n.jsx(Ye,{className:"cb-ru-opt-panel",title:qR(w,')
replace('N2(D,".col",[i]);const L=C=>','N2(D,".col",[i]);N.useEffect(()=>{const clear=()=>M(null);window.addEventListener("scroll",clear,true);return()=>window.removeEventListener("scroll",clear,true)},[]);const L=C=>')
assert s.count('b.current.label')==2
s=s.replace('b.current.label','cbRuPeriod(b.current.label)')
# These formatters return UI strings only. Keep upstream rounding and other locales.
for name in ("Vf", "yt", "A1"):
    replace(f"function {name}(t){{", f"function {name}(t){{return cbRuDuration(cbOrig{name}(t))}}function cbOrig{name}(t){{")
helpers=(ROOT / 'display-ru.js').read_text().replace('__CB_RU_FINDINGS__',json.dumps(FINDING_TITLES,ensure_ascii=False))
patch=(helpers+'\n'+s).encode()

with src.open('rb') as f:
 _,size,_,j=struct.unpack('<4I',f.read(16))
 d=json.loads(f.read(j))
 payload=8+size
 a=d['files']['dist']['files']['renderer']['files']['assets']['files']
 key=next(k for k in a if k.startswith('index-') and k.endswith('.js'))
 target=a[key]
 bridge=d['files']['dist']['files']['electron']['files']['bridge-handlers.js']
 f.seek(payload+int(bridge['offset']))
 original=f.read(bridge['size'])
 before=b"new Set(['en', 'fr', 'ja', 'ko', 'zh-CN', 'zh-TW'])"
 assert original.count(before)==1
 newbridge=original.replace(before,b"new Set(['en', 'fr', 'ja', 'ko', 'zh-CN', 'zh-TW', 'ru'])")
 main=d['files']['dist']['files']['electron']['files']['main.js']
 f.seek(payload+int(main['offset']))
 original_main=f.read(main['size']).decode()
 lo=original_main.index('function createApplicationMenuTemplate')
 hi=original_main.index('function installApplicationMenu',lo)
 part=original_main[lo:hi]
 for k,v in {'File':'Файл','Edit':'Правка','View':'Вид','Window':'Окно'}.items():
  part=part.replace("label: '"+k+"'", "label: '"+v+"'")
 for k,v in {'quit':'Выйти','undo':'Отменить','redo':'Повторить','cut':'Вырезать','copy':'Копировать','paste':'Вставить','pasteAndMatchStyle':'Вставить без форматирования','delete':'Удалить','selectAll':'Выделить всё','resetZoom':'Сбросить масштаб','zoomIn':'Увеличить','zoomOut':'Уменьшить','togglefullscreen':'На весь экран','minimize':'Свернуть','close':'Закрыть'}.items():
  part=part.replace("role: '"+k+"'", "role: '"+k+"', label: '"+v+"'")
 newmain=(original_main[:lo]+part+original_main[hi:]).encode()
 css=next(v for k,v in a.items() if k.startswith('index-') and k.endswith('.css'))
 f.seek(payload+int(css['offset']))
 newcss=f.read(css['size'])+CSS.encode()
 changes={int(target['offset']):patch,int(bridge['offset']):newbridge,int(main['offset']):newmain,int(css['offset']):newcss}
 entries=[]
 def walk(obj):
  for e in obj.get('files',{}).values():
   if 'files' in e: walk(e)
   elif 'offset' in e: entries.append(e)
 walk(d)
 net=0
 edits=[]
 for e in sorted(entries,key=lambda x:int(x['offset'])):
  offset,old_size=int(e['offset']),e['size']
  e['offset']=str(offset+net)
  if offset not in changes:continue
  content=changes[offset]
  e['size']=len(content)
  if 'integrity' in e:
   i=e['integrity']; bs=i['blockSize']
   i['hash']=hashlib.sha256(content).hexdigest()
   i['blocks']=[hashlib.sha256(content[p:p+bs]).hexdigest() for p in range(0,len(content),bs)]
  edits.append((offset,old_size,content))
  net+=len(content)-old_size
 enc=json.dumps(d,ensure_ascii=False,separators=(',',':')).encode()
 encpad=enc+b'\0'*((-len(enc))%4)
 with args.output.open('xb') as out:
  out.write(struct.pack('<4I',4,len(encpad)+8,len(encpad)+4,len(enc)))
  out.write(encpad)
  cursor=0
  for offset,old_size,content in edits:
   f.seek(payload+cursor)
   out.write(f.read(offset-cursor))
   out.write(content)
   cursor=offset+old_size
  f.seek(payload+cursor)
  out.write(f.read())
print('Translated catalog entries:',len(ru),'Distinct from English:',sum(ru[k]!=v for k,v in en.items()))
