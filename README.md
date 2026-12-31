# lumen-lab-time-compass-365
An interactive, 24-hour circular planner for the year 2027
# ☀️ LUMEN LAB · Time Compass 365

> Time is not an endless list of tasks. It is a finite resource of life.

An interactive, 24-hour circular planner for the year 2027. Designed to make the relationship between time, priorities, creativity, learning, rest and everyday life visible.

**Status:** research prototype · synthetic test environment · deployment pending.

**Important:** This repository contains only the public research/test version. It is separate from the personal offline Time Compass. Do not enter real schedules, personal notes, client data or other confidential information.

## Purpose

Time Compass 365 explores a simple question: can seeing the limits of a daily time budget help people make more conscious choices about how they spend their lives?

The compass does not choose for the person. It makes the available resource and the consequences of choices visible.

## Features

- Twelve independently editable monthly calendars and 365 daily 24-hour clocks.
- Colour-coded activities, editable sectors and precise time fields (15-minute increments).
- Individual and bulk work-shift entry.
- Daily and monthly time budgets, annual work-hour totals, and unallocated time.
- Overlap alerts and notes for parallel activities without double-counting occupied time.
- Browser-local saving, full-year JSON backup and restoration, CSV/text export, and printing.
- A synthetic, complete-year JSON fixture for testing.

## Run locally

Requires Python and Streamlit. From the repository root:

```bash
python -m pip install -r requirements.txt
streamlit run app.py
```

## Deploy to Streamlit Community Cloud

