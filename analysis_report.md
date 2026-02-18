# Порівняльний аналіз Bid Requests: Bidmachine vs Fyber

**Дата аналізу:** 2026-02-18
**Файли даних:**
- `BM.csv` (Bidmachine) — 1000 записів, 317 колонок, ~1 ГБ
- `Fyber.csv` — 486 записів, 297 колонок, ~159 МБ

**Примітка:** Обидва файли містять тільки успішні біди (записи з bid response), відфільтровані по біддеру `adx_bidmachine` та рекламодавцю `temu.com`.

---

## 1. АНАЛІЗ BID REQUESTS

### 1.1. Структура даних

| Параметр | Bidmachine | Fyber |
|----------|------------|-------|
| Кількість записів | 1000 | 486 |
| Загальна кількість колонок | 317 | 297 |
| Колонок rawRequest | ~160 | ~150 |
| Спільних колонок | 273 | 273 |
| Унікальних колонок | 44 | 24 |

Структура в цілому схожа — обидва файли використовують OpenRTB 2.x формат з розгорнутими полями (flattened JSON). Основні відмінності в розширеннях (ext fields).

---

### 1.2. Унікальні поля Bidmachine (32 поля)

Bidmachine передає значно більше **сигналів про пристрій**:

#### Device Extensions (device.ext.*)
| Поле | Опис |
|------|------|
| `device.ext.access` | Тип доступу |
| `device.ext.airplane` | Режим польоту |
| `device.ext.atts` | App Tracking Transparency Status (iOS) |
| `device.ext.batterylevel` | Рівень заряду батареї |
| `device.ext.batterysaver` | Режим енергозбереження |
| `device.ext.charging` | Чи заряджається пристрій |
| `device.ext.darkmode` | Темна тема |
| `device.ext.devicename` | Назва пристрою |
| `device.ext.diskspace` | Вільне місце на диску |
| `device.ext.dnd` | Режим "Не турбувати" |
| `device.ext.headset` | Підключені навушники |
| `device.ext.headsetname` | Назва навушників |
| `device.ext.ifv` | Identifier for Vendor |
| `device.ext.inputlanguage` | Мова введення |
| `device.ext.jailbreak` | Jailbreak статус |
| `device.ext.lastbootup` | Час останнього перезавантаження |
| `device.ext.ringmute` | Беззвучний режим |
| `device.ext.screenbright` | Яскравість екрану |
| `device.ext.time` | Локальний час |
| `device.ext.totaldisk` | Загальний обсяг диску |
| `device.ext.totalmem` | Загальна пам'ять |

#### Інші унікальні поля BM
| Поле | Опис |
|------|------|
| `device.ppi` | Pixels per inch |
| `device.pxratio` | Pixel ratio |
| `device.geo.ext.isp` | ISP провайдер |
| `device.geo.ext.org` | Організація |
| `user.geo.ext.isp` | ISP користувача |
| `user.geo.ext.org` | Організація користувача |
| `regs.ext.ccpa` | CCPA compliance string |
| `user.ext.gdpr` | GDPR consent flag |
| `imp.ext.skadn.version` | SKAdNetwork версія |
| `source.ext.mediator_id` | ID медіатора |
| `bapp` | Blocked apps list |

---

### 1.3. Унікальні поля Fyber (19 полів)

Fyber має інший набір розширень:

#### Геолокація (точні координати)
| Поле | Опис |
|------|------|
| `device.geo.lat` | Широта пристрою |
| `device.geo.lon` | Довгота пристрою |
| `device.geo.utcoffset` | UTC offset |
| `user.geo.lat` | Широта користувача |
| `user.geo.lon` | Довгота користувача |
| `user.geo.utcoffset` | UTC offset користувача |

#### App Extensions
| Поле | Опис |
|------|------|
| `app.ext.apilevel` | API level |
| `app.ext.devuserid` | Developer user ID |
| `app.ext.fmwname` | Framework name |
| `app.ext.storecat` | Store category |
| `app.ext.storesubcat` | Store subcategory |
| `app.paid` | Платний додаток |
| `app.privacypolicy` | Наявність privacy policy |

