# Comparative Analysis of Bid Requests: Bidmachine vs Fyber

**Analysis Date:** 2026-02-18
**Data Files:**
- `BM.csv` (Bidmachine) — 1000 records, 317 columns, ~1 GB
- `Fyber.csv` — 486 records, 297 columns, ~159 MB

**Note:** Both files contain only successful bids (records with bid response), filtered by bidder `adx_bidmachine` and advertiser `temu.com`.

---

## 1. BID REQUESTS ANALYSIS

### 1.1. Data Structure

| Parameter | Bidmachine | Fyber |
|-----------|------------|-------|
| Number of records | 1000 | 486 |
| Total columns | 317 | 297 |
| rawRequest columns | ~160 | ~150 |
| Common columns | 273 | 273 |
| Unique columns | 44 | 24 |

The overall structure is similar — both files use OpenRTB 2.x format with flattened JSON fields. The main differences are in extension fields (ext).

---

### 1.2. Bidmachine Unique Fields (32 fields)

Bidmachine provides significantly more **device signals**:

#### Device Extensions (device.ext.*)
| Field | Description |
|-------|-------------|
| `device.ext.access` | Access type |
| `device.ext.airplane` | Airplane mode |
| `device.ext.atts` | App Tracking Transparency Status (iOS) |
| `device.ext.batterylevel` | Battery level |
| `device.ext.batterysaver` | Battery saver mode |
| `device.ext.charging` | Whether device is charging |
| `device.ext.darkmode` | Dark mode enabled |
| `device.ext.devicename` | Device name |
| `device.ext.diskspace` | Free disk space |
| `device.ext.dnd` | Do Not Disturb mode |
| `device.ext.headset` | Headset connected |
| `device.ext.headsetname` | Headset name |
| `device.ext.ifv` | Identifier for Vendor |
| `device.ext.inputlanguage` | Input language |
| `device.ext.jailbreak` | Jailbreak status |
| `device.ext.lastbootup` | Last reboot time |
| `device.ext.ringmute` | Silent mode |
| `device.ext.screenbright` | Screen brightness |
| `device.ext.time` | Local time |
| `device.ext.totaldisk` | Total disk size |
| `device.ext.totalmem` | Total memory |

#### Other BM Unique Fields
| Field | Description |
|-------|-------------|
| `device.ppi` | Pixels per inch |
| `device.pxratio` | Pixel ratio |
| `device.geo.ext.isp` | ISP provider |
| `device.geo.ext.org` | Organization |
| `user.geo.ext.isp` | User's ISP |
| `user.geo.ext.org` | User's organization |
| `regs.ext.ccpa` | CCPA compliance string |
| `user.ext.gdpr` | GDPR consent flag |
| `imp.ext.skadn.version` | SKAdNetwork version |
| `source.ext.mediator_id` | Mediator ID |
| `bapp` | Blocked apps list |

---

### 1.3. Fyber Unique Fields (19 fields)

Fyber has a different set of extensions:

#### Geolocation (Precise Coordinates)
| Field | Description |
|-------|-------------|
| `device.geo.lat` | Device latitude |
| `device.geo.lon` | Device longitude |
| `device.geo.utcoffset` | UTC offset |
| `user.geo.lat` | User latitude |
| `user.geo.lon` | User longitude |
| `user.geo.utcoffset` | User UTC offset |

#### App Extensions
| Field | Description |
|-------|-------------|
| `app.ext.apilevel` | API level |
| `app.ext.devuserid` | Developer user ID |
| `app.ext.fmwname` | Framework name |
| `app.ext.storecat` | Store category |
| `app.ext.storesubcat` | Store subcategory |
| `app.paid` | Paid app flag |
| `app.privacypolicy` | Privacy policy presence |

#### Other
| Field | Description |
|-------|-------------|
| `device.ipv6` | IPv6 address |
| `imp.banner.btype` | Banner type |
| `imp.banner.topframe` | Top frame flag |
| `imp.video.ext.mraidendcard` | MRAID endcard |
| `user.ext.lastclicktype` | Last click type |
| `user.ext.lastskip` | Last skip |

---

### 1.4. Key Field Value Comparison

#### Timeout (tmax) — CRITICAL DIFFERENCE

| | Bidmachine | Fyber |
|---|------------|-------|
| Min | 350 ms | 250 ms |
| Max | 700 ms | 250 ms |
| Median | 500 ms | **250 ms** |

**Fyber gives bidders half the time to respond.** This may affect bid rate, especially for bidders with high latency.

---

#### IFA (Advertising Identifier)

| | Bidmachine | Fyber |
|---|------------|-------|
| Empty/missing IFA | 16.3% | **0%** |
| Valid IFA | 83.7% | **100%** |

