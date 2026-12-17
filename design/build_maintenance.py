from pathlib import Path
from html import escape
import json,subprocess,sys
D=Path(__file__).parent
slug=['Register','Dashboard','Requests','AssetRegistry','AssetDetail','WorkOrders','WorkOrderDetail','Planner','Preferences']
title=['Доступ к смене','Сводка смены','Заявки','Реестр оборудования','Вентустановка ВУ-12','Наряды','Наряд № 117','Плановое ТО','Настройки']
nav=[('Сводка',2,'grid'),('Заявки',3,'inbox'),('Оборудование',4,'box'),('Наряды',6,'list'),('Плановое ТО',8,'calendar'),('Настройки',9,'settings')]
desc=['','Понедельник, 21 сентября · 08:40 · учебные данные','Входящие сигналы эксплуатации и ответственные','Паспорта, расположение и текущая доступность','Корпус Б, кровля · инженерные системы','Назначение работ, сроки и состояние выполнения','Замена фильтра и контрольный пуск · ВУ-12','Горизонт 7 дней · регламентные работы кампуса','Личный профиль, вид интерфейса и уведомления']
icons=dict(grid='M3 3H10V10H3z M14 3H21V10H14z M3 14H10V21H3z M14 14H21V21H14z',inbox='M3 8L6 4H18L21 8V20H3z M3 12H8L10 15H14L16 12H21',box='M12 2L22 7V17L12 22L2 17V7z M2 7L12 12L22 7M12 12V22',list='M6 4H20V21H6z M3 8H8M3 13H8M3 17H8M10 8H16M10 12H16M10 16H16',calendar='M3 5H21V21H3z M8 3V8M16 3V8M3 10H21M8 14H10M14 14H17',settings='M4 5H20M4 12H20M4 19H20M8 3V7M15 10V14M10 17V21',arrow='M3 12H20M14 6L20 12L14 18',bolt='M12 2L4 13H11L10 22L20 10H13z',sun='M12 1V4M12 20V23M1 12H4M20 12H23M4 4L6 6M18 18L20 20M4 20L6 18M18 6L20 4 M17 12A5 5 0 1 1 7 12A5 5 0 1 1 17 12',check='M4 12L9 17L20 5',flag='M5 22V3H20L16 8L20 13H5')
colors=[
dict(bg='#f2f5f4',p='#ffffff',ink='#18282a',sub='#486063',dim='#56696b',line='#d6e0df',field='#e7efec',rail='#13292a',railsub='#9cbbba',nav='#d4e5e3',active='#244746',a='#006e62',btn='#006e62',on='#ffffff',amber='#8c4300',amberbg='#f8edd9',greenbg='#d7eee6',red='#923728',redbg='#f8e6e3'),
dict(bg='#10191a',p='#192627',ink='#eff7f5',sub='#c2d5d3',dim='#a1b6b5',line='#344b4c',field='#243636',rail='#102020',railsub='#9cbbba',nav='#d4e5e3',active='#244746',a='#7ee2c9',btn='#78deca',on='#0d2b24',amber='#ffc888',amberbg='#463522',greenbg='#27443a',red='#ffb0a1',redbg='#442d2b')]
actions=[[] for _ in slug]
class C:
 def __init__(s,p,mode='full'):s.p=p;s.a=[];s.mode=mode
 def add(s,v):s.a.append(v)
 def r(s,x,y,w,h,fill=None,rad=0,st=None):s.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rad}" fill="{fill or s.p["p"]}"'+(f' stroke="{st}"' if st else '')+'/>')
 def t(s,x,y,v,z=14,col=None,b=400,mono=False):
  if s.mode=='lo' and z<=21:
   q=min(300,len(str(v))*z*.42);s.r(x,y-z*.65,q,max(4,z*.48),s.p['line'],3);return
  s.add(f'<text x="{x}" y="{y}" font-family="DejaVu Sans'+(' Mono' if mono else '')+f'" font-size="{z}" fill="{col or s.p["ink"]}" font-weight="{b}">{escape(str(v))}</text>')
 def icon(s,k,x,y,col=None):s.add(f'<g transform="translate({x} {y})"><path d="{icons[k]}" fill="none" stroke="{col or s.p["sub"]}" stroke-width="1.65" stroke-linecap="round" stroke-linejoin="round"/></g>')
 def line(s,x,y,x2,y2,c=None):s.add(f'<path d="M{x} {y}L{x2} {y2}" fill="none" stroke="{c or s.p["line"]}"/>')
 def panel(s,x,y,w,h):s.r(x,y,w,h,rad=12,st=s.p['line'])
 def btn(s,x,y,w,label,white=False,to=None,i=None):
  s.r(x,y,w,42,s.p['p'] if white else s.p['btn'],7,s.p['line'] if white else None);s.t(x+13,y+27,label,13,s.p['ink'] if white else s.p['on'],700)
  if to and i and s.mode=='full':
   v=dict(x=x,y=y,w=w,h=42,target=f'S{to:02}',name=label,action='NODE')
   if v not in actions[i-1]:actions[i-1].append(v)
 def badge(s,x,y,txt,k='green'):
  q=s.p; w=max(65,len(txt)*7+19);c,b={'green':('a','greenbg'),'amber':('amber','amberbg'),'red':('red','redbg'),'neutral':('sub','field')}[k];s.r(x,y,w,24,q[b],12);s.t(x+9,y+16,txt,11,q[c],700)
 def art(s,x,y,w,h,col):
  s.r(x,y,w,h,col,12)
  for i in range(1,8):s.line(x+i*w/8,y+12,x+i*w/8,y+h-12,'#325a53')
  for i in range(1,6):s.line(x+10,y+i*h/6,x+w-10,y+i*h/6,'#325a53')
  s.add(f'<path d="M{x+w*.13} {y+h*.69}H{x+w*.34}V{y+h*.31}H{x+w*.66}V{y+h*.62}H{x+w*.87}" fill="none" stroke="#74e1c4" stroke-width="4"/>')
  for X,Y in [(.13,.69),(.34,.31),(.66,.62),(.87,.62)]:s.add(f'<circle cx="{x+w*X}" cy="{y+h*Y}" r="6" fill="#eac478"/>')
 def save(s,p,name):
  p.parent.mkdir(parents=True,exist_ok=True)
  p.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="1440" height="900" viewBox="0 0 1440 900"><title>{escape(name)}</title>'+''.join(s.a)+'</svg>',encoding='utf-8')
