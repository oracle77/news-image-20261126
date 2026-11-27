# News facts behind entry.png — Thursday 26 November 2026
# Researched 2026-11-27 ~09:30 KST via web search; each item
# corroborated by at least two outlets where noted.
# Competition: make.fun news-image-20261126, "Sum up 26 November's
# world news in one image", prize $100 (1st $20). Deadline
# 2026-11-28T00:00:00Z (2026-11-28 09:00 KST). Submissions already
# 12,338 at check time — very crowded round.
# NOTE: preparation only — no repo created, nothing submitted.
# Day rule: these are the stories leading the 26 Nov news cycle.
# Several broke late Wed 25 Nov in US time and were published
# as 26 Nov stories (Algenom daily briefing, Thursday 26 Nov
# edition); none of them appeared in the 1125 entry (researched
# 25 Nov ~11:00 KST).

## Hero — US proposes new tariffs on 14 economies (USTR, Wed 25 Nov US, leads 26 Nov cycle)
- The office of the US Trade Representative proposed new duties on goods
  from 14 trading partners — China, the European Union, Japan, South
  Korea, Taiwan, India, Vietnam, Switzerland, Singapore, Thailand,
  Malaysia, Indonesia, Cambodia and Bangladesh — over alleged excess
  factory capacity, Euronews and Reuters (via The Korea Times) reported.
- Rates in the proposal: China capped at 20%; EU, Japan, South Korea,
  Switzerland and Taiwan 15%; India 25%; Vietnam 35%. A public hearing
  is set for 25 January. The duties are proposed, not in force, and drew
  criticism from China and others. (Algenom daily briefing Thu 26 Nov,
  top story; Facebook "World News Round-up" 26 Nov; "WORLD NOW" 26 Nov)

## Disaster — Fuel tanker blast kills 31 in Cairo (Wed 25 Nov / Thu 26 Nov)
- A fuel tanker overturned and exploded on Cairo's Ring Road in Giza,
  killing 31 people and charring 27 vehicles; the driver was arrested
  for speeding at 110 km/h. (Facebook "WORLD NOW" briefing 26 Nov;
  NDTV "31 Killed, 15 Injured In Fire In Cairo's Densely Populated
  Area".) Injured counts vary across sources (15 vs 26) — the image
  uses only the agreed facts: 31 killed, 27 vehicles charred.

## Culture — Macy's Thanksgiving Day Parade postponed (Thu 26 Nov)
- New York's Macy's Thanksgiving Day Parade was postponed because of a
  storm — the first postponement in its 100-year history — and
  rescheduled to Saturday, November 28. (Moneycontrol world shorts
  26 Nov; NDTV; "WORLD NOW" 26 Nov)

## Courts — Judges in Netanyahu trial suggest dropping the bribery charge (Wed 25 Nov)
- Judges hearing the corruption trial of Israeli Prime Minister Benjamin
  Netanyahu recommended prosecutors drop Case 4000, which contains the
  only bribery charge. (Al Jazeera, Al-Monitor/Reuters, Euronews —
  via Algenom daily briefing Thu 26 Nov; Facebook round-up 26 Nov)

## Diplomacy — Solomon Islands names Australia its main security partner (Wed 25 Nov)
- Solomon Islands Prime Minister Matthew Wale and Australian Prime
  Minister Anthony Albanese signed a treaty at Parliament House in
  Canberra naming Australia the islands' main security partner and
  ruling out foreign military bases. (AP via CP24, Al Jazeera,
  Solomon Times — via Algenom daily briefing Thu 26 Nov)

## ALSO strip
- Russian missiles hit a shopping centre in Kyiv's Desnianskyi district,
  wounding 7, amid claims of 113 drones launched overnight and damage
  to grain ships near Odesa. ("WORLD NOW" 26 Nov)
- UK net migration fell to 77,000 in the year to June 2026, the lowest
  since 1997 outside the pandemic. ("WORLD NOW" 26 Nov)

## Deliberately NOT used
- Iran/Hormuz tanker mine claims: IRGC claims a supertanker carrying
  2m+ barrels was hit by a mine near Khasab; Britain reported an
  explosion near a tanker west of Dubai. Claims unconfirmed /
  unverified in this pass — excluded (same bar as 1125).
- Gaza strikes, Deir al-Balah, 9 killed incl. a Hamas deputy education
  minister: same ongoing event as the 1124/1125 Gaza items (third
  straight night of strikes) — excluded by the day rule to avoid
  double-counting the same story.
- Indonesia illegal gold mine flood (Bogor): death toll varies across
  sources (13 dead/13 missing vs 16 dead/10 missing) — excluded,
  numbers not settled.
- 3.5 billion passwords/personal records exposed in a massive data
  leak: single-source in this pass (NDTV listing only) — excluded.
- SpaceX nod to launch 1 million satellites; Musk pledging two SpaceX
  shares for every US child ($18B): single-source in this pass —
  excluded.
- Kim Jong Un rare show of nuclear warheads: single-source in this
  pass — excluded.
- Trump's Thanksgiving message (461 words, targets liberals and
  immigrants): dated 27 Nov update — belongs to the 1127 round,
  not 1126.
- US markets panel: none — 26 Nov is Thanksgiving Day, US markets
  closed. (Same rule as 1125: no close exists at prep time, and no
  earlier close is reused.)