**Fyber always provides a valid IFA**, giving bidders better targeting and attribution capabilities.

---

#### GDPR (regs.ext.gdpr)

| | Bidmachine | Fyber |
|---|------------|-------|
| GDPR = 1 (applies) | Median = 1 | Median = 0 |
| GDPR = 0 (not applies) | Lower share | Higher share |

**Bidmachine more frequently indicates GDPR=1**, which may restrict bidders from using personal data.

---

#### Consent String (user.ext.consent)

| | Bidmachine | Fyber |
|---|------------|-------|
| Fill rate | ~100% | ~100% |
| Format | TCF v2 string | 65% empty, 35% TCF |

Bidmachine provides full TCF consent strings almost always.

---

#### Bidfloor (imp.bidfloor)

| | Bidmachine | Fyber |
|---|------------|-------|
| Min | $0.003 | $0.016 |
| Max | $145.10 | $75.21 |
| Median | **$2.86** | **$1.58** |

**Bidmachine sets higher floor prices** (median is 81% higher).

---

#### Device Dimensions

| | Bidmachine | Fyber |
|---|------------|-------|
| device.w (top) | 1080, 720, 375 | 384, 360, 411 |
| device.h (top) | 2340, 2400, 1600 | 832, 853, 891 |

**Bidmachine provides physical screen dimensions, Fyber — viewport dimensions.**

---

#### Video Parameters

| Parameter | Bidmachine | Fyber |
|-----------|------------|-------|
| minduration | 5 sec | **1 sec** |
| maxduration | 60-120 sec | 30-120 sec |
| protocols | 1-16 (all) | 2,3,5,6,7,8 |
| mimes | 5 formats | 2 formats |
| api | 7,3,5,6 | 5,7 |

**Bidmachine supports a wider range of video formats and protocols.**

---

#### OMID Partner

| | Bidmachine | Fyber |
|---|------------|-------|
| source.ext.omidpn | Appodeal | Fyber |
| source.ext.omidpv | 1.3.15 / 1.4.2 | 1.3.25 |

---

#### Geography

| Country | Bidmachine | Fyber |
|---------|------------|-------|
| #1 | FRA (14.5%) | ISR (35.6%) |
| #2 | ESP (13.7%) | SAU (14.0%) |
| #3 | SAU (9.4%) | ARE (7.6%) |

Different geographic mix — Fyber is more focused on Israel and the Middle East.

---

#### OS Distribution

| OS | Bidmachine | Fyber |
|----|------------|-------|
| Android | 76.1% | 93.8% |
| iOS | 23.9% | 6.2% |

**Fyber has a significantly higher Android share.**

---

#### Ad Type Distribution

| Type | Bidmachine | Fyber |
|------|------------|-------|
| Video | 96.6% | 98.8% |
| Banner | 3.4% | 1.2% |

Both are predominantly video inventory.

---

#### Device Type

| Type | Bidmachine | Fyber |
|------|------------|-------|
| Phone (4) | 92.9% | 97.7% |
| Tablet (5) | 7.1% | 2.3% |

---

#### Connection Type

| Type | Bidmachine | Fyber |
|------|------------|-------|
| WiFi (2) | 70.9% | 69.3% |
| Cellular 4G (6) | 21.8% | 15.6% |
| Cellular 5G (7) | 0.2% | 10.3% |

**Fyber has a higher share of 5G connections.**

---

## 2. BID RESPONSES ANALYSIS

### 2.1. Data Structure

| Parameter | Bidmachine | Fyber |
|-----------|------------|-------|
| rawResponse columns | 12 | 12 |
| Common columns | 12 | 12 |
| Unique columns | 0 | 0 |

**Bid response structure is identical** in both cases.

Response fields:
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

**Note:** Files contain only successful bids, so bid rate = 100%. For a real bid rate comparison, complete data including no-bid responses is required.

---

### 2.3. Bid Prices (CPM)

| Metric | Bidmachine | Fyber | Difference |
|--------|------------|-------|------------|
| Min | $0.003 | $0.044 | |
| Max | $150.00 | $622.67 | |
| **Mean** | $7.69 | $12.86 | **+67%** |
| **Median** | $3.17 | $4.01 | **+26%** |

**Fyber receives higher bid prices from the bidder.**

---

### 2.4. Price Distribution

| Range | Bidmachine | Fyber |
|-------|------------|-------|
| ≤ $1 | 20.7% | 7.0% |
| ≤ $5 | 63.3% | 55.8% |
| ≤ $10 | 82.0% | 74.9% |
| ≤ $20 | 91.0% | 87.4% |
| ≤ $50 | 97.9% | 95.9% |