def navrow(s,i):
 p=s.p;s.r(0,0,220,900,p['rail']);s.r(0,0,220,7,'#77dfc4')
 s.r(24,28,37,37,'#79e5c7',8);s.icon('bolt',31,35,'#193d35');s.t(71,53,'КОНТУР ТО',16,'#e9fff7',700)
 s.t(26,104,'УНИВЕРСИТЕТСКИЙ КАМПУС',10,p['railsub'],700,True)
 s.r(24,124,170,38,'#24413e',7);s.t(36,148,'Служба эксплуатации',12,'#e1f3eb',700)
 s.t(24,191,'УПРАВЛЕНИЕ',10,p['railsub'],700,True)
 for j,(n,d,k) in enumerate(nav):
  y=208+j*52;sel=d==i or (i,d) in [(5,4),(7,6)]
  if sel:s.r(18,y,184,42,p['active'],7);s.r(18,y+8,3,26,'#78e6c6',1)
  s.icon(k,32,y+9,'#94dccc' if sel else p['railsub']);s.t(67,y+26,n,13,'#e9fff7' if sel else p['nav'],700 if sel else 400)
 s.line(25,803,195,803,'#36534e');s.t(29,835,'УЧЕБНЫЙ СТЕНД',10,p['railsub'],700,True);s.t(29,860,'Кампус · 3 корпуса',12,p['nav'])