#### Інші
| Поле | Опис |
|------|------|
| `device.ipv6` | IPv6 адреса |
| `imp.banner.btype` | Banner type |
| `imp.banner.topframe` | Top frame flag |
| `imp.video.ext.mraidendcard` | MRAID endcard |
| `user.ext.lastclicktype` | Тип останнього кліку |
| `user.ext.lastskip` | Останній skip |

---

### 1.4. Порівняння значень ключових полів

#### Timeout (tmax) — КРИТИЧНА ВІДМІННІСТЬ

| | Bidmachine | Fyber |
|---|------------|-------|
| Min | 350 мс | 250 мс |
| Max | 700 мс | 250 мс |
| Median | 500 мс | **250 мс** |

**Fyber дає біддерам вдвічі менше часу на відповідь.** Це може впливати на bid rate, особливо для біддерів з високою латентністю.

---

#### IFA (Advertising Identifier)

| | Bidmachine | Fyber |
|---|------------|-------|
| Пустий/відсутній IFA | 16.3% | **0%** |
| Валідний IFA | 83.7% | **100%** |

**Fyber завжди передає валідний IFA**, що дає біддерам кращі можливості для таргетування та атрибуції.

---

#### GDPR (regs.ext.gdpr)

| | Bidmachine | Fyber |
|---|------------|-------|
| GDPR = 1 (applies) | Медіана = 1 | Медіана = 0 |
| GDPR = 0 (not applies) | Менша частка | Більша частка |

**Bidmachine частіше вказує GDPR=1**, що може обмежувати біддерів у використанні персональних даних.

---

#### Consent String (user.ext.consent)

| | Bidmachine | Fyber |
|---|------------|-------|
| Заповненість | ~100% | ~100% |
| Формат | TCF v2 string | 65% пусті, 35% TCF |

Bidmachine передає повноцінні TCF consent strings майже завжди.

---

#### Bidfloor (imp.bidfloor)

| | Bidmachine | Fyber |
|---|------------|-------|
| Min | $0.003 | $0.016 |
| Max | $145.10 | $75.21 |
| Median | **$2.86** | **$1.58** |

**Bidmachine встановлює вищі floor prices** (медіана на 81% вища).

---

#### Device Dimensions

| | Bidmachine | Fyber |
|---|------------|-------|
| device.w (top) | 1080, 720, 375 | 384, 360, 411 |
| device.h (top) | 2340, 2400, 1600 | 832, 853, 891 |

**Bidmachine передає фізичні розміри екрану, Fyber — viewport розміри.**

---

#### Video Parameters

| Параметр | Bidmachine | Fyber |
|----------|------------|-------|
| minduration | 5 сек | **1 сек** |
| maxduration | 60-120 сек | 30-120 сек |
| protocols | 1-16 (всі) | 2,3,5,6,7,8 |
| mimes | 5 форматів | 2 формати |
| api | 7,3,5,6 | 5,7 |

**Bidmachine підтримує ширший спектр відео-форматів і протоколів.**

---

#### OMID Partner

| | Bidmachine | Fyber |
|---|------------|-------|
| source.ext.omidpn | Appodeal | Fyber |
| source.ext.omidpv | 1.3.15 / 1.4.2 | 1.3.25 |

---

#### Географія

| Країна | Bidmachine | Fyber |
|--------|------------|-------|
| #1 | FRA (14.5%) | ISR (35.6%) |
| #2 | ESP (13.7%) | SAU (14.0%) |
| #3 | SAU (9.4%) | ARE (7.6%) |

Різний географічний мікс — Fyber більше орієнтований на Ізраїль та Близький Схід.

---

#### OS Distribution

| OS | Bidmachine | Fyber |
|----|------------|-------|
| Android | 76.1% | 93.8% |
| iOS | 23.9% | 6.2% |

**Fyber має значно більшу частку Android.**

---

#### Ad Type Distribution

| Тип | Bidmachine | Fyber |
|-----|------------|-------|
| Video | 96.6% | 98.8% |
| Banner | 3.4% | 1.2% |