Bidmachine has more low-price bids, Fyber — a more even distribution in the higher price range.

---

### 2.5. Margin Above Bidfloor

| Metric | Bidmachine | Fyber |
|--------|------------|-------|
| Bids above floor | 95.7% | **100%** |
| Avg margin | $1.16 | **$10.06** |

**Fyber receives 8.7x higher margin above bidfloor.**

---

### 2.6. Prices by OS

| OS | Bidmachine | Fyber | Difference |
|----|------------|-------|------------|
| Android | $8.44 | $13.28 | **+57%** |
| iOS | $5.31 | $6.36 | +20% |

Fyber receives higher prices on both platforms, especially on Android.

---

### 2.7. Prices by Country (Common)

| Country | Bidmachine | Fyber | Difference |
|---------|------------|-------|------------|
| DEU | $9.68 | $92.69 | **+858%** |
| FRA | $6.62 | $10.75 | +62% |
| GBR | $9.02 | $12.27 | +36% |
| ARE | $8.16 | $8.21 | +1% |
| SAU | $6.69 | $6.23 | -7% |
| ESP | $8.63 | $7.84 | -9% |
| ISR | $17.35 | $13.54 | -22% |

Results are mixed — in some countries Fyber significantly outperforms, in others — the opposite.

---

### 2.8. Bidder/Advertiser Info

| Parameter | Bidmachine | Fyber |
|-----------|------------|-------|
| Seat | adx_bidmachine | adx_bidmachine |
| Adomain | temu.com | temu.com |

Data is filtered by one bidder (adx_bidmachine) and advertiser (temu.com).

---

## 3. CONCLUSION

### 3.1. Key Bid Request Differences

| Aspect | Bidmachine | Fyber | Impact on Bidder |
|--------|------------|-------|------------------|
| **Timeout (tmax)** | 500 ms | 250 ms | Fyber gives less time |
| **IFA availability** | 83.7% | 100% | Fyber better for targeting |
| **Geolocation** | Country/city only | + precise coordinates | Fyber better for geo-targeting |
| **GDPR flag** | More often = 1 | More often = 0 | BM more restricted |
| **Bidfloor** | Higher (median $2.86) | Lower (median $1.58) | BM demands higher prices |
| **Device signals** | 20+ additional fields | Basic + geo | BM more device data |
| **Video formats** | Wider support | Limited | BM more flexible |

---

### 3.2. Key Bid Response Differences

| Aspect | Bidmachine | Fyber | Conclusion |
|--------|------------|-------|------------|
| **Median bid price** | $3.17 | $4.01 | Fyber +26% |
| **Mean bid price** | $7.69 | $12.86 | Fyber +67% |
| **Margin above floor** | $1.16 | $10.06 | Fyber +767% |
| **Android CPM** | $8.44 | $13.28 | Fyber +57% |

---

### 3.3. Results Paradox

**Fyber receives higher bid prices** despite:
- Shorter timeout (250 ms vs 500 ms)
- Fewer supported video formats
- Limited protocols

**Possible reasons:**

1. **100% IFA availability** — bidder can better identify users and show relevant ads

2. **Precise geolocation (lat/lon)** — enables geo-targeting at district/building level

3. **Lower GDPR flag** — fewer legal restrictions on data usage

4. **Lower bidfloor** — bidder has more room to maneuver

5. **Geographic mix** — higher share of ISR and Middle Eastern countries with high CPM

6. **Higher 5G share** — correlates with premium audience

---

### 3.4. Recommendations

#### To increase bid rate and prices on Bidmachine:

1. **Increase IFA fill rate** to 100% (where possible from a privacy perspective)

2. **Add precise coordinates** (device.geo.lat/lon) if user permission is granted

3. **Review bidfloor strategy** — floors may be too high, deterring bidders

4. **Optimize GDPR consent flow** — ensure maximum consent rate

#### For Fyber:

1. **Increase tmax** to 400-500 ms — this may improve bid rate from slower bidders

2. **Expand video format support** (protocols, mimes)

3. **Add device.ext signals** like Bidmachine — this will increase inventory value

---

### 3.5. Analysis Limitations

1. **Sample** — data is filtered by one bidder (adx_bidmachine) and advertiser (temu.com), which doesn't provide the full picture

2. **Bid rate** — files contain only successful bids, actual bid rate is unknown

3. **Sample size** — 1000 vs 486 records, the difference may affect statistical significance

4. **Time period** — unknown whether data covers the same period

5. **Causation** — correlations do not imply causation; higher Fyber prices may be related to other factors (traffic quality, fraud rate, viewability)

---

*Report generated automatically based on analysis of BM.csv and Fyber.csv files*