def frame(s,i):
 p=s.p;s.r(0,0,1440,900,p['bg'])
 if i>1:
  navrow(s,i);s.r(220,0,1220,66,p['p']);s.line(220,66,1440,66);s.t(250,42,'Эксплуатация кампуса  /  '+title[i-1],13,p['sub'])
  s.badge(1122,21,'Демо-смена','neutral');s.r(1327,15,46,38,p['field'],7);s.icon('sun',1338,22);s.r(1382,17,34,34,p['greenbg'],17);s.t(1392,39,'Т',12,p['a'],700)
  s.t(250,106,f'КОНТУР ТО  /  {i:02}',12,p['a'],700,True);s.t(250,152,title[i-1],36,p['ink'],700);s.t(251,182,desc[i-1],14,p['sub']);s.line(250,851,1410,851);s.t(250,879,'ДЕМОНСТРАЦИЯ · никаких изменений в реальных системах',11,p['dim'],600,True)
 else:
  s.r(0,0,757,900,'#132c2c');s.r(0,0,757,8,'#77dfc4');s.r(45,48,42,42,'#79e5c7',8);s.icon('bolt',54,57,'#193d35');s.t(104,76,'КОНТУР ТО',22,'#effef6',700);s.t(48,142,'ДИСПЕТЧЕРСКАЯ КАМПУСА / 01',12,'#9cc8be',700,True)
  s.t(45,240,'Всё оборудование',49,'#effef6',700);s.t(45,302,'в одном контуре.',49,'#effef6',700);s.t(48,352,'Заявки, плановые работы и история обслуживания',15,'#afd0c7')
  s.art(46,406,658,292,'#203c36');s.t(69,446,'КАРТА ИНЖЕНЕРНЫХ СИСТЕМ',12,'#b3dbcb',700,True);s.t(47,825,'УЧЕБНЫЙ ПРОТОТИП  ·  ТОИР',12,'#a4c6bc',700,True)
  s.panel(815,127,557,646);s.t(860,200,'Регистрация',35,p['ink'],700);s.t(861,235,'Условный доступ для сотрудников эксплуатации.',14,p['sub'])
  for j,(a,b) in enumerate([('Имя сотрудника','Демо-пользователь'),('Рабочая почта','demo@example.test'),('Подразделение','Служба эксплуатации')]):
   y=287+j*92;s.t(861,y,a,12,p['sub'],700);s.r(860,y+13,464,43,p['field'],7,p['line']);s.t(875,y+40,b,14,p['ink'])
  s.btn(860,596,464,'Создать профиль',to=2,i=1);s.btn(860,650,464,'Войти в демо',True,2,1);s.t(861,731,'Данные не отправляются и не сохраняются.',12,p['dim']);s.r(1327,15,46,38,p['field'],7);s.icon('sun',1338,22)
def table(s,x,y,w,heads,rows,widths):
 s.panel(x,y,w,66+len(rows)*62);s.r(x+1,y+1,w-2,50,s.p['field'],9)
 for j,(a,d) in enumerate(zip(heads,widths)):s.t(x+d,y+31,a,12,s.p['sub'],700)
 for i,row in enumerate(rows):
  cy=y+50+i*62;s.line(x+1,cy,x+w-1,cy)
  for j,(a,d) in enumerate(zip(row,widths)):
   if isinstance(a,tuple):s.badge(x+d,cy+18,*a)
   else:s.t(x+d,cy+36,a,13,s.p['ink'] if j<2 else s.p['sub'],700 if j<2 else 400)