Обидва переважно відео-інвентар.

---

#### Device Type

| Тип | Bidmachine | Fyber |
|-----|------------|-------|
| Phone (4) | 92.9% | 97.7% |
| Tablet (5) | 7.1% | 2.3% |

---

#### Connection Type

| Тип | Bidmachine | Fyber |
|-----|------------|-------|
| WiFi (2) | 70.9% | 69.3% |
| Cellular 4G (6) | 21.8% | 15.6% |
| Cellular 5G (7) | 0.2% | 10.3% |

**Fyber має більшу частку 5G з'єднань.**

---

## 2. АНАЛІЗ BID RESPONSES

### 2.1. Структура даних

| Параметр | Bidmachine | Fyber |
|----------|------------|-------|
| Колонок rawResponse | 12 | 12 |
| Спільних колонок | 12 | 12 |
| Унікальних колонок | 0 | 0 |

**Структура bid response ідентична** в обох випадках.

Поля response:
- `rawResponse.id`
- `rawResponse.seatbid.seat`
- `rawResponse.seatbid.bid.id`
- `rawResponse.seatbid.bid.impid`
- `rawResponse.seatbid.bid.price`
- `rawResponse.seatbid.bid.adm`
- `rawResponse.seatbid.bid.adomain`
- `rawResponse.seatbid.bid.crid`
- `rawResponse.seatbid.bid.nurl`
- `rawResponse.seatbid.bid.burl`
- `rawResponse.seatbid.bid.lurl`
- `rawResponse.seatbid.bid.iurl`

---

### 2.2. Bid Rate

| | Bidmachine | Fyber |
|---|------------|-------|
| Bids | 1000 | 486 |
| Requests | 1000 | 486 |
| Bid Rate | 100% | 100% |

**Примітка:** Файли містять тільки успішні біди, тому bid rate = 100%. Для реального порівняння bid rate потрібні повні дані включно з no-bid responses.

---

### 2.3. Bid Prices (CPM)

| Метрика | Bidmachine | Fyber | Різниця |
|---------|------------|-------|---------|
| Min | $0.003 | $0.044 | |
| Max | $150.00 | $622.67 | |
| **Mean** | $7.69 | $12.86 | **+67%** |
| **Median** | $3.17 | $4.01 | **+26%** |

**Fyber отримує вищі bid prices від біддера.**

---

### 2.4. Price Distribution

| Діапазон | Bidmachine | Fyber |
|----------|------------|-------|
| ≤ $1 | 20.7% | 7.0% |
| ≤ $5 | 63.3% | 55.8% |
| ≤ $10 | 82.0% | 74.9% |
| ≤ $20 | 91.0% | 87.4% |
| ≤ $50 | 97.9% | 95.9% |

Bidmachine має більше низькоцінових бідів, Fyber — більш рівномірний розподіл у вищому ціновому діапазоні.

---

### 2.5. Margin над Bidfloor

| Метрика | Bidmachine | Fyber |
|---------|------------|-------|
| Bids вище floor | 95.7% | **100%** |
| Avg margin | $1.16 | **$10.06** |

**Fyber отримує в 8.7 разів більшу маржу над bidfloor.**

---

### 2.6. Ціни по OS

| OS | Bidmachine | Fyber | Різниця |
|----|------------|-------|---------|
| Android | $8.44 | $13.28 | **+57%** |
| iOS | $5.31 | $6.36 | +20% |

Fyber отримує вищі ціни на обох платформах, особливо на Android.

---

### 2.7. Ціни по країнах (спільні)

| Країна | Bidmachine | Fyber | Різниця |
|--------|------------|-------|---------|
| DEU | $9.68 | $92.69 | **+858%** |
| FRA | $6.62 | $10.75 | +62% |
| GBR | $9.02 | $12.27 | +36% |
| ARE | $8.16 | $8.21 | +1% |
| SAU | $6.69 | $6.23 | -7% |
| ESP | $8.63 | $7.84 | -9% |
| ISR | $17.35 | $13.54 | -22% |