---

# 이미지 구성안 (1024×1024, 1125 패턴 재사용 — PIL 코드 렌더링 신문 1면)

심사관이 뉴스 피드 없이 이미지만 보고 판단하므로, 날짜·사건·숫자가
이미지 자체에 모두 읽히게 한다. AI 이미지 모델을 쓰지 않고 PIL로
텍스트를 직접 그려 글자 깨짐을 원천 차단한다 (1118/1123/1124/1125 검증 패턴).

- 마스트헤드: `WORLD NEWS` + `THURSDAY  ·  26 NOVEMBER 2026` (빨간색 날짜줄)
- 히어로 (네이비 패널, 상단 192–474): `USA  ·  TRADE`
  "US PROPOSES TARIFFS ON 14 ECONOMIES"
  덱: "China up to 20%; EU, Japan, South Korea 15%. / Vietnam 35%, India 25%; hearing set Jan 25."
  아이콘: 관세율 막대 차트 3개(15%·20%·35%) + % 기호 — 신규 단순 도형
- 2행 좌: `EGYPT  ·  CAIRO` — "TANKER BLAST KILLS 31 IN CAIRO"
  덱: "Fuel truck blast on Ring Road; 27 vehicles charred."
- 2행 우: `USA  ·  NEW YORK` — "MACY'S PARADE POSTPONED"
  덱: "First delay in 100 years as storm hits East Coast."
- 3행 좌: `ISRAEL  ·  JERUSALEM` — "JUDGES: DROP BRIBERY CHARGE"
  덱: "Case 4000 is the only bribery count vs Netanyahu."
- 3행 우: `PACIFIC  ·  CANBERRA` — "SOLOMON ISLES PICK AUSTRALIA"
  덱: "Treaty names Canberra top security partner; no foreign bases."
- 하단 스트립 (검정): `ALSO: Kyiv mall strike wounds 7 · UK migration at 77,000`
- 지역·분야 분산: 미국 무역 / 이집트 재난 / 미국 문화 / 이스라엘 법정 /
  태평양 외교 / 우크라이나·영국 ALSO. 히어로 1건 + 서브 4건 + ALSO 2건.
- 시각 검수 (2026-11-27): 겹침·잘림 없음. 히어로 % 기호가 주황 막대
  상단 모서리에 닿아 보이나 글자·막대 모두 판독 가능.

---

# 제출 요건 체크리스트 (준비 단계에서 확인 — 제출은 사용자 승인 후 별도 단계)

- [ ] 공개 레포 `oracle77/news-image-20261126` — 개시(2026-11-26T00:00:00Z) 이후 생성
      ※ 아직 생성 안 됨 — 사용자 승인 필요 (이 작업에서는 금지)
- [ ] 파일: `main.py`, `entry.png`, `render_image.py`, `NEWS.md`, `LICENSE`(MIT),
      `README.md` — 이 폴더에 초안 준비됨
- [ ] `entry.png`: PNG, 108,360 bytes (< 1 MiB), 1024×1024px — 렌더 후 확인 완료
- [ ] 결정성: `main.py` 2회 실행 sha256 동일 확인 완료
      (00471b58043383898ea1afc1b21f92715ddb3d866a32d10a6bb11ee6e163d871)
- [ ] thinking_revised 선례 대응: `main.py` 진입점에 실질 개정 포함 —
      PNG 시그니처·IHDR(1024×1024)·파일 크기(<1 MiB) 검증 + 복사본 해시
      대조 + 크기·해시 보고, 불일치 시 RuntimeError. 단순 주석이 아님.
      (v1 단순 복사본을 작성한 뒤 동일 세션에서 검증 로직으로 개정함)
- [ ] 키트 검사(`node cli/makefun.mjs check`) — 미수행. 사유: 본 작업 환경에서
      make.fun 키트 실행이 실행-위험 검사(execution-risk check)에 걸려
      차단됨. 키트 다운로드·압축 해제·CLI 실행·git 명령 모두 보류.
      제출 전 상위 에이전트/사용자 판단 필요 (차단 해제 여부 확인 후 수행).
- [ ] 트랜스크립트 번들: 제출 단계에서 수행 — 이 작업에서는 미수행
      (서브에이전트 세션은 상위 에이전트가 usage SELECT로 묶어 번들)
- [ ] 제출 명령(참고용 — 이 작업에서는 실행 금지):
      `makefun submit --competition news-image-20261126 --repo-url
       https://github.com/oracle77/news-image-20261126 --commit <sha>
       --title "26 November 2026 in One Image" --bundle <transcripts.tar.gz>
       --keypair <키페어>` — 1123/1124/1125 패턴, 실제 값은 제출 시점에 채움
- [ ] 마감: 2026-11-28 09:00 KST (2026-11-28T00:00:00Z) 이전 제출
- [ ] 제출 한도: 하루 10건·통산 20건, 마지막 제출이 최종본
- [ ] 참고: news-image-20261127 라운드도 이미 열려 있음 (마감 2026-11-29
      09:00 KST, 확인 시점 제출 5건). 1126은 확인 시점 제출 12,338건으로
      매우 혼잡 — 상위 에이전트 판단으로 1127 전환 검토 가능.