def screen(s,i):
 p=s.p;frame(s,i)
 if i==1:return
 if i==2:
  for j,(n,v,h,c) in enumerate([('Активные заявки','08','2 требуют назначения','amber'),('В работе','05','1 наряд до 12:00','green'),('Плановое ТО','04','на эту неделю','neutral'),('Готовность парка','96%','72 из 75 единиц','green')]):
   x=250+j*293;s.panel(x,220,278,145);s.t(x+19,248,n,13,p['sub'],700);s.t(x+18,299,v,41,p['ink'],700);s.badge(x+18,320,h,c)
  s.panel(250,387,715,409);s.t(271,425,'Очередь внимания',21,p['ink'],700)
  for j,(a,b,k) in enumerate([('№ 042 · Шум вентилятора','ВУ-12 · Корпус Б','amber'),('№ 041 · Датчик температуры','ИТ-07 · Корпус В','neutral'),('№ 039 · Ревизия дверной автоматики','ДА-02 · Корпус А','neutral')]):
   y=456+j*76;s.r(271,y,672,58,p['field'],7);s.t(287,y+23,a,14,p['ink'],700);s.t(287,y+44,b,12,p['sub']);s.badge(800,y+17,'Приоритет' if j==0 else 'В очереди',k)
  s.btn(271,721,190,'Открыть заявки',to=3,i=2)
  s.panel(984,387,426,409);s.t(1005,425,'Готовность по зонам',21,p['ink'],700)
  for j,(n,v) in enumerate([('Корпус А',98),('Корпус Б',93),('Корпус В',97)]):
   y=475+j*57;s.t(1006,y,n,12,p['sub'],700);s.t(1344,y,str(v)+'%',12,p['a'],700);s.r(1006,y+14,360,7,p['field'],3);s.r(1006,y+14,360*v/100,7,p['a'],3)
  s.btn(1006,721,228,'Смотреть план ТО',True,8,2)
 elif i in [3,4,6]:
  pairs={3:('Очередь заявок',['№','Сигнал','Оборудование','Состояние'],[('042','Шум вентилятора','ВУ-12 · Корпус Б',('Приоритет','amber')),('041','Датчик температуры','ИТ-07 · Корпус В',('Новая','neutral')),('039','Ревизия автоматики','ДА-02 · Корпус А',('Принята','green')),('038','Осмотр фильтра','ВУ-08 · Корпус А',('Закрыта','neutral'))],'Открыть ВУ-12',5),4:('Оборудование кампуса',['Код','Тип','Расположение','Доступность'],[('ВУ-12','Вентустановка','Корпус Б · кровля',('Нужно ТО','amber')),('ВУ-08','Вентустановка','Корпус А · техэтаж',('В норме','green')),('ИТ-07','Датчик температуры','Корпус В · 217',('Диагностика','amber')),('ДА-02','Дверная автоматика','Корпус А · вход',('В норме','green'))],'Паспорт ВУ-12',5),6:('Очередь нарядов',['№','Работа','Ответственный','Состояние'],[('117','Замена фильтра ВУ-12','Дежурный механик',('В работе','green')),('116','Ревизия ВУ-08','Инженер смены',('Назначен','neutral')),('114','Проверка ИТ-07','Дежурный инженер',('Ожидает','amber')),('112','Осмотр ДА-02','Инженер смены',('Закрыт','neutral'))],'Открыть наряд № 117',7)}
  label,heads,rows,cta,dest=pairs[i];s.panel(250,218,1160,69);s.t(272,259,label,19,p['ink'],700);s.badge(1211,242,'Учебные записи','neutral')
  table(s,250,307,1160,heads,rows,[19,158,571,934])
  s.panel(250,641,1160,161);s.t(270,679,'Выбранная строка · '+str(rows[0][0]),17,p['ink'],700);s.t(270,706,'Демонстрационная карточка связана с рабочим маршрутом.',13,p['sub']);s.btn(270,737,226,cta,to=dest,i=i)
 elif i==5:
  s.panel(250,218,694,562);s.art(268,237,658,254,'#203c36');s.t(286,270,'ВУ-12 / СХЕМА УЗЛА',13,'#afdbcb',700,True)
  s.t(270,538,'Паспорт оборудования',20,p['ink'],700)
  for j,(a,b) in enumerate([('Локация','Корпус Б · кровля'),('Группа','Климат и вентиляция'),('Связь','Заявка 042'),('Следующее ТО','21.09 · 11:30')]):
   y=580+j*41;s.t(272,y,a,12,p['sub']);s.t(476,y,b,14,p['ink'],700);s.line(271,y+11,922,y+11)
  s.panel(963,218,447,562);s.t(984,260,'Связанные работы',20,p['ink'],700);s.badge(984,278,'Нужно ТО','amber');s.t(984,340,'Наряд № 117',18,p['ink'],700);s.t(984,373,'Замена фильтра и контрольный пуск',13,p['sub']);s.btn(984,412,230,'Открыть наряд № 117',to=7,i=i);s.btn(984,475,230,'Ко всем нарядам',True,6,i);s.t(984,565,'История последнего обслуживания',14,p['ink'],700);s.t(984,599,'14.08 · плановый осмотр · без замечаний',12,p['sub'])
 elif i==7:
  s.panel(250,218,732,578);s.t(270,259,'Контрольный лист',22,p['ink'],700);s.badge(270,277,'В работе')
  for j,(n,h) in enumerate([('Заявка подтверждена','№ 042 · Корпус Б'),('Оборудование определено','ВУ-12 · паспорт связан'),('Замена фильтра','Материалы отмечены в демо'),('Результат осмотра','Ожидает проверки')]):
   y=325+j*82;s.r(268,y,696,67,p['field'],7);s.icon('check' if j<3 else 'flag',282,y+19,p['a'] if j<3 else p['amber']);s.t(318,y+26,n,14,p['ink'],700);s.t(318,y+48,h,12,p['sub'])
  s.btn(269,721,220,'Назад к нарядам',True,6,i)
  s.panel(1002,218,408,578);s.t(1024,259,'Контекст наряда',21,p['ink'],700);s.t(1024,308,'Исполнитель · дежурный механик',13,p['sub']);s.t(1024,344,'Срок · сегодня, 12:00',13,p['sub']);s.badge(1024,365,'До срока 3 ч 20 мин','amber');s.btn(1024,447,214,'Паспорт ВУ-12',True,5,i);s.t(1024,548,'ДЕЙСТВИЯ / ДЕМО',11,p['a'],700,True);s.t(1024,577,'Закрытие покажет подтверждение,',13,p['sub']);s.t(1024,600,'но записи не будут изменены.',13,p['sub']);s.btn(1024,652,214,'Открыть план ТО',True,8,i);s.btn(1251,652,136,'Закрыть наряд',to=7,i=i)
 elif i==8:
  s.panel(250,219,1160,558);s.t(272,257,'21–27 сентября · неделя 39',21,p['ink'],700)
  for j,a in enumerate(['ПН 21','ВТ 22','СР 23','ЧТ 24','ПТ 25','СБ 26','ВС 27']):
   x=271+j*159;s.r(x,290,150,44,p['greenbg'] if not j else p['field'],6);s.t(x+12,317,a,13,p['a'] if not j else p['sub'],700,True)
   s.r(x,345,150,267,p['field'],8,st=p['line'])
  for j,a,b,c in [(0,'ВУ-12','11:30 · фильтр','amberbg'),(1,'ДА-02','10:00 · осмотр','greenbg'),(3,'ВУ-08','09:00 · ревизия','greenbg'),(4,'ИТ-07','14:00 · сверка','greenbg')]:
   x=280+j*159;s.r(x,365,134,91,p[c],7);s.t(x+11,398,a,15,p['ink'],700);s.t(x+11,424,b,10,p['sub'])
  s.t(272,656,'Выбрано: ВУ-12 · сегодня, 11:30',15,p['ink'],700);s.btn(272,694,210,'Открыть наряд № 117',to=7,i=i)
 elif i==9:
  s.panel(250,218,1160,554);s.t(274,262,'Параметры рабочего места',21,p['ink'],700);s.t(274,294,'Настройки в прототипе наглядны, но не сохраняются.',13,p['sub'])
  for j,(a,b,c) in enumerate([('Профиль','Демо-пользователь','Служба эксплуатации'),('Тема','Светлая / тёмная','Переключается значком в заголовке'),('Уведомления','Только учебная демонстрация','Ничего не отправляется'),('Часовой формат','24 часа','Локальное время кампуса')]):
   y=328+j*78;s.r(274,y,1102,66,p['field'],8);s.t(290,y+26,a,14,p['ink'],700);s.t(573,y+26,b,13,p['sub']);s.t(573,y+48,c,11,p['dim'])
  s.btn(274,672,221,'Вернуться в сводку',to=2,i=i)
