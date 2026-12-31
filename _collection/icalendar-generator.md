---
layout: post
title: Календарь праздников

post_on_sidebar: true

date: 2027-01-01

tag:
  - праздник
  - календарь
  - iCal

category:
  - tools

language: ru
---

Календари праздников с [Calend.ru](https://www.calend.ru/) можно скачать в формате iCalendar (`.ics`). Python-скрипт объединит несколько календарей, уберёт дубликаты и добавит полные описания праздников.<!--more-->

### Скачать календарь

| Праздники | Страны |
|---|---|
| `WW` [Международные праздники](https://www.calend.ru/ical/ical-wholeworld.ics) | `RU` [Россия](https://www.calend.ru/ical/ical-russtate.ics) |
| `UN` [Праздники ООН](https://www.calend.ru/ical/ical-un.ics) | `BY` [Беларусь](https://www.calend.ru/ical/ical-belorus.ics) |
| `SL` [Праздники славян](https://www.calend.ru/ical/ical-slav.ics) | `UA` [Украина](https://www.calend.ru/ical/ical-ukraine.ics) |
| `PG` [Языческие праздники](https://www.calend.ru/ical/ical-pagan.ics) | `IL` [Израиль](https://www.calend.ru/ical/ical-Israel.ics) |
| `CT` [Католические праздники](https://www.calend.ru/ical/ical-katolic.ics) | `KZ` [Казахстан](https://www.calend.ru/ical/ical-kazahstan.ics) |
| `OR` [Православные праздники](https://www.calend.ru/ical/ical-orthodox.ics) | `KG` [Кыргызстан](https://www.calend.ru/ical/ical-kirgistan.ics) |
| `JW` [Иудейские праздники](https://www.calend.ru/ical/ical-jew.ics) | `MD` [Молдова](https://www.calend.ru/ical/ical-moldova.ics) |
| `BU` [Буддийские праздники](https://www.calend.ru/ical/ical-buddhism.ics) | `LV` [Латвия](https://www.calend.ru/ical/ical-latvia.ics) |
| `ZO` [Праздники зороастризма](https://www.calend.ru/ical/ical-zoroastrianism.ics) | `DE` [Германия](https://www.calend.ru/ical/ical-germany.ics) |
|  | `US` [США](https://www.calend.ru/ical/ical-usa.ics) |

### Собрать свой календарь

{% assign calend_gist = "https://gist.github.com/yalov/055e636e6bfc35c7d7b096aa8aa26c0d" %}
<form action="{{ calend_gist }}/archive/master.zip" method="get" style="display: flex; flex-wrap: wrap; align-items: center; gap: .5rem 1rem; margin-bottom: 1rem;">
  <button type="submit"><i class="fas fa-download" aria-hidden="true"></i> Скачать скрипт (ZIP)</button>
  <a href="{{ calend_gist }}"><i class="fab fa-github" aria-hidden="true"></i> Код на GitHub Gist</a>
</form>

Распакуйте архив и откройте терминал в папке с `calend-enrich.py`.

```bash
python -m pip install icalendar requests trafilatura
python calend-enrich.py --download 2027
```

Введите коды из таблицы, например `WW UN BY`. Чтобы скачать все календари, нажмите Enter.

**Объедините файлы** и выберите, какие группы праздников убрать.

```bash
python calend-enrich.py --merge 2027
```

**Добавьте полные описания** праздников.

```bash
python calend-enrich.py 2027/merged.ics
```

Импортируйте `merged-out.ics` с полными описаниями в Google-календарь.

### Другие команды

```bash
# Проверить даты на 2027 год
python calend-enrich.py --check 2027 2027/merged.ics

# Убрать группы праздников из готового календаря
python calend-enrich.py --exclude 2027/merged.ics
```

Команда `--exclude 2027` предложит выбрать группы для каждого файла `.ics` в папке.