Результати неоднорідні — в деяких країнах Fyber значно випереджає, в інших — навпаки.

---

### 2.8. Bidder/Advertiser Info

| Параметр | Bidmachine | Fyber |
|----------|------------|-------|
| Seat | adx_bidmachine | adx_bidmachine |
| Adomain | temu.com | temu.com |

Дані відфільтровані по одному біддеру (adx_bidmachine) та рекламодавцю (temu.com).

---

## 3. ВИСНОВОК

### 3.1. Ключові відмінності Bid Requests

| Аспект | Bidmachine | Fyber | Вплив на біддера |
|--------|------------|-------|------------------|
| **Timeout (tmax)** | 500 мс | 250 мс | Fyber дає менше часу |
| **IFA availability** | 83.7% | 100% | Fyber краще для таргетування |
| **Геолокація** | Тільки країна/місто | + точні координати | Fyber краще для geo-targeting |
| **GDPR flag** | Частіше = 1 | Частіше = 0 | BM більш обмежений |
| **Bidfloor** | Вищий (медіана $2.86) | Нижчий (медіана $1.58) | BM вимагає вищі ціни |
| **Device signals** | 20+ додаткових полів | Базові + geo | BM більше даних про пристрій |
| **Video formats** | Ширша підтримка | Обмежена | BM гнучкіший |

---

### 3.2. Ключові відмінності Bid Responses

| Аспект | Bidmachine | Fyber | Висновок |
|--------|------------|-------|----------|
| **Median bid price** | $3.17 | $4.01 | Fyber +26% |
| **Mean bid price** | $7.69 | $12.86 | Fyber +67% |
| **Margin над floor** | $1.16 | $10.06 | Fyber +767% |
| **Android CPM** | $8.44 | $13.28 | Fyber +57% |

---

### 3.3. Парадокс результатів

**Fyber отримує вищі bid prices**, незважаючи на:
- Менший timeout (250 мс vs 500 мс)
- Менше підтримуваних відео-форматів
- Обмежені протоколи

**Можливі причини:**

1. **100% IFA availability** — біддер може краще ідентифікувати користувачів і показувати релевантну рекламу

2. **Точна геолокація (lat/lon)** — дозволяє geo-таргетування на рівні районів/будівель

3. **Нижчий GDPR flag** — менше правових обмежень на використання даних

4. **Нижчий bidfloor** — біддер має більше простору для маневру

5. **Географічний мікс** — більша частка ISR та близькосхідних країн з високим CPM

6. **Більша частка 5G** — корелює з преміум аудиторією

---

### 3.4. Рекомендації

#### Для підвищення bid rate та цін на Bidmachine:

1. **Збільшити IFA fill rate** до 100% (де це можливо з точки зору приватності)

2. **Додати точні координати** (device.geo.lat/lon) якщо є дозвіл користувача

3. **Переглянути bidfloor стратегію** — можливо, занадто високі floors відлякують біддерів

4. **Оптимізувати GDPR consent flow** — забезпечити максимальний consent rate

#### Для Fyber:

1. **Збільшити tmax** до 400-500 мс — це може підвищити bid rate від повільніших біддерів

2. **Розширити підтримку відео-форматів** (protocols, mimes)

3. **Додати device.ext signals** як у Bidmachine — це збільшить цінність інвентарю

---

### 3.5. Обмеження аналізу

1. **Вибірка** — дані відфільтровані по одному біддеру (adx_bidmachine) та рекламодавцю (temu.com), що не дає повної картини

2. **Bid rate** — файли містять тільки успішні біди, реальний bid rate невідомий

3. **Розмір вибірки** — 1000 vs 486 записів, різниця може впливати на статистичну значимість

4. **Часовий період** — невідомо чи дані за однаковий період

5. **Причинно-наслідковий зв'язок** — кореляції не означають причинність; вищі ціни Fyber можуть бути пов'язані з іншими факторами (якість трафіку, fraud rate, viewability)

---

*Звіт згенеровано автоматично на основі аналізу файлів BM.csv та Fyber.csv*