def board(s,k):
 p=s.p;s.r(0,0,1440,900,p['bg']);s.r(0,0,1440,7,p['a']);s.t(49,67,'КОНТУР ТО  /  ДИЗАЙН-СИСТЕМА',12,p['a'],700,True);s.t(48,132,k,41,p['ink'],700)
 if k=='Moodboard':
  s.art(49,216,825,426,'#203c36');s.t(75,260,'01 / ТОПОЛОГИЯ КАМПУСА',14,'#b3dbcb',700,True)
  s.panel(918,216,472,426);s.t(944,269,'Диспетчерский журнал',24,p['ink'],700);s.t(944,315,'Сетка • молочный фон • графитовые поля',13,p['sub']);s.t(944,346,'Бирюза: путь и нормальная работа',13,p['sub']);s.t(944,376,'Янтарь: действия по сроку и приоритету',13,p['sub'])
  for j,c in enumerate(['rail','a','amber','bg']):s.r(944+j*101,430,89,85,p[c],8,p['line']);s.t(944+j*101,542,p[c],10,p['sub'],700,True)
  s.t(49,736,'Вдохновение: схема инженерных сетей и операционный журнал.',16,p['sub']);return
 for j,name in enumerate(['Типографика','Компоненты','Состояния']):
  x=48+j*459;s.panel(x,222,427,512);s.t(x+25,270,name,22,p['ink'],700)
  if j==0:
   for z,y,l in [(35,360,'Сводка смены'),(23,422,'Карточка оборудования'),(15,472,'Заявки и наряды'),(12,510,'ПРИОРИТЕТ / 042')]:s.t(x+25,y,l,z,p['ink'],700,z==12)
  if j==1:
   s.btn(x+25,320,214,'Открыть наряд');s.btn(x+25,383,214,'Назад к списку',True);s.r(x+25,450,346,45,p['field'],8,p['line']);s.t(x+42,477,'Учебный ввод',13,p['sub']);s.icon('calendar',x+29,546)
  if j==2:
   for n,(a,b) in enumerate([('В работе','green'),('Приоритет','amber'),('Отклонение','red'),('Ожидает','neutral')]):s.badge(x+25,324+n*59,a,b)
 s.t(48,809,'Состояния подписаны словами, цвет служит дополнительным сигналом.',15,p['sub'])