1. Store the project files together in a GitHub repository.
2. Sign in to [Streamlit Community Cloud](https://share.streamlit.io/).
3. Create an app using this repository, branch `main`, and entrypoint `app.py`.
4. Choose an available app URL and deploy.
5. Verify browser storage, JSON import/export, CSV, printing and mobile layout on the deployed app.

The suggested app name is `lumen-lab-time-compass-365`. A live URL is not yet confirmed.

## Validation

| Scenario | Result |
|---|---|
| 2027 calendar: 12 months, 365 days | PASS — programmatic |
| Synthetic full-year export and restore | PASS — programmatic |
| Restore 730 scheduled sectors, 365 day notes and 12 unplaced blocks | PASS — programmatic |
| Monthly totals and re-export equivalence (excluding regenerated IDs) | PASS — programmatic |
| Reject a malformed backup without changing the current plan | PASS — programmatic |
| Reject the ordinary personal-planner backup format in WEB TEST | PASS — programmatic |
| Live Streamlit deployment and browser compatibility | Pending |

The checks concern the application logic. They do not constitute a security audit, usability study or proof of reliable storage in every browser.

### Try the research demo

Download the provided WEB TEST JSON and import it using **Відкрити копію** (Open backup). Inspect February, July and December. Export a new backup, close/reopen or refresh the app and compare the results. Use synthetic data only.

## Data boundaries

- The calendar begins empty. The example backup contains fictional records only.
- The WEB TEST version uses a distinct backup format, `LUMEN-Time-Compass-TEST`, and a separate browser-storage namespace.
- Calendar interactions run in the browser inside a Streamlit iframe. No application database or server-side processing of calendar imports is implemented.
- Browser storage can be unavailable, cleared or isolated by the browser. Export JSON regularly. Embedded-frame download, printing and storage behaviour require live verification.
- Local browser storage is not encryption or a guarantee of privacy. The deployment platform can have its own operational logs and policies.
- No direct connection to Obsidian, SURA, AI agents or a personal planner is enabled.
- This is a planning and research tool, not a medical, psychological or productivity assessment. Time budgets are user-defined, not prescribed.

## Files

| File | Role |
|---|---|
| `app.py` | Streamlit entrypoint |
| `compass.html` | Interactive calendar and client-side logic |
| `requirements.txt` | Python dependency declaration |
| `LUMEN_Time_Compass_365_WEB_TEST_backup.json` | Synthetic annual backup for testing |
| `README.md` | Documentation, scope and validation notes |

---

# ☀️ LUMEN LAB · Компас часу 365

> Час — не нескінченний список завдань. Це обмежений ресурс життя.

Інтерактивний 24-годинний круговий планувальник на 2027 рік. Його призначення — зробити видимим співвідношення часу, пріоритетів, творчості, навчання, відпочинку та повсякденного життя.

**Статус:** дослідницький прототип · синтетичне тестове середовище · розгортання очікується.

**Важливо:** цей репозиторій містить лише відкриту дослідницьку тестову версію. Вона відокремлена від персонального офлайн-Компасу. Не вводьте справжні розклади, приватні нотатки, дані клієнтів або іншу конфіденційну інформацію.

## Дослідницьке питання

Чи допомагає візуалізація меж добового ресурсу усвідомлено обирати, чому людина віддає свій час?

Компас не визначає напрямок за людину. Він допомагає побачити ресурс і наслідки вибору.

## Можливості

- 12 незалежно редагованих місяців та 365 добових циферблатів.
- Кольорові сектори діяльності, бігунки й точні поля часу (крок 15 хвилин).
- Внесення годин найму окремо або списком.
- Бюджет дня, місяця, річні години найму та вільний резерв.
- Позначення перетинів та примітки для паралельної діяльності без подвійного обліку зайнятого часу.
- Локальне збереження у браузері, повнорічна резервна копія JSON, експорт CSV/тексту та друк.
- Повністю синтетична резервна копія року для перевірки.

## Локальний запуск

У папці репозиторію виконайте:

```bash
python -m pip install -r requirements.txt
streamlit run app.py
```

## Розгортання

У [Streamlit Community Cloud](https://share.streamlit.io/) створіть застосунок із цього репозиторію, гілки `main` та файлу `app.py`. Виберіть доступну адресу. Після розгортання перевірте збереження, імпорт, експорт, друк і мобільне відображення.

Запропонована назва: `lumen-lab-time-compass-365`. Доступність онлайн-адреси ще не підтверджена.

## Результати перевірки

| Сценарій | Результат |
|---|---|
| 12 місяців, 365 днів | PASS — програмно |
| Експорт і відновлення синтетичного року | PASS — програмно |
| 730 секторів, 365 нотаток дня, 12 нерозміщених блоків | PASS — програмно |
| Бюджети місяців та відповідність повторного експорту (крім нових ID) | PASS — програмно |
| Відхилення пошкодженої копії без зміни плану | PASS — програмно |
| Відхилення звичайного формату персонального Компаса | PASS — програмно |
| Живе розгортання та тестування у Streamlit | Очікується |

Ці результати стосуються програмної логіки, а не повного аудиту безпеки чи доказу універсальної зручності.

### Сценарій живого тестування

1. Завантажте синтетичний JSON WEB TEST.
2. У Компасі натисніть **Відкрити копію** та імпортуйте файл.
3. Перевірте лютий, липень і грудень.
4. Створіть нову резервну копію, оновіть або повторно відкрийте додаток і звірте дані.

## Межі безпеки

- Початковий календар порожній; приклад JSON повністю вигаданий.
- WEB TEST має окремий формат резервної копії та окремий ключ браузерного сховища.
- Редагування відбувається у браузері, всередині iframe Streamlit. У коді немає бази даних застосунку чи серверного оброблення імпорту календаря.
- Локальне збереження може бути недоступним або очищеним. Регулярно експортуйте JSON.
- Локальне сховище не є шифруванням чи гарантією приватності. Платформа розгортання може мати власні журнали та політики.
- Автоматичне підключення до Obsidian, SURA, AI-агентів та персонального календаря відсутнє.
- Компас не є медичним, психологічним або діагностичним інструментом. Часові бюджети визначає людина.

## LUMEN LAB

Один інструмент — одне дослідження. Інші моделі лабораторії залишаються незалежними.

**Не заповнити всі 365 днів. А прожити їх.**

Pole-pole. 🌱