def gen():
 for i,n in enumerate(slug,1):
  for theme,p in zip(['Light','Dark'],colors):
   s=C(p);screen(s,i);s.save(D/'export/screens'/f'S{i:02}_{n}_{theme}.svg',title[i-1]+' '+theme)
  neutral={**colors[0],**dict(bg='#eceeef',p='#fafafa',sub='#55595e',ink='#252729',rail='#252729',line='#c7c7c7',field='#e4e6e6',a='#465159',btn='#45494d',greenbg='#e1e3e3',amberbg='#e4e5e6',amber='#494d52',active='#4d555b')}
  for m in ['lo','hi']:
   s=C(neutral,m);screen(s,i);s.save(D/'export/prototypes'/f'WF_S{i:02}_{n}_{"LoFi" if m=="lo" else "HiFi"}.svg',title[i-1])
 for name,p in [('UI_Kit_Light',colors[0]),('UI_Kit_Dark',colors[1]),('Moodboard',colors[0])]:
  s=C(p);board(s,name);s.save(D/'export/ui-kits'/f'{name}.svg',name)
 m=dict(frame=dict(width=1440,height=900),themes=['Light','Dark'],commonNavigation=[dict(x=18,y=208+j*52,w=184,h=42,target=f'S{d:02}',name=n) for j,(n,d,k) in enumerate(nav)]+[dict(x=237,y=15,w=850,h=38,target='S02',name='Эксплуатация кампуса'),dict(x=1122,y=21,w=92,h=24,target='S09',name='Демо-смена')],themeSwitch=dict(x=1327,y=15,w=46,h=38,target='same-screen-other-theme'),screens=[dict(id=f'S{i:02}',slug=n,title=title[i-1],path=f'design/export/screens/S{i:02}_{n}_{{theme}}.svg',actions=actions[i-1]) for i,n in enumerate(slug,1)])
 (D/'screen-map.json').write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
 from concurrent.futures import ThreadPoolExecutor
 targets=sorted([*D.glob('export/screens/*.svg'),*D.glob('export/ui-kits/*.svg')], key=lambda q:(not q.name.startswith('S02_Dashboard_Dark'),q.name))
 def png(q):
  subprocess.run(['inkscape',str(q),'--export-width=1440','--export-filename='+str(q.with_suffix('.png'))],check=True,capture_output=True)
 png(targets.pop(0))
 print('PILOT READY',flush=True)
 with ThreadPoolExecutor(max_workers=4) as t:list(t.map(png,targets))
if __name__=='__main__':gen()
