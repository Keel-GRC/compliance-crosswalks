# Changelog

Notable changes to the published dataset (`crosswalks.json`, `crosswalks.csv`).

**This dataset gained a version field in the 2026-08-17 release below**, and every entry
from that one forward names its version. Check which release you are holding:

```bash
jq -r '.meta.version' crosswalks.json
```

`meta.version` is a content digest, derived on every generator run. Equal versions mean the
same data; a different version means something changed. It carries **no order** — it cannot
tell you which of two releases is newer, and this file is where that lives.

**Every state published before 2026-08-17 is unidentifiable from inside the file.** Eleven
of them reached `main` with no version field — four on 2026-08-13 and four on 2026-07-23, so
a generation date would not have separated them either. For those, only the commit exists,
and the `controlCount` / mapping count / framework count in each heading below is the only
release identifier there is:

```bash
jq '.meta.controlCount' crosswalks.json
jq '[.controls[].crosswalks | to_entries[].value | length] | add' crosswalks.json
```

Entries are newest first. A **BREAKING** heading means an existing key, name, type, framework
key or clause reference changed or disappeared. Additions alone are never marked breaking, and
a reworded `description` is noted in the entry but does not make it breaking.

---

## 2026-12-28: 404 controls, 4467 mappings, 43 frameworks (DORA)

**Version:** `sha256-e4ea5e4adebb6ec0dee67358f0b825e5a0696a1b84f4ef791a7535424123c970`

Previous published state: **373 controls, 4319 mappings, 42 frameworks**
(`sha256-6963813dcab1572de9dd28efc0bc6b540b83d675350b6a630e7c55b76d77ffe8`, 2026-12-28).

This entry follows its data, which reached `main` in sync commit `d922a68` on 2026-12-28
(from keelgrc-v1 `71c2bea`).

One framework was added: `dora` (DORA, Regulation (EU) 2022/2554), with 148 references on 31 new
controls. The new controls map to `dora` only, and no existing control maps to it:

| Control | References |
|---|---|
| `dora-governance` | 11 |
| `dora-ict-risk-framework` | 6 |
| `dora-control-function-audit` | 3 |
| `dora-asset-dependency-mapping` | 4 |
| `dora-ict-risk-assessments` | 3 |
| `dora-ict-security-measures` | 7 |
| `dora-access-authentication` | 2 |
| `dora-detection` | 3 |
| `dora-market-infrastructure-duties` | 4 |
| `dora-continuity-plans` | 5 |
| `dora-business-impact-analysis` | 2 |
| `dora-continuity-testing` | 2 |
| `dora-crisis-communication` | 4 |
| `dora-backup-recovery` | 6 |
| `dora-learning` | 6 |
| `dora-awareness-training` | 1 |
| `dora-simplified-framework` | 9 |
| `dora-incident-management` | 8 |
| `dora-incident-classification` | 2 |
| `dora-major-incident-reporting` | 6 |
| `dora-payment-incidents` | 1 |
| `dora-testing-program` | 8 |
| `dora-tlpt` | 10 |
| `dora-third-party-strategy` | 4 |
| `dora-register-of-information` | 1 |
| `dora-precontract-assessment` | 9 |
| `dora-provider-audit-termination` | 2 |
| `dora-exit-strategies` | 1 |
| `dora-contract-terms` | 11 |
| `dora-critical-function-contract-terms` | 6 |
| `dora-information-sharing` | 1 |

The delegated and implementing regulations adopted under DORA are not included.

**Nothing was removed, renamed or re-pointed.** Every control, framework and clause reference
in the previous state is still published. Zero CSV rows were withdrawn.

### What changed, in total

| | |
|---|---|
| Controls added / removed | 31 / 0 |
| Frameworks added / removed | 1 / 0 |
| Control-framework edges added / removed | 31 / 0 |
| Clause references added to or withdrawn from a framework | 148 / 0 |
| Clause references **re-pointed** | 0 |
| Control **names** changed | 0 |
| Control descriptions changed | 0 |
| Edges (control × framework pairs) | 1521 → 1552 |
| Mappings | 4319 → 4467 |
| CSV rows withdrawn / arrived | 0 / 148 |

---

## 2026-12-28: 373 controls, 4319 mappings, 42 frameworks (NIS2 Directive)

**Version:** `sha256-6963813dcab1572de9dd28efc0bc6b540b83d675350b6a630e7c55b76d77ffe8`

Previous published state: **361 controls, 4286 mappings, 41 frameworks**
(`sha256-84ea27594a2d455b2009fda3c8619c7485cb2c53b7f383b40455c7edf9952aad`, 2026-12-27).

This entry follows its data, which reached `main` in sync commit `dfefd64` on 2026-12-28
(from keelgrc-v1 `a301a8d`).

One framework was added: `nis2` (NIS2 Directive, Directive (EU) 2022/2555), with 33 references
on 15 controls. Three existing controls carry one each: `incident-response` (Art.21(2)(b)),
`vendor-management` (Art.21(2)(d)) and `security-performance-measurement` (Art.21(2)(f)). The
other 30 are on twelve new controls that map to `nis2` only:

| Control | References |
|---|---|
| `nis2-management-body` | 2 |
| `nis2-risk-management-measures` | 4 |
| `nis2-continuity-crisis-management` | 1 |
| `nis2-secure-systems-lifecycle` | 1 |
| `nis2-cyber-hygiene-training` | 1 |
| `nis2-people-access-assets` | 1 |
| `nis2-authentication-secure-communications` | 1 |
| `nis2-supplier-risk-factors` | 1 |
| `nis2-incident-reporting` | 7 |
| `nis2-registration-notices` | 5 |
| `nis2-domain-registration-data` | 5 |
| `nis2-personal-data` | 1 |

National laws that transpose the Directive and Implementing Regulation (EU) 2024/2690 are not
included.

**Nothing was removed, renamed or re-pointed.** Every control, framework and clause reference
in the previous state is still published. Zero CSV rows were withdrawn.

### What changed, in total

| | |
|---|---|
| Controls added / removed | 12 / 0 |
| Frameworks added / removed | 1 / 0 |
| Control-framework edges added / removed | 15 / 0 |
| Clause references added to or withdrawn from a framework | 33 / 0 |
| Clause references **re-pointed** | 0 |
| Control **names** changed | 0 |
| Control descriptions changed | 0 |
| Edges (control × framework pairs) | 1506 → 1521 |
| Mappings | 4286 → 4319 |
| CSV rows withdrawn / arrived | 0 / 33 |

---

## 2026-12-27: 361 controls, 4286 mappings, 41 frameworks (ISO 14001:2026)

**Version:** `sha256-84ea27594a2d455b2009fda3c8619c7485cb2c53b7f383b40455c7edf9952aad`

Previous published state: **343 controls, 4251 mappings, 40 frameworks**
(`sha256-3119b6d819ec659ced9729ee54552871902b21866171bb3074a9a295d704cc92`, 2026-12-27).

This entry follows its data, which reached `main` in sync commit `6045369` on 2026-12-27
(from keelgrc-v1 `2382032`).

One framework was added: `iso-14001` (ISO 14001:2026, environmental management), with 35
references on 20 controls. Two existing controls carry one each: `management-system-resources`
(7.1) and `document-control` (7.5.1). The other 33 are on eighteen new controls that map to
`iso-14001` only:

| Control | References |
|---|---|
| `iso-14001-context` | 2 |
| `iso-14001-scope` | 1 |
| `iso-14001-policy` | 1 |
| `iso-14001-aspects` | 1 |
| `iso-14001-compliance` | 2 |
| `iso-14001-planning` | 3 |
| `iso-14001-objectives` | 2 |
| `iso-14001-awareness` | 2 |
| `iso-14001-communication` | 3 |
| `iso-14001-operations` | 1 |
| `iso-14001-emergency` | 1 |
| `iso-14001-performance` | 2 |
| `iso-14001-leadership` | 3 |
| `iso-14001-change` | 1 |
| `iso-14001-documents` | 2 |
| `iso-14001-audit` | 2 |
| `iso-14001-nonconformity` | 1 |
| `iso-14001-management-review` | 3 |

**Nothing was removed, renamed or re-pointed.** Every control, framework and clause reference
in the previous state is still published. Zero CSV rows were withdrawn.

### What changed, in total

| | |
|---|---|
| Controls added / removed | 18 / 0 |
| Frameworks added / removed | 1 / 0 |
| Control-framework edges added / removed | 20 / 0 |
| Clause references added to or withdrawn from a framework | 35 / 0 |
| Clause references **re-pointed** | 0 |
| Control **names** changed | 0 |
| Control descriptions changed | 0 |
| Edges (control × framework pairs) | 1486 → 1506 |
| Mappings | 4251 → 4286 |
| CSV rows withdrawn / arrived | 0 / 35 |

---

## 2026-12-27: 343 controls, 4251 mappings, 40 frameworks (ISO 22301)

**Version:** `sha256-3119b6d819ec659ced9729ee54552871902b21866171bb3074a9a295d704cc92`

Previous published state: **331 controls, 4195 mappings, 39 frameworks**
(`sha256-d4f15a5d141ab75af9b1775f36675001c4892988643312879d5b9122790a4ed4`, 2026-12-27).

This entry follows its data, which reached `main` in sync commit `7ca2095` on 2026-12-27
(from keelgrc-v1 `d92506e`).

One framework was added: `iso-22301` (ISO 22301:2019, business continuity management), with 56
references on 28 controls. Sixteen existing management system controls carry 19 of them. The other
37 are on twelve new controls that map to `iso-22301` only:

| Control | References |
|---|---|
| `continuity-policy-scope` | 6 |
| `continuity-objectives-measurement` | 4 |
| `business-impact-analysis` | 3 |
| `continuity-strategies-solutions` | 5 |
| `disruption-response-teams` | 4 |
| `disruption-communication` | 2 |
| `business-continuity-plans` | 5 |
| `continuity-exercise-program` | 1 |
| `continuity-capability-evaluation` | 1 |
| `continuity-documentation` | 2 |
| `continuity-audit-program` | 1 |
| `continuity-management-review` | 3 |

**Nothing was removed, renamed or re-pointed.** Every control, framework and clause reference
in the previous state is still published. Zero CSV rows were withdrawn.

### What changed, in total

| | |
|---|---|
| Controls added / removed | 12 / 0 |
| Frameworks added / removed | 1 / 0 |
| Control-framework edges added / removed | 28 / 0 |
| Clause references added to or withdrawn from a framework | 56 / 0 |
| Clause references **re-pointed** | 0 |
| Control **names** changed | 0 |
| Control descriptions changed | 0 |
| Edges (control × framework pairs) | 1458 → 1486 |
| Mappings | 4195 → 4251 |
| CSV rows withdrawn / arrived | 0 / 56 |

---

## 2026-12-27: 331 controls, 4195 mappings, 39 frameworks (ISO/IEC 27017, ISO/IEC 27018)

**Version:** `sha256-d4f15a5d141ab75af9b1775f36675001c4892988643312879d5b9122790a4ed4`

Previous published state: **308 controls, 3980 mappings, 37 frameworks**
(`sha256-c4c2caea3b405af828701731120b58ddf44fff3903a45bd8b2d94c4998aea7f1`, 2026-12-27).

This entry follows its data, which reached `main` in sync commit `10e3553` on 2026-12-27
(from keelgrc-v1 `8f7ead4`).

Two frameworks were added:

| Framework | References | Mappings | Controls | New controls |
|---|---|---|---|---|
| `iso-27017` (ISO/IEC 27017:2026) | 97 | 97 | 52 | 12, named `iso-27017-*` |
| `iso-27018` (ISO/IEC 27018:2025) | 118 | 118 | 67 | 11, named `iso-27018-*` |

The other controls that map to them were already published. Each of their references here is a
control number they already mapped to in ISO/IEC 27001 Annex A, without the `A.` prefix.

**Nothing was removed, renamed or re-pointed.** Every control, framework and clause reference
in the previous state is still published. Zero CSV rows were withdrawn.

### What changed, in total

| | |
|---|---|
| Controls added / removed | 23 / 0 |
| Frameworks added / removed | 2 / 0 |
| Control-framework edges added / removed | 119 / 0 |
| Clause references added to or withdrawn from a framework | 215 / 0 |
| Clause references **re-pointed** | 0 |
| Control **names** changed | 0 |
| Control descriptions changed | 0 |
| Edges (control × framework pairs) | 1339 → 1458 |
| Mappings | 3980 → 4195 |
| CSV rows withdrawn / arrived | 0 / 215 |

---

## 2026-12-27: 308 controls, 3980 mappings, 37 frameworks (ISO/IEC 27002, SOC 3)

**Version:** `sha256-c4c2caea3b405af828701731120b58ddf44fff3903a45bd8b2d94c4998aea7f1`

Previous published state: **308 controls, 3817 mappings, 35 frameworks**
(`sha256-056ee60f9aceacaca0eb09365ec998819705067a75aa6b6ed5b0373bcbb4e10f`, 2026-12-27).

This entry follows its data, which reached `main` in sync commit `385cfb7` on 2026-12-27
(from keelgrc-v1 `cddb532`).

Two frameworks were added. Each one repeats the mappings of a framework already published:

| Framework | References | Mappings | Controls | Same mappings as |
|---|---|---|---|---|
| `iso-27002` (ISO/IEC 27002:2022) | 93 | 93 | 66 | the Annex A references of `iso-27001`, without the `A.` prefix |
| `soc-3` (SOC 3) | 61 | 70 | 50 | `soc-2`, with the same criteria references |

A count of frameworks per control rises for any control that already mapped to Annex A or SOC 2.
That is the same requirement under a second name, not new coverage.

**Nothing was removed, renamed or re-pointed.** Every control, framework and clause reference
in the previous state is still published. Zero CSV rows were withdrawn.

### What changed, in total

| | |
|---|---|
| Controls added / removed | 0 / 0 |
| Frameworks added / removed | 2 / 0 |
| Control-framework edges added / removed | 116 / 0 |
| Clause references added to or withdrawn from a framework | 154 / 0 |
| Clause references **re-pointed** | 0 |
| Control **names** changed | 0 |
| Control descriptions changed | 0 |
| Edges (control × framework pairs) | 1223 → 1339 |
| Mappings | 3817 → 3980 |
| CSV rows withdrawn / arrived | 0 / 163 |

---

## 2026-12-27: 308 controls, 3817 mappings, 35 frameworks (HITECH Act)

**Version:** `sha256-056ee60f9aceacaca0eb09365ec998819705067a75aa6b6ed5b0373bcbb4e10f`

Previous published state: **303 controls, 3788 mappings, 34 frameworks**
(`sha256-ddab3fdd9676aea366e80e5db476bc6c9275b97975997168ddbf522d39500b3d`, 2026-12-27).

This entry follows its data, which reached `main` in sync commit `3290d80` on 2026-12-27
(from keelgrc-v1 `79dadf8`).

One framework was added: `hitech` (HITECH Act, Subtitle D, 42 U.S.C. 17921 to 17953), with 29
references on 6 controls. Ten are on the existing `breach-notification` control. The other 19 are
on five new controls that map to `hitech` only:

| Control | References |
|---|---|
| `hitech-business-associate-duties` | 4 |
| `hitech-disclosure-limits` | 4 |
| `hitech-ehr-access-and-accounting` | 4 |
| `hitech-marketing-fundraising` | 3 |
| `hitech-phr-breach-notification` | 4 |

**Nothing was removed, renamed or re-pointed.** Every control, framework and clause reference
in the previous state is still published. Zero CSV rows were withdrawn.

### What changed, in total

| | |
|---|---|
| Controls added / removed | 5 / 0 |
| Frameworks added / removed | 1 / 0 |
| Control-framework edges added / removed | 6 / 0 |
| Clause references added to or withdrawn from a framework | 29 / 0 |
| Clause references **re-pointed** | 0 |
| Control **names** changed | 0 |
| Control descriptions changed | 1 |
| Edges (control × framework pairs) | 1217 → 1223 |
| Mappings | 3788 → 3817 |
| CSV rows withdrawn / arrived | 0 / 29 |

### The changed description

`breach-notification` gained a sentence on when an incident counts as discovered. Its retention
sentence now also covers the reason for any delay in giving notice.

---

## 2026-12-27: 303 controls, 3788 mappings, 34 frameworks (NYDFS 23 NYCRR Part 500)

**Version:** `sha256-ddab3fdd9676aea366e80e5db476bc6c9275b97975997168ddbf522d39500b3d`

Previous published state: **301 controls, 3722 mappings, 33 frameworks**
(`sha256-bcebfc824809be27ef7ee89ecdb8f1c41005df43f85d0bacda88b34d24d47a42`, 2026-12-27).

This entry follows its data, which reached `main` in sync commit `28b1d6a` on 2026-12-27
(from keelgrc-v1 `429906e`).

One framework was added: `nydfs-500` (NYDFS Cybersecurity Regulation, 23 NYCRR Part 500 as
amended effective 2023-11-01), with 66 references on 28 controls. Two controls were added for
duties no existing control carried:

| Control | References |
|---|---|
| `nydfs-annual-filing` | 4 |
| `nydfs-incident-notices` | 4 |

**Nothing was removed, renamed or re-pointed.** Every control, framework and clause reference
in the previous state is still published. Zero CSV rows were withdrawn.

### What changed, in total

| | |
|---|---|
| Controls added / removed | 2 / 0 |
| Frameworks added / removed | 1 / 0 |
| Control-framework edges added / removed | 28 / 0 |
| Clause references added to or withdrawn from a framework | 66 / 0 |
| Clause references **re-pointed** | 0 |
| Control **names** changed | 0 |
| Control descriptions changed | 21 |
| Edges (control × framework pairs) | 1189 → 1217 |
| Mappings | 3722 → 3788 |
| CSV rows withdrawn / arrived | 0 / 66 |

### The changed descriptions

Twenty-one descriptions gained text and lost none. The added text states the duties of the
`nydfs-500` references now mapped to them.

---

## 2026-12-27: 301 controls, 3722 mappings, 33 frameworks (GDPR Article 5(1) by principle): **BREAKING**

**Version:** `sha256-bcebfc824809be27ef7ee89ecdb8f1c41005df43f85d0bacda88b34d24d47a42`

Previous published state: **301 controls, 3719 mappings, 33 frameworks**
(`sha256-71dd0c5aa403e3cb568a1c0bdb5a0e96fd5b485c40a83173b28eb44f97836e4f`, 2026-12-21).

This entry follows its data, which reached `main` in sync commit `78613b1` on 2026-12-27
(from keelgrc-v1 `11eba35`).

### Why this is BREAKING, and for whom

- **A consumer of `gdpr`:** the reference `Art.5(1)` was withdrawn and replaced by its six
  points, `Art.5(1)(a)` to `Art.5(1)(f)`. A lookup by `Art.5(1)` now finds nothing.
- **A consumer of any other framework is not affected.** No other framework's references
  moved.

### GDPR Article 5(1)

| Control | Before | Now |
|---|---|---|
| `lawful-basis-determination` | | `Art.5(1)(a)` |
| `personal-data-use-limitation` | | `Art.5(1)(b)` |
| `personal-data-collection-limitation` | | `Art.5(1)(c)` |
| `personal-data-quality` | | `Art.5(1)(d)` |
| `data-retention-disposal` | `Art.5(1)` | `Art.5(1)(e)` |
| `data-classification` | `Art.5(1)` | `Art.5(1)(f)` |
| `child-data-minimization` | `Art.5(1)` | no `gdpr` reference |

The table shows Article 5(1) references only. `lawful-basis-determination` keeps `Art.6(1)` and
`personal-data-use-limitation` keeps `Art.6(4)`.

### What changed, in total

| | |
|---|---|
| Controls added / removed | 0 / 0 |
| Frameworks added / removed | 0 / 0 |
| Control-framework edges added / removed | 2 / 1 |
| Clause references added to or withdrawn from a framework | 6 / 1 |
| Clause references **re-pointed** | 0 |
| Control **names** changed | 0 |
| Control descriptions changed | 5 |
| Edges (control × framework pairs) | 1188 → 1189 |
| Mappings | 3719 → 3722 |
| CSV rows withdrawn / arrived | 3 / 6 |

### The changed descriptions

Five descriptions gained text and lost none: the four controls that gained a principle, and
`data-classification`.

---

## 2026-12-21: 301 controls, 3719 mappings, 33 frameworks (ISO 9001:2026, ISO/IEC 27701:2025): **BREAKING**

**Version:** `sha256-71dd0c5aa403e3cb568a1c0bdb5a0e96fd5b485c40a83173b28eb44f97836e4f`

Previous published state: **301 controls, 3546 mappings, 31 frameworks**
(`sha256-5ad209c2bc4a329698545f12ce0a536f614be63529f25aa425631e84f13b7d1d`, 2026-12-20).

This entry follows its data, which reached `main` in sync commit `2797899` on 2026-12-21
(from keelgrc-v1 `0cc42b4`).

### Why this is BREAKING, and for whom

The rule this file states is that a BREAKING heading means an existing name changed. One
framework name did.

- **A consumer that reads `iso-9001` by name:** the framework key `iso-9001` is unchanged, and
  its name changed from `ISO 9001` to `ISO 9001:2015`. In `crosswalks.csv` the 67 `iso-9001`
  rows carry the new `framework_name`, so a row-level diff shows them withdrawn and re-added.
  Every `iso-9001` clause reference is unchanged.
- **A consumer of any other framework is not affected.** No existing clause reference moved
  or disappeared.

### Two frameworks added

| Framework key | Name | References | Mappings | Controls mapped |
|---|---|---|---|---|
| `iso-9001-2026` | ISO 9001:2026 | 65 | 65 | 41 |
| `iso-27701` | ISO/IEC 27701 | 108 | 108 | 63 |

`iso-9001-2026` publishes beside `iso-9001` (the 2015 edition), which stays as it was.
`iso-27701` covers clauses 4 to 10 and Annex A Tables A.1, A.2 and A.3 of the 2025 edition.
Both map to existing controls; no control was added.

### What changed, in total

| | |
|---|---|
| Controls added / removed | 0 / 0 |
| Frameworks added / removed | 2 / 0 |
| Framework **names** changed | 1 (`iso-9001`) |
| Control-framework edges added / removed | 104 / 0 |
| Clause references added to or withdrawn from a framework | 173 / 0 |
| Clause references **re-pointed** | 0 |
| Control **names** changed | 0 |
| Control descriptions changed | 30 |
| Edges (control × framework pairs) | 1084 → 1188 |
| Mappings | 3546 → 3719 |
| CSV rows withdrawn / arrived | 67 / 240 |

### The changed descriptions

Thirty descriptions changed to carry the duty text of the ISO 9001:2026 and ISO/IEC 27701
requirements now mapped to them. Seventeen only gained text; the other thirteen were also
reworded.

---

## 2026-12-20: 301 controls, 3546 mappings, 31 frameworks (PCI DSS 4.0.1 to requirement level, FedRAMP Consolidated Rules v33): **BREAKING**

**Version:** `sha256-5ad209c2bc4a329698545f12ce0a536f614be63529f25aa425631e84f13b7d1d`

Previous published state: **297 controls, 3351 mappings, 31 frameworks**
(`sha256-d867faeac861860c165f574af76ca8c9dba06af585f903ebb9ea49be86020514`, 2026-12-18).

This entry follows its data, which reached `main` in two sync commits on 2026-12-20:
`032b275` (PCI DSS, from keelgrc-v1 `4f2153d`) and `1bbc899` (FedRAMP v33, from keelgrc-v1
`0f70d19`). The state between them, `sha256-fc11e52643ec4fdcd778576fc46f1af52001ef378b682dbb4dcaa5e599ef0c17`
(301 controls, 3547 mappings), was on `main` for 21 minutes and gets no entry of its own.

### Why this is BREAKING, and for whom

- **A consumer of `pci-dss`:** every PCI DSS reference changed. The 63 section-level
  references (`1.1` through `12.10`) were withdrawn and replaced by the 260 defined
  requirements of PCI DSS 4.0.1 (`1.1.1` and deeper, plus Appendix A1 and A2). A lookup by an
  old reference such as `7.2` now finds nothing.
- **A consumer of `fedramp-rules-2026`:** four references FedRAMP retired in Consolidated
  Rules version 33 were withdrawn, and three it added arrived.
- **A consumer of any other framework is not affected.** No other framework's references
  moved.

### PCI DSS 4.0.1

| | |
|---|---|
| References withdrawn / added | 63 / 260 |
| Mappings | 64 → 260 |
| Controls added | 4 |
| Existing controls that gained a `pci-dss` edge | 5 |

The four new controls carry PCI-only duties:

| Control | References |
|---|---|
| `payment-data-scope-confirmation` | 3 |
| `multi-tenant-customer-isolation` | 4 (Appendix A1.1) |
| `multi-tenant-customer-security-support` | 3 (Appendix A1.2) |
| `legacy-tls-poi-connections` | 3 (Appendix A2) |

Existing controls that gained a `pci-dss` edge: `backups`, `cabling-security`,
`endpoint-security`, `environment-separation`, `test-data-management`.

### FedRAMP Consolidated Rules version 33

| Reference | Change | Control |
|---|---|---|
| `CDS-UTC-AAD` | withdrawn | `fedramp-certification-data-publication` |
| `FRC-CLA-MFR` | withdrawn | `fedramp-certification-application` |
| `FRC-CLA-RFR` | withdrawn | `fedramp-certification-application` |
| `FRC-CSX-MOT` | withdrawn | `fedramp-certification-application` |
| `FRC-CLA-KSI` | added | `fedramp-certification-application` |
| `CDS-TRC-NDA` | added | `fedramp-certification-data-publication` |
| `CDS-TRC-NAA` | added | `fedramp-certification-data-publication` |

### What changed, in total

| | |
|---|---|
| Controls added / removed | 4 / 0 |
| Frameworks added / removed | 0 / 0 |
| Control-framework edges added / removed | 9 / 0 |
| Clause references added to or withdrawn from a framework | 263 / 67 |
| Clause references **re-pointed** | 0 |
| Control **names** changed | 0 |
| Control descriptions changed | 40 |
| Edges (control × framework pairs) | 1075 → 1084 |
| Mappings | 3351 → 3546 |
| CSV rows withdrawn / arrived | 68 / 263 |

### The changed descriptions

Forty descriptions changed: 37 carry the duty text of the PCI DSS requirements now mapped to
them, and three (`fedramp-certification-application`, `fedramp-certification-data-publication`,
`fedramp-security-decision-record`) follow the version 33 rule text. Ten only gained text; the
other thirty were also reworded.

## 2026-12-18: 297 controls, 3351 mappings, 31 frameworks (FedRAMP Class C/D re-pointing): **BREAKING**

**Version:** `sha256-d867faeac861860c165f574af76ca8c9dba06af585f903ebb9ea49be86020514`

Previous published state: **297 controls, 3351 mappings, 31 frameworks**
(`sha256-cde2086cc260260bb5e4c84260d736d3f5589475110441d5d5a794de4877d8aa`, 2026-12-18).

This entry follows its data, which reached `main` in sync commit `f4eb8a0` on 2026-12-18.

Six FedRAMP Rev5 clause references moved to the control whose description states the duty.
Each reference is still published, under the same framework key and spelled the same way,
on a different control. The totals did not move.

### Why this is BREAKING, and for whom

The rule this file states is that a BREAKING heading means an existing clause reference
changed or disappeared. Eleven references disappeared from the control that carried them.

- **A consumer that looks up a FedRAMP Class C or Class D reference by control** (for
  example, `access-control-policy` under `fedramp-rev5-class-c`) gets a shorter list.
- **A consumer that looks up which control carries a reference** gets a different control
  for the six references below.
- **A consumer of any other framework is not affected.** No other framework's references
  moved.

### BREAKING: eleven references re-pointed

| Reference | Framework | Was on | Now on |
|---|---|---|---|
| `AC-2(9)` | `fedramp-rev5-class-c`, `fedramp-rev5-class-d` | `access-control-policy` | `user-lifecycle` |
| `IA-2(5)` | `fedramp-rev5-class-c`, `fedramp-rev5-class-d` | `access-control-policy` | `user-lifecycle` |
| `SI-6` | `fedramp-rev5-class-c`, `fedramp-rev5-class-d` | `data-integrity` | `logging-monitoring` |
| `SI-4(23)` | `fedramp-rev5-class-c`, `fedramp-rev5-class-d` | `endpoint-security` | `malware-protection` |
| `SA-11(2)` | `fedramp-rev5-class-c`, `fedramp-rev5-class-d` | `security-testing-in-development` | `application-security-requirements` |
| `CP-8(4)` | `fedramp-rev5-class-d` | `vendor-management` | `infrastructure-redundancy` |

### What changed, in total

| | |
|---|---|
| Controls added / removed | 0 / 0 |
| Frameworks added / removed | 0 / 0 |
| Control-framework edges added / removed | 0 / 0 |
| Clause references added to or withdrawn from a framework | 0 / 0 |
| Clause references **re-pointed** | 11 |
| Control **names** changed | 0 |
| Control descriptions changed | 4 |
| Edges (control × framework pairs) | 1075 → 1075 |
| Mappings | 3351 → 3351 |
| CSV rows withdrawn / arrived | 11 / 11 |

### The changed descriptions

Four descriptions gained text and lost none: `user-lifecycle`, `logging-monitoring`,
`facility-environmental-controls` and `infrastructure-redundancy`. The added text states the
duties of the references that moved onto them, and for `facility-environmental-controls` the
duty of `PE-15(1)`, which was already mapped there.

## 2026-12-18: 297 controls, 3351 mappings, 31 frameworks (CCPA, FTC Safeguards, CMMC)

**Version:** `sha256-cde2086cc260260bb5e4c84260d736d3f5589475110441d5d5a794de4877d8aa`

Previous published state: **283 controls, 2878 mappings, 27 frameworks**
(`sha256-c539cf5e7ffbfd478b8e838b89499740e2cea058063e443145dd349825647cd3`, 2026-12-14).

This entry follows its data, which reached `main` in five sync commits on 2026-12-18
(`ebbd82c` through `276860d`).

Four frameworks were added: `ccpa` (CCPA / CPRA), `ftc-safeguards` (FTC Safeguards Rule),
`cmmc-l1` (CMMC Level 1) and `cmmc-l2` (CMMC Level 2). Fourteen controls were added, all
`ccpa-*`, for CCPA duties no existing control carried.

**Nothing was removed, renamed, retyped or re-pointed.** Every control key, control name,
framework key, framework display name and clause reference published on 2026-12-14 is still
published, on the same control and spelled the same way. Zero CSV rows were withdrawn. No
clause reference was added to any of the 27 frameworks that were already published.

### What changed, in total

| | |
|---|---|
| Controls added | 14 |
| Controls removed | 0 |
| Frameworks added | 4 |
| Frameworks removed | 0 |
| Control-framework edges added | 86 |
| Control-framework edges **removed entirely** | 0 |
| Clause references added to an existing framework | 0 |
| Clause references **withdrawn** from an existing key | 0 |
| Clause references **re-pointed** | 0 |
| Control **names** changed | 0 |
| Control descriptions changed | 48 |
| Edges (control × framework pairs) | 989 → 1075 |
| Mappings | 2878 → 3351 |
| CSV rows withdrawn / arrived | 0 / 473 |

### The new frameworks

| Framework | Controls mapped | Mappings |
|---|---|---|
| `ccpa` | 15 | 316 |
| `cmmc-l2` | 41 | 111 |
| `ftc-safeguards` | 20 | 30 |
| `cmmc-l1` | 10 | 16 |

### The changed descriptions

47 descriptions gained text and lost none. The added text states duties of the frameworks
the control maps to, mostly the four new ones and the FedRAMP Rev5 classes.

One description, `secure-development`, is shorter. Sentences stating PCI DSS duties whose
references belong to other controls were taken off it, and those duties are now stated on the
controls that carry the references (`data-classification`, `encryption`, `malware-protection`,
`access-control-policy`, `logging-monitoring`, `vulnerability-management`). It also gained one
sentence for the FTC Safeguards Rule. Its existing mappings did not change.

## 2026-12-14: 283 controls, 2878 mappings, 27 frameworks (HIPAA access deadline)

**Version:** `sha256-c539cf5e7ffbfd478b8e838b89499740e2cea058063e443145dd349825647cd3`

Previous published state: **283 controls, 2878 mappings, 27 frameworks**
(`sha256-752948fd6554b8a52b4b63f1fa0cffcf45f2fd101a835ce416e92f1a5ed8ca36`, 2026-12-05).

One control description was reworded. The `individual-rights-requests` description now
notes, after "30 days for a request to see or copy", that the HIPAA Privacy Rule sets 15
calendar days from its 19 July 2027 compliance date. The sentence is an insertion; nothing
that was in the description before was edited or removed.

No control, framework, clause reference or mapping changed, and no other description
changed. `crosswalks.csv` is byte-identical to the 2026-12-05 release, because it does not
carry descriptions. The reworded description is the only reason `meta.version` changed.

## 2026-12-05: 283 controls, 2878 mappings, 27 frameworks (attribution spelling)

**Version:** `sha256-752948fd6554b8a52b4b63f1fa0cffcf45f2fd101a835ce416e92f1a5ed8ca36`

Previous published state: **283 controls, 2878 mappings, 27 frameworks**
(`sha256-eb12428826d9c14ac3cf91d4430e808d7c8162e58bc36889d9222b2894d45e6a`, 2026-12-01).

`meta.attribution` now spells the owner's formal name "NorthStar Systems and Operations, LLC",
with "and" where the 2026-12-01 release had "&". The mappings did not change. That spelling is
the only reason `meta.version` changed. The 2026-12-01 entry below now uses the same spelling,
but its version still names the release that shipped with "&".

## 2026-12-01: 283 controls, 2878 mappings, 27 frameworks (new attribution)

**Version:** `sha256-eb12428826d9c14ac3cf91d4430e808d7c8162e58bc36889d9222b2894d45e6a`

Previous published state: **283 controls, 2878 mappings, 27 frameworks**
(`sha256-93cc6df60db45c423ba9b695651c95b973d23e3ab5fbf22358464ee71dfc7c19`, 2026-10-17).

The dataset is now credited to NorthStar Systems and Operations, LLC, which owns Keel from
2026-11-18. `meta.attribution`, LICENSE and README say so. The mappings did not change. Copies
you already hold keep the attribution they shipped with. The new attribution is the only reason
`meta.version` changed.

## 2026-10-17: 283 controls, 2878 mappings, 27 frameworks

**Version:** `sha256-93cc6df60db45c423ba9b695651c95b973d23e3ab5fbf22358464ee71dfc7c19`

Previous published state: **283 controls, 2878 mappings, 27 frameworks**
(`sha256-a3572f030a60e662b0aa5f8d0ca9c8283c7ca724413e01e3cad2e9375108c793`, 2026-09-26).

This entry and the data it describes reach `main` separately. The data arrived first, in
sync commit `aa98ac3`, and this entry follows it. To see which release you have:

```bash
jq -r '.meta.version' crosswalks.json
```

If that prints `sha256-a3572f03…`, you have the previous release.

**Nothing was removed, renamed, retyped or re-pointed.** Every control key, control name,
framework key, framework display name and clause reference published on 2026-09-26 is still
published, on the same control and spelled the same way. Zero CSV rows were withdrawn.

### What changed, in total

| | |
|---|---|
| Controls added | 0 |
| Controls removed | 0 |
| Frameworks added or removed | 0 |
| Control-framework edges added | 0 |
| Control-framework edges **removed entirely** | 0 |
| Clause references added | 0 |
| Clause references **withdrawn** from an existing key | 0 |
| Clause references **re-pointed** | 0 |
| Control **names** changed | 0 |
| Control descriptions reworded | 1 |
| Edges (control × framework pairs) | 989 → 989 |
| Mappings | 2878 → 2878 |
| CSV rows withdrawn / arrived | 0 / 0 |

No framework moved. All 27 have exactly the mappings they had on 2026-09-26.

### The one reworded description

- `network-security`: one clause of the first passage is edited. It used to say that devices
  connecting are authenticated rather than trusted for being on the wire. It now says that
  each device connecting is uniquely identified and authenticated before the connection is
  established, rather than trusted for being on the wire. No other sentence in that
  description changed, and no other control's description changed.

### Nothing else moved

`meta` has the same eight keys in the same order. All 27 `meta.frameworks` entries are
identical, key and display name. Every control object still has exactly `key`, `name`,
`description`, `crosswalks`, and the controls appear in the same order. The CSV is
byte-identical to the 2026-09-26 release.

---

## 2026-09-26: 283 controls, 2878 mappings, 27 frameworks

**Version:** `sha256-a3572f030a60e662b0aa5f8d0ca9c8283c7ca724413e01e3cad2e9375108c793`

Previous published state: **283 controls, 2869 mappings, 27 frameworks**
(`sha256-dce6c2d4090a9feec4b3b89d38f1b9ac997a6ab0eabf534bc9e3dda0f1a02f88`, 2026-09-19).

This entry and the data it describes reach `main` separately: the data arrives in its own
sync commit and reaches `keelgrc.com/open-data/` in its own deploy, so for a while one of the
three may run ahead of the others. To see which release you have:

```bash
jq -r '.meta.version' crosswalks.json
```

If that prints `sha256-dce6c2d4…`, you have the previous release.

**Nothing was removed, renamed, retyped or re-pointed.** Every control key, control name,
framework key, framework display name and clause reference published on 2026-09-19 is still
published, on the same control and spelled the same way. Zero CSV rows were withdrawn.

### What changed, in total

| | |
|---|---|
| Controls added | 0 |
| Controls removed | 0 |
| Frameworks added or removed | 0 |
| Control-framework edges added | 0 |
| Control-framework edges **removed entirely** | 0 |
| Clause references added | 9 |
| Clause references **withdrawn** from an existing key | 0 |
| Clause references **re-pointed** | 0 |
| Control **names** changed | 0 |
| Control descriptions reworded | 2 |
| Edges (control × framework pairs) | 989 → 989 |
| Mappings | 2869 → 2878 |
| CSV rows withdrawn / arrived | 0 / 9 |

Two frameworks moved. The other 25 have exactly the mappings they had on 2026-09-19.

| Framework key | Was | Now | |
|---|---|---|---|
| `eu-ai-act` | 35 | 43 | +8 |
| `hipaa` | 117 | 118 | +1 |

The number of controls mapping to each is unchanged: `eu-ai-act` 22, `hipaa` 32.

### The nine new references

| Control | Clause references gained |
|---|---|
| `ai-data-governance` | `eu-ai-act` `GEN-2`, `GEN-3`, `GEN-4`, `GEN-5`, `GEN-6`, `GEN-7`, `GEN-8`, `GEN-9` |
| `individual-rights-requests` | `hipaa` `164.502(a)(4)` |

`GEN-2` to `GEN-9` are EU AI Act Article 4a, which Regulation (EU) 2026/1744 inserted: when
special categories of personal data may be processed to detect and correct bias, and under
which conditions. `164.502(a)(4)` covers the disclosures a HIPAA business associate is
required to make.

Both controls already had a key for the framework concerned, which is why the edge count did
not move.

### The two reworded descriptions

Both changes are insertions. No sentence that was in either description on 2026-09-19 was
edited or removed, and no other control's description changed.

- `ai-data-governance`: a passage is appended after the existing text. It asks the
  organization to record whether it relies on Article 4a to process special categories of
  personal data for bias detection and correction, and lists the conditions that processing
  must meet if it does. It says which paragraph applies to whom: 4a(1) to providers of
  high-risk systems, 4a(2) to everyone else and only for the harms it names. It also notes
  that the duty to examine for bias comes from Article 10(2), points (f) and (g), not from
  Article 4a.
- `individual-rights-requests`: a passage is inserted after the sentence about producing
  records the regulator asks for. It states the two disclosures a business associate must
  make under `164.502(a)(4)`: to the Secretary of Health and Human Services for a compliance
  investigation, and to the covered entity, the individual or their designee when an
  individual asks for an electronic copy. It adds that an organization that is not a
  business associate has nothing to do under that sentence.

Array order: the eight `eu-ai-act` references are appended after `HREQ-2`, so every existing
position in that array is unchanged. `164.502(a)(4)` goes in at index 1 of the `hipaa` array
of `individual-rights-requests`, and the nineteen references after it each move down one place.
The reference strings are the same. Only their positions changed.

### Nothing else moved

`meta` has the same eight keys in the same order. All 27 `meta.frameworks` entries are
identical, key and display name. Every control object still has exactly `key`, `name`,
`description`, `crosswalks`, and the controls appear in the same order. The CSV header and
column order are unchanged.

---

## 2026-09-19: 283 controls, 2869 mappings, 27 frameworks

**Version:** `sha256-dce6c2d4090a9feec4b3b89d38f1b9ac997a6ab0eabf534bc9e3dda0f1a02f88`

Previous published state: **283 controls, 2832 mappings, 27 frameworks**
(`sha256-6920b0584aecbb243c5888f8326e99b2f91f43f66b41288e006a530e7a3db307`, 2026-09-18).

**The data for this release arrived before this note.** It reached `main` in `74fa7e6`, and
at the time of writing `main` and `keelgrc.com/open-data/` served
`sha256-dce6c2d4…` byte for byte. This file is written by hand while the dataset arrives in
a separate sync commit and reaches the site in a separate deploy, so an entry and the bytes
it describes can land in either order. Check which release you are holding:

```bash
jq -r '.meta.version' crosswalks.json
```

Anything other than `sha256-dce6c2d4…` predates this release.

**Nothing was removed, renamed, retyped or re-pointed.** Every control key, control name,
framework key, framework display name and clause reference published on 2026-09-18 is still
published, on the same control and spelled the same way. Zero CSV rows were withdrawn.

### What changed, in total

| | |
|---|---|
| Controls added | 0 |
| Controls removed | 0 |
| Frameworks added or removed | 0 |
| Control-framework edges added | 3 |
| Control-framework edges **removed entirely** | 0 |
| Clause references added | 37 |
| Clause references **withdrawn** from an existing key | 0 |
| Clause references **re-pointed** | 0 |
| Control **names** changed | 0 |
| Control descriptions reworded | 11 |
| Edges (control × framework pairs) | 986 → 989 |
| Mappings | 2832 → 2869 |
| CSV rows withdrawn / arrived | 0 / 37 |

Mappings per framework, previously published → now. **Twenty-four of the twenty-seven
frameworks are unchanged**; these three moved, all upward.

| Framework key | Was | Now | |
|---|---|---|---|
| `hipaa` | 93 | 117 | +24 |
| `pipeda` | 92 | 104 | +12 |
| `eu-ai-act` | 34 | 35 | +1 |

Controls mapping to each: `hipaa` 31 → 32, `pipeda` 30 → 31, `eu-ai-act` 21 → 22.

### What this release is: HIPAA and PIPEDA requirements that had no control

Eleven controls gained clause references. The same eleven had their descriptions reworded
to state the duty each now carries, so every reworded description belongs to a control
whose mappings also moved.

| Control | Clause references gained |
|---|---|
| `vendor-management` | `hipaa` `164.502(a)(3)`, `164.502(e)(2)`, `164.504(e)(1)(ii)`, `164.504(e)(1)(iii)`, `164.504(e)(2)`, `164.504(e)(5)`; `pipeda` `7.2(1)`, `7.2(2)`, `7.2(3)` |
| `access-request-fulfillment` | `pipeda` `9(1)`, `9(2.2)(a)`, `9(2.2)(b)`, `9(2.4)(a)`, `9(2.4)(b)`, `9(2.4)(c)`, `9(3)`, `9(5)` |
| `individual-rights-requests` | `hipaa` `164.502(a)(2)`, `164.502(g)(2)`, `164.502(g)(3)`, `164.502(g)(4)`, `164.502(h)`, `164.514(h)(2)` |
| `personal-data-disclosure-authorization` | `hipaa` `164.502(a)(5)(ii)`, `164.502(a)(5)(iii)`, `164.514(d)(3)`, `164.514(d)(4)`, `164.514(d)(5)` |
| `access-control-policy` | `hipaa` `164.502(b)`, `164.514(d)(2)` |
| `risk-assessment` | `hipaa` `164.306(b)`, `164.306(d)` |
| `data-retention-disposal` | `hipaa` `164.502(f)` |
| `internal-audit-program` | `hipaa` `164.306(e)` |
| `privacy-notice` | `hipaa` `164.502(i)` |
| `ai-competence-training` | `eu-ai-act` `GEN-1` |
| `workplace-notices` | `pipeda` `7.3` |

Three of those are **new keys on existing controls**. A consumer that cached
`crosswalks` for `personal-data-disclosure-authorization` and saw no `hipaa` entry will now
see one, and the same holds for `ai-competence-training` under `eu-ai-act` and
`workplace-notices` under `pipeda`. Nothing that returned an array returns anything else.

### How `data-retention-disposal` reads 45 CFR 164.502(f)

The control now carries `164.502(f)`, and its description states that provision as a scope
window rather than as a retention period. The rule requires a covered entity to comply with
the subpart for 50 years after an individual dies, which governs how the records are
handled for as long as they are held. It does not require that they be held. The separate
six-year period at 164.530(j)(2) runs over the documentation an organization keeps about
its own compliance, and it does not reach a patient record either, so neither provision
sets a minimum retention period for a health record.

**No published release of this dataset carried a different reading.** The previous state,
`sha256-6920b058…`, does not map `164.502(f)` at all, and its description of this control
does not mention death.

### Nothing else moved

`meta` carries the same eight keys in the same order. All 27 `meta.frameworks` entries are
identical, key and display name. Every control object still has exactly `key`, `name`,
`description`, `crosswalks`, and the controls appear in the same order. The CSV header and
column order are unchanged.

---

## 2026-09-18: 283 controls, 2832 mappings, 27 frameworks

**Version:** `sha256-6920b0584aecbb243c5888f8326e99b2f91f43f66b41288e006a530e7a3db307`

Previous published state: **283 controls, 2830 mappings, 27 frameworks**
(`sha256-1cfa77bdafc0860e5ee12a7fc331fb0b1a42a16df0f346283eb5ba3109abc53c`, 2026-09-07).

**Backfilled on 2026-09-19.** The release shipped on the date in the heading; this note was
written afterwards.

**Nothing was removed, renamed, retyped or re-pointed.** Zero CSV rows were withdrawn.

### What changed, in total

| | |
|---|---|
| Controls added | 0 |
| Controls removed | 0 |
| Frameworks added or removed | 0 |
| Control-framework edges added | 0 |
| Control-framework edges **removed entirely** | 0 |
| Clause references added | 2 |
| Clause references **withdrawn** from an existing key | 0 |
| Clause references **re-pointed** | 0 |
| Control **names** changed | 0 |
| Control descriptions reworded | 1 |
| Edges (control × framework pairs) | 986 → 986 |
| Mappings | 2830 → 2832 |
| CSV rows withdrawn / arrived | 0 / 2 |

Only `eu-ai-act` moved, 32 → 34 mappings across the same 21 controls. The other 26
frameworks carry exactly what they carried on 2026-09-07.

### What this release is: two EU AI Act prohibited-practice references

`ai-prohibited-practices-screening` gains `eu-ai-act` `PROH-9` and `PROH-10`. Both land on
an `eu-ai-act` key the control already had, which is why the edge count did not move, and
the control's description was reworded to cover them. No other control changed in any way.

### Nothing else moved

`meta` carries the same eight keys in the same order, and the 27 `meta.frameworks` entries
are identical. Every control object still has exactly `key`, `name`, `description`,
`crosswalks`, in the same order. The CSV header and column order are unchanged.

---

## 2026-09-07: 283 controls, 2830 mappings, 27 frameworks

**Version:** `sha256-1cfa77bdafc0860e5ee12a7fc331fb0b1a42a16df0f346283eb5ba3109abc53c`

Previous published state: **283 controls, 2830 mappings, 27 frameworks**
(`sha256-1db863f7bfc33b36245ee20b616a9c590a6f9bef76ca0d0227f793443960e7bb`, 2026-09-06).

**Backfilled on 2026-09-19.** The release shipped on the date in the heading; this note was
written afterwards.

**The three counts in this heading are identical to the release below it, and both headings
are correct.** Five control descriptions were reworded and nothing else in the dataset
changed, so `meta.version` is the only field that separates the two states.

**`crosswalks.csv` is byte-identical across these two versions.** A CSV consumer has
nothing to do with this release. In the JSON, `meta`, every control key, every control name
and every `crosswalks` object are identical; those five descriptions and the version are
the whole difference.

### What changed, in total

| | |
|---|---|
| Controls added | 0 |
| Controls removed | 0 |
| Frameworks added or removed | 0 |
| Control-framework edges added or removed | 0 |
| Clause references added, withdrawn or re-pointed | 0 |
| Control **names** changed | 0 |
| Control descriptions reworded | 5 |
| Edges (control × framework pairs) | 986 → 986 |
| Mappings | 2830 → 2830 |
| CSV rows withdrawn / arrived | 0 / 0 |

### What this release is: the word "path" replaced with "certification type"

Keel's FedRAMP content calls Rev5 and 20x **certification types**. Five control
descriptions still called them paths, which left the dataset using two terms for one
distinction. Only the term changed; the five descriptions are 8 words shorter for it.

| Was | Now | Occurrences |
|---|---|---|
| the Rev5 path | Rev5 | 3 |
| the 20x path | 20x | 2 |
| the path, The path taken | the certification type | 3 |

Across the five descriptions, 8 uses of "path" were removed and none added. Counted over
every description in the dataset, "path" falls from 32 to 24 and "certification type"
rises from 1 to 4. Both counts, run against either version of the file:

```bash
jq -r '[.controls[].description] | join(" ")' crosswalks.json | grep -o '\bpath\b' | wc -l
jq -r '[.controls[].description] | join(" ")' crosswalks.json | grep -o 'certification type' | wc -l
```

That counts the exact word `path`, case-sensitively. Widening the rule moves both endpoints
and leaves the difference at 8: `\bpaths?\b` gives 35 to 27, and adding case-insensitivity
gives 36 to 28, because three unrelated descriptions use "paths" and `malware-protection`
carries an emphatic "EMAIL PATH" that this release did not touch.

The five controls: `fedramp-certification-application`,
`fedramp-certification-package-overview`, `fedramp-certification-data-publication`,
`fedramp-independent-assessment`, `fedramp-security-decision-record`.

If you display or index `description`, the text for those five is not the text you had. If
you read the CSV, or key on anything other than `description`, this release is a no-op.

---

## 2026-09-06: 283 controls, 2830 mappings, 27 frameworks

**Version:** `sha256-1db863f7bfc33b36245ee20b616a9c590a6f9bef76ca0d0227f793443960e7bb`

Previous published state: **274 controls, 1713 mappings, 22 frameworks**
(`sha256-3ff6ed7bc0322f06ed3cf30808ae275f7dfe495a51c9f3b41ccce1dfce5fe1a6`, 2026-08-28).

**Backfilled on 2026-09-19.** The release shipped on the date in the heading; this note was
written afterwards.

**Nothing was removed, renamed, retyped or re-pointed.** Every control key, control name,
framework key, framework display name and clause reference published on 2026-08-28 is still
published, on the same control and spelled the same way. Zero CSV rows were withdrawn.
The mapping count grows by 65% in this release and nothing is lost.

### What changed, in total

| | |
|---|---|
| Controls added | 9 |
| Controls removed | 0 |
| Frameworks added | 5 |
| Frameworks removed | 0 |
| Control-framework edges added | 230 (9 on the new controls, 221 on existing ones) |
| Control-framework edges **removed entirely** | 0 |
| Clause references added | 1117 (107 on the new controls, 1010 on existing ones) |
| Clause references **withdrawn** from an existing key | 0 |
| Clause references **re-pointed** | 0 |
| Control **names** changed | 0 |
| Control descriptions reworded | 7 |
| Edges (control × framework pairs) | 756 → 986 |
| Mappings | 1713 → 2830 |
| CSV rows withdrawn / arrived | 0 / 1117 |

**All 22 frameworks published on 2026-08-28 carry exactly the mappings they carried then.**
Every one of the 1117 new references sits on one of the five new frameworks.

| New framework key | Display name | Mappings | Controls |
|---|---|---|---|
| `fedramp-rev5-class-d` | FedRAMP Rev5 Certification Class D | 410 | 66 |
| `fedramp-rev5-class-c` | FedRAMP Rev5 Certification Class C | 323 | 64 |
| `fedramp-rules-2026` | FedRAMP Consolidated Rules for 2026 | 165 | 23 |
| `fedramp-rev5-class-b` | FedRAMP Rev5 Certification Class B | 156 | 50 |
| `fedramp-20x` | FedRAMP 20x Key Security Indicators | 63 | 27 |

Each Rev5 class is spelled out rather than published as `fedramp-class-c` or similar,
because a consumer reading this dataset on its own has no way to tell a FedRAMP
certification class from an impact level.

### The nine new controls

All nine map to `fedramp-rules-2026` and to nothing else.

| New control key | References |
|---|---|
| `fedramp-certification-application` | 26 |
| `fedramp-certification-data-publication` | 20 |
| `fedramp-ongoing-certification-reporting` | 14 |
| `fedramp-significant-change-notification` | 13 |
| `fedramp-independent-assessment` | 11 |
| `fedramp-security-inbox` | 8 |
| `fedramp-marketplace-listing` | 5 |
| `fedramp-certification-package-overview` | 5 |
| `fedramp-security-decision-record` | 5 |

The other 221 edges are new keys on controls you already have. A consumer that cached
`control.crosswalks` for `mfa` and saw no `fedramp-*` entry will now see several. That is an
addition; nothing that returned an array returns anything else.

**7 control descriptions were reworded**, each on a control that gained FedRAMP references
in this release, to state the duty it now carries: `user-lifecycle` (36 references gained),
`vendor-management` (29), `credential-management` (22), `hr-security` (20), `mfa` (18),
`internal-audit-program` (14), `malware-protection` (7). No key, name or type changed, so
this is not breaking; if you display or index `description`, the text for those seven is
not the text you had.

### Nothing else moved

`meta` carries the same eight keys in the same order, and `meta.frameworks` grows from 22
entries to 27 with the existing 22 unchanged in key, display name and order. Every control
object still has exactly `key`, `name`, `description`, `crosswalks`. The CSV header and
column order are unchanged.

---

## 2026-08-28: 274 controls, 1713 mappings, 22 frameworks

**Version:** `sha256-3ff6ed7bc0322f06ed3cf30808ae275f7dfe495a51c9f3b41ccce1dfce5fe1a6`

Previous published state: **274 controls, 1708 mappings, 22 frameworks**
(`sha256-0a4071e5628b06708f15f2d0c6ba5f4aaba7670096824e6a30042b78c0c24d24`, 2026-08-27).

**Backfilled on 2026-09-19.** The release shipped on the date in the heading; this note was
written afterwards.

**Nothing was removed, renamed, retyped or re-pointed.** Zero CSV rows were withdrawn.

### What changed, in total

| | |
|---|---|
| Controls added | 0 |
| Controls removed | 0 |
| Frameworks added or removed | 0 |
| Control-framework edges added | 0 |
| Control-framework edges **removed entirely** | 0 |
| Clause references added | 5 |
| Clause references **withdrawn** from an existing key | 0 |
| Clause references **re-pointed** | 0 |
| Control **names** changed | 0 |
| Control descriptions reworded | 0 |
| Edges (control × framework pairs) | 756 → 756 |
| Mappings | 1708 → 1713 |
| CSV rows withdrawn / arrived | 0 / 5 |

Only `pipeda` moved, 87 → 92 mappings across the same 30 controls. The other 21 frameworks
carry exactly what they carried on 2026-08-27.

### What this release is: five PIPEDA references that had no control

| Control | Clause references gained |
|---|---|
| `personal-data-collection-limitation` | `pipeda` `4.2.2`, `4.4.2` |
| `security-awareness-training` | `pipeda` `4.2.5` |
| `privacy-choice-consent` | `pipeda` `4.3.5` |
| `grievance-mechanism` | `pipeda` `4.10.1` |

All five land on a `pipeda` key those controls already had, which is why the edge count did
not move. No description, name or type changed anywhere in the dataset, so a consumer that
keys on anything other than the clause list sees five new CSV rows and nothing else.

---

## 2026-08-27: 274 controls, 1708 mappings, 22 frameworks

**Version:** `sha256-0a4071e5628b06708f15f2d0c6ba5f4aaba7670096824e6a30042b78c0c24d24`

Previous published state: **274 controls, 1621 mappings, 21 frameworks**
(`sha256-ca3d7036612697061adace59787e549ad43a8c574b5d727ed22c370687a9b101`, 2026-08-27).

**Backfilled on 2026-09-19.** The release shipped on the date in the heading; this note was
written afterwards.

**Two releases carry the date 2026-08-27**, this one and the entry directly below it. Their
counts differ and their versions differ, so `meta.version` tells them apart where the date
cannot.

**Nothing was removed, renamed, retyped or re-pointed.** Every control key, control name,
clause reference and framework published in `sha256-ca3d7036…` is still published, spelled
the same way. Zero CSV rows were withdrawn.

### What changed, in total

| | |
|---|---|
| Controls added | 0 |
| Controls removed | 0 |
| Frameworks added | 1 |
| Frameworks removed | 0 |
| Control-framework edges added | 30 |
| Control-framework edges **removed entirely** | 0 |
| Clause references added | 87 |
| Clause references **withdrawn** from an existing key | 0 |
| Clause references **re-pointed** | 0 |
| Control **names** changed | 0 |
| Control descriptions reworded | 0 |
| Edges (control × framework pairs) | 726 → 756 |
| Mappings | 1621 → 1708 |
| CSV rows withdrawn / arrived | 0 / 87 |

### What this release is: PIPEDA

| New framework key | Display name | Mappings | Controls |
|---|---|---|---|
| `pipeda` | PIPEDA | 87 | 30 |

**The 21 frameworks published in `sha256-ca3d7036…` are unchanged**, mapping for mapping.
Every one of the 87 new references is on `pipeda`, and all 30 edges are a new `pipeda` key
on a control that already existed. No control was added, renamed or reworded.

Two things change shape for a consumer, both by growing. `meta.frameworks` goes from 21
entries to 22, with the existing 21 identical in key, display name and order. And 30
controls that returned no `pipeda` key from `control.crosswalks` now return one.

`PIPEDA` is the display name, matching Keel's catalog. Keel scores Part 1 and Schedule 1 of
the Act, which is the privacy statute the name refers to; the scope is stated on
`keelgrc.com/frameworks/pipeda/` rather than in this dataset.

### Nothing else moved

`meta` carries the same eight keys in the same order. Every control object still has exactly
`key`, `name`, `description`, `crosswalks`, in the same order. The CSV header and column
order are unchanged.

---

## 2026-08-27 — 274 controls, 1621 mappings, 21 frameworks — **BREAKING**

**Version:** `sha256-ca3d7036612697061adace59787e549ad43a8c574b5d727ed22c370687a9b101`

Previous **published** state: **274 controls, 1621 mappings, 21 frameworks**
(`sha256-af054babc9b9858b4db1f00a02939d469703738591c6344c90c19c081d636ffa`, 2026-08-23).
The entry directly below this one, `sha256-27b58db1…`, never reached `main`; its single
change is carried in this release. Cumulative figures against what you are actually holding
are at the end of this entry.

**This entry landed ahead of the data.** This file is written by hand; the dataset reaches
this repository in a separate sync commit and `keelgrc.com/open-data/` in a separate site
deploy. If `jq -r '.meta.version' crosswalks.json` does not return `sha256-ca3d7036…`, the
copy you are holding predates this entry.

### What changed, in total

| | |
|---|---|
| Controls added | 0 |
| Controls removed | 0 |
| Frameworks added or removed | 0 |
| Control–framework edges added or removed | 0 |
| Clause references added, withdrawn or re-pointed | 0 |
| Control **names** changed | 3 |
| Control descriptions reworded | 27 |
| Edges (control × framework pairs) | 726 → 726 |
| Mappings | 1621 → 1621 |
| CSV rows withdrawn / arrived | 0 / 0 |
| CSV rows whose `control_name` changed | 31 of 1621 |

### Why this is BREAKING, and for whom

Only display text moved. But `control_name` is **column 2 of `crosswalks.csv`**, and 31 of
its 1621 rows now carry a different value.

- **A CSV consumer that joins, pivots, groups or filters on `control_name` breaks**, as
  does anything that pinned a control name as a label or a dictionary key.
- **A JSON consumer keying on `control.key` does not.** No key, type, edge or clause
  reference changed, and every control is present in the same order.

The rule this file states is that a BREAKING heading means an existing key, name, type,
framework key or clause reference changed or disappeared. Names changed, so the flag is on.
Under-declaring is the only direction that costs a consumer anything.

### BREAKING — three control names

| Control key | Was | Now | CSV rows |
|---|---|---|---|
| `child-data-minimization` | Minimised collection in children’s activities | Minimized collection in children’s activities | 8 |
| `childrens-ads-monetization` | Children’s advertising & monetisation controls | Children’s advertising & monetization controls | 19 |
| `special-category-data-handling` | Special category and criminal offence data | Special category and criminal offense data | 4 |

Where those 31 rows sit, by framework:

| Control key | Frameworks |
|---|---|
| `child-data-minimization` | `google-play-families` 5, `apple-kids` 1, `coppa` 1, `gdpr` 1 |
| `childrens-ads-monetization` | `google-play-families` 13, `apple-kids` 3, `amazon-child-directed` 2, `coppa` 1 |
| `special-category-data-handling` | `gdpr` 4 |

### What this release is — US spelling in Keel's own words

Every change is a word-for-word substitution of a British spelling with its US form. No
sentence gained or lost a word: across the 3 names and 27 descriptions there are **32
substitutions**, and every field is the same length in words as before.

| Was | Now | Occurrences |
|---|---|---|
| judgement | judgment | 9 |
| offence / offences | offense / offenses | 8 |
| enquiries | inquiries | 2 |
| enrolment | enrollment | 2 |
| licences | licenses | 2 |
| monetisation | monetization | 2 |
| minimisation, Minimised | minimization, Minimized | 2 |
| prioritised, practised, authorised, analyses, neighbour | prioritized, practiced, authorized, analyzes, neighbor | 5 |

**Clause references and quoted requirement text were deliberately not touched.** ISO and
GDPR are published in British English, so a British spelling inside a quotation of a
standard is correct as published and rewriting it would falsify the quotation. This pass
changed only text written in Keel's own voice. Every `clause_ref` value is byte-identical.

### The 27 descriptions

`ai-biometric-emotion-notice`, `ai-independent-expert-review`, `ai-policy`,
`ai-prohibited-practices-screening`, `breach-notification`, `capacity-management`,
`childrens-ads-monetization`, `childrens-privacy-program`, `data-classification`,
`dpia-process`, `dpo-designation`, `environmental-obligations-register`, `eu-representative`,
`grievance-mechanism`, `hr-security`, `incident-response`, `internal-audit-program`,
`management-system-communication`, `penetration-testing`, `personal-data-use-limitation`,
`privacy-notice`, `security-performance-measurement`, `security-testing-in-development`,
`special-category-data-handling`, `storage-media-management`, `user-lifecycle`,
`web-filtering`.

`crosswalks.csv` does not carry descriptions, so these 27 are invisible to a CSV consumer.

### Cumulative, from the state actually on `main`

Against `sha256-af054bab…` (2026-08-23), this release and the unpublished one below it
together change **3 control names and 28 descriptions**, and **31 of 1621 CSV rows** in
`control_name`. Controls, frameworks, edges, clause references and row identity are
unchanged: 274 / 21 / 726 / 1621.

---

## 2026-08-26 — 274 controls, 1621 mappings, 21 frameworks — additive — **not published here**

**Version:** `sha256-27b58db157d87a6404b8f4485b90540e4712b2db090795a6cf5409add66df5a3`

**This state never reached this repository's `main`.** It was generated and committed in
the producer repo on 2026-08-26 and never published here; why the automated sync did not
publish it is being diagnosed separately. This repository therefore sat at the 2026-08-23
state while a newer one existed, and nothing reported that.

**If you take the dataset from `keelgrc.com/open-data/` rather than from this repository,
you may be holding this state.** The two channels are generated from the same source in the
same run but published by different mechanisms, and when the sync to this repository does
not fire they diverge. That is what happened here, and it is why this entry exists at all —
the change below is real, it is downloadable from the site, and skipping it would leave the
ordered record wrong for half the audience.

Previous published state: `sha256-af054bab…` (2026-08-23).

### What changed, in total

| | |
|---|---|
| Controls added or removed | 0 |
| Frameworks added or removed | 0 |
| Control–framework edges added or removed | 0 |
| Clause references added, withdrawn or re-pointed | 0 |
| Control **names** changed | 0 |
| Control descriptions reworded | 1 |
| `crosswalks.csv` | byte-identical |

One description, on `childrens-social-safety`, re-authored against Google Play's live
Families policy wording after the policy it was written from was replaced:

> **Was:** … Apps whose main focus is chatting with strangers do not target children at all.
>
> **Now:** … Apps whose main focus is chatting with people the user does not know, or
> chatting with people anonymously, do not target children at all.

The clause references on that control did not move.

---

## 2026-08-23 — 274 controls, 1621 mappings, 21 frameworks — **BREAKING**

**Version:** `sha256-af054babc9b9858b4db1f00a02939d469703738591c6344c90c19c081d636ffa`
— the state currently on `main`, commit `aa2cf66`.

**This release renamed two controls and shipped with no changelog entry and no breaking
flag.** It went out on 2026-08-23 and nothing was said. This entry is written after the
fact, on 2026-08-27; it is a correction of the record, not a note filed at the time.

Previous published state: **274 controls, 1621 mappings, 21 frameworks**
(`sha256-438d65c19447e920607cc7a202b7eea552477880bd5c14bf4d8f6229685f3d25`, 2026-08-22,
commit `4bc17b5`) — **which has no entry either; see the stub below it.**

### What changed, in total

| | |
|---|---|
| Controls added | 0 |
| Controls removed | 0 |
| Frameworks added or removed | 0 |
| Control–framework edges added or removed | 0 |
| Clause references added, withdrawn or re-pointed | 0 |
| Control **names** changed | 2 |
| Control descriptions reworded | 4 |
| Edges (control × framework pairs) | 726 → 726 |
| Mappings | 1621 → 1621 |
| CSV rows withdrawn / arrived | 0 / 0 |
| CSV rows whose `control_name` changed | 14 of 1621 |

### BREAKING — two control names changed, unannounced

| Control key | Was | Now | CSV rows |
|---|---|---|---|
| `penetration-testing` | Penetration testing programme | Penetration testing program | 8 |
| `childrens-privacy-program` | Children’s online privacy programme | Children’s online privacy program | 6 |

The 8 `penetration-testing` rows are `cis-controls` 6, `nist-csf` 1, `pci-dss` 1. The 6
`childrens-privacy-program` rows are `amazon-child-directed` 2, `google-play-families` 2,
`apple-kids` 1, `coppa` 1.

By this file's own rule this was breaking on the day it shipped and should have carried the
flag then. A CSV consumer joining on `control_name` for either control broke on 2026-08-23
with no warning and no way to find out from here why. A JSON consumer keying on
`control.key` was unaffected — both keys are unchanged, as is every edge and clause
reference.

### The four descriptions

`information-security-policy`, `penetration-testing`, `security-privacy-officers` and
`childrens-ads-monetization`.

Every change in this release, in the names and the descriptions alike, is the single
substitution `programme`/`programmes` → `program`/`programs`: 2 in the names and 5 across
the four descriptions, with no other word added, removed or reordered.

### Nothing else moved

274 control keys, in the same order. `meta` carries the same eight keys. The 21
`meta.frameworks` entries are identical, key and display name. Every control object still
has exactly `key`, `name`, `description`, `crosswalks`. The CSV header and column order are
unchanged, and no row was added or withdrawn.

---

## 2026-08-22 — 274 controls, 1621 mappings, 21 frameworks — **BREAKING** — write-up outstanding

**Version:** `sha256-438d65c19447e920607cc7a202b7eea552477880bd5c14bf4d8f6229685f3d25`,
commit `4bc17b5`.

**This release has no write-up. This stub exists so the gap is visible rather than
implied.** It is by far the largest change this dataset has had — it more than doubled the
control count — it withdrew a published CSV row, and it went out on 2026-08-22 unannounced.
The counted figures below are derived from the two published files; the narrative of what
the 111 re-pointed edges did is not established here.

Previous published state: **123 controls, 680 mappings, 21 frameworks**
(`sha256-0c4035fb…`, 2026-08-18 — the entry below).

| | |
|---|---|
| Controls added | 151 |
| Controls removed | 0 |
| Frameworks added or removed | 0 |
| Control–framework edges added | 89 |
| Control–framework edges removed | 0 |
| Edges with **changed clause refs** | 111 |
| Control descriptions reworded | 72 |
| Control **names** changed | 0 |
| Edges (control × framework pairs) | 389 → 726 |
| Mappings | 680 → 1621 |
| CSV rows withdrawn / arrived | 1 / 942 |

The one withdrawn row is `product-service-safety`, `iso-9001`, `8.3.5`. The clause was not
dropped from the dataset — it moved to `design-development-outputs` — but a consumer
reading `product-service-safety` → `iso-9001` sees `["8.5.5"]` where it saw
`["8.3.5","8.5.5"]`, which is a value that changed.

To diff it yourself:

```bash
git diff f81f464 4bc17b5 -- crosswalks.csv
```

---

## 2026-08-18 — 123 controls, 680 mappings, 21 frameworks — additive

**Version:** `sha256-0c4035fbf3a780b06f32d1049236fbdb83f06a11d522110101cf1303d4b9a348`

Previous published state: **110 controls, 657 mappings, 21 frameworks**
(`sha256-d1cdf31e736bbe0eb056958b01e473cd98a074772ab1fefb5366d29955d5606a`, 2026-08-17).

**Nothing was removed, renamed, retyped or re-pointed.** Every key that existed still
exists, with the same type; every clause reference published on 2026-08-17 is still
published, on the same control, spelled the same way. **Zero CSV rows were withdrawn.** If
you pinned against the previous version, this release adds rows and adds keys and takes
nothing away — the opposite of the release below it, which is why the check is stated
rather than assumed.

### What changed, in total

| | |
|---|---|
| Controls added | 13 |
| Controls removed | 0 |
| Frameworks added or removed | 0 |
| Control–framework edges **removed entirely** | 0 |
| Clause references **withdrawn** from an existing key | 0 |
| Clause references **re-pointed** | 0 |
| Control–framework edges added | 19 (14 on the new controls, 5 on existing ones) |
| Control descriptions reworded | 7 |
| Control **names** changed | 0 |
| Edges (control × framework pairs) | 370 → 389 |
| Mappings | 657 → 680 |
| CSV rows withdrawn / arrived | 0 / 23 |

Mappings per framework, previously published → now. **Nineteen of the twenty-one
frameworks are byte-for-byte unchanged**; only these two moved, and both only upward.

| Framework key | Was | Now | |
|---|---|---|---|
| `iso-27001` | 36 | 58 | +22 |
| `iso-9001` | 29 | 30 | +1 |

Controls mapping to each: `iso-27001` 29 → 47, `iso-9001` 14 → 15.

### What this release is — ISO/IEC 27001's management clauses

The previous dataset carried **35 ISO/IEC 27001 Annex A references and exactly one
reference to clauses 4–10** — the management-system requirements that establish, run and
improve the ISMS, as opposed to the Annex A control catalogue. Twenty-two of those twenty-three
scored requirements had no control mapped to them. They now all do:

| Clause 4–10 references carried | Was | Now |
|---|---|---|
| ISO/IEC 27001 clauses 4–10 | 1 (`7.3`) | 23 (`4.1`–`10.2`) |
| ISO/IEC 27001 Annex A | 35 | 35 |

Thirteen of the twenty-three were closed by a **new control**, each mapping to one
management-system requirement:

| New control key | Maps to |
|---|---|
| `organizational-context` | `iso-27001` `4.1` |
| `interested-parties-requirements` | `iso-27001` `4.2` |
| `management-system-scope` | `iso-27001` `4.3` |
| `management-system-processes` | `iso-27001` `4.4` |
| `leadership-commitment` | `iso-27001` `5.1` |
| `security-objectives` | `iso-27001` `6.2` |
| `management-system-change-planning` | `iso-27001` `6.3`, `iso-9001` `6.3` |
| `management-system-resources` | `iso-27001` `7.1` |
| `management-system-communication` | `iso-27001` `7.4` |
| `operational-planning-control` | `iso-27001` `8.1` |
| `risk-treatment-plan` | `iso-27001` `8.3` |
| `security-performance-measurement` | `iso-27001` `9.1` |
| `continual-improvement` | `iso-27001` `10.1` |

The remaining nine were closed on controls you already have, by adding a key or a reference
— never by moving one (`7.3` is the twenty-third, and was already carried by
`management-system-awareness`):

| Control | Change |
|---|---|
| `risk-assessment` | gains `iso-27001` → `["6.1","8.2"]` (the key did not exist) |
| `security-privacy-officers` | gains `iso-27001` → `["5.3"]` (the key did not exist) |
| `competence-management` | gains `iso-27001` → `["7.2"]` (the key did not exist) |
| `management-review` | gains `iso-27001` → `["9.3"]` (the key did not exist) |
| `nonconformity-capa` | gains `iso-27001` → `["10.2"]` (the key did not exist) |
| `information-security-policy` | `iso-27001` gains `5.2` |
| `document-control` | `iso-27001` gains `7.5` |
| `internal-audit-program` | `iso-27001` gains `9.2` |

Five of those keys are *new keys on existing controls*: a consumer that cached
`control.crosswalks` for `risk-assessment` and saw no `iso-27001` entry will now see one.
That is an addition, not a change of shape — nothing that returned an array returns
anything else.

**7 control descriptions were reworded**, to state the management-system duty the control
now carries: `information-security-policy`, `risk-assessment`, `security-privacy-officers`,
`competence-management`, `internal-audit-program`, `management-review`,
`nonconformity-capa`. No key, name or type changed, so this is not breaking; but if you
display or index `description`, the text is not the text you had.

### One requirement the last release left uncovered is now covered — by a new control, not a near-miss

The 2026-08-17 entry published a table of requirements that lost their last control and
were deliberately left uncovered. **One of them is covered again: `iso-9001` `6.3`.**

It is not the withdrawn mapping coming back. `change-management` — the control that used to
claim it, and whose subject is IT change control over systems and software — still does not
claim it, and its `iso-9001` key is still absent. `6.3` is now carried by the new
`management-system-change-planning`, whose subject is planned change to the management
system itself. The withdrawal note said this leaf would stay unmapped until such a control
was authored; this is that control.

**Every other requirement in that table is still uncovered**, including `gdpr` `Art.25(1)`.
No mapping in this release points at any of them.

### Nothing else moved

`meta` carries the same eight keys in the same order. The 21 `meta.frameworks` entries are
identical, key and display name. Every control object still has exactly `key`, `name`,
`description`, `crosswalks`. The CSV header and column order are unchanged.

---

## 2026-08-17 — 110 controls, 657 mappings, 21 frameworks — **BREAKING**

**Version:** `sha256-d1cdf31e736bbe0eb056958b01e473cd98a074772ab1fefb5366d29955d5606a`
— the first published state that has one.

Previous published state: **94 controls, 572 mappings, 21 frameworks** (`c6a0277`,
2026-08-14). This entry describes that transition and no other. It is the first entry in
this file, so everything before it is commit history only.

**An earlier draft of this entry described a 100-control / 615-mapping release. No such
release exists.** That state lived only on a pull-request branch and never reached `main`,
so no consumer can be holding it — the digest it carried,
`sha256-8beea155…`, identifies nothing published. The single published step is 94 → 110,
and it is the one described here.

### What changed, in total

| | |
|---|---|
| Controls added | 16 |
| Controls removed | 0 |
| Frameworks added or removed | 0 |
| Control–framework edges **removed entirely** | 22 |
| Control–framework edges **added** | 6 (plus every edge on the 16 new controls) |
| Control–framework edges with **changed clause refs** | 84 |
| Control descriptions reworded | 24 |
| Control **names** changed | 0 |
| Edges (control × framework pairs) | 355 → 370 |
| Mappings | 572 → 657 |
| CSV rows withdrawn / arrived | 124 / 209 |

Mappings per framework, previously published → now. The four frameworks not listed
(`ai-governance-essentials`, `amazon-child-directed`, `apple-kids`, `eu-ai-act`) are
unchanged.

| Framework key | Was | Now | |
|---|---|---|---|
| `cis-controls` | 28 | 37 | +9 |
| `coppa` | 40 | 38 | -2 |
| `esg-essentials` | 54 | 49 | -5 |
| `gdpr` | 31 | 32 | +1 |
| `google-play-families` | 36 | 35 | -1 |
| `hipaa` | 16 | 93 | +77 |
| `iso-27001` | 32 | 36 | +4 |
| `iso-42001` | 35 | 36 | +1 |
| `iso-9001` | 21 | 29 | +8 |
| `nist-800-171` | 20 | 21 | +1 |
| `nist-800-53` | 53 | 58 | +5 |
| `nist-ai-rmf` | 11 | 15 | +4 |
| `nist-csf` | 20 | 18 | -2 |
| `pci-dss` | 27 | 29 | +2 |
| `soc-2` | 33 | 31 | -2 |
| `sox` | 44 | 34 | -10 |
| `us-employment-federal` | 35 | 30 | -5 |

**Seven of the seventeen went down, and that is the point of this release** — see
"Mappings were removed on purpose" below. Do not read a rising count as "nothing was
withdrawn here" either: `iso-27001`, `iso-9001`, `iso-42001` and `nist-800-171` all rose
*and* lost a scored requirement outright.

### BREAKING — 22 keys now return `undefined`, not `[]`

These 22 control–framework edges are **gone from the `crosswalks` map**, not emptied. A
consumer reading `control.crosswalks["gdpr"]` for `risk-assessment` now gets `undefined`,
not `[]`. Code that does `.length` on the result will throw; code that iterates will skip
it. In the CSV, the corresponding rows are simply absent.

The right-hand column is derived, not editorial: it names the control that carries each
withdrawn clause reference **in this release**, or `— nobody` where nothing does.

| Control | Framework | Was | That clause is now on |
|---|---|---|---|
| `risk-assessment` | `iso-27001` | `["A.5.7"]` | `A.5.7` → `vulnerability-management` |
| `risk-assessment` | `nist-csf` | `["ID.RA-01"]` | `ID.RA-01` → `vulnerability-management` |
| `risk-assessment` | `iso-9001` | `["6.1"]` | — nobody (a section header; its leaves `6.1.1`/`6.1.2` are on `risk-opportunity-planning`) |
| `risk-assessment` | `esg-essentials` | `["G.6"]` | — nobody |
| `risk-assessment` | `cis-controls` | `["18"]` | — nobody (a header; `18.1`–`18.5` are on `penetration-testing`) |
| `risk-assessment` | `gdpr` | `["Art.35"]` | — nobody (a header; `Art.35(1)`/`Art.35(7)` are on `dpia-process`) |
| `risk-assessment` | `sox` | `["P6","P7","P9"]` | `P9` → `change-management`; `P6`, `P7` → nobody |
| `malware-protection` | `nist-csf` | `["PR.PS-05"]` | — nobody |
| `change-management` | `iso-9001` | `["6.3"]` | — nobody |
| `security-awareness-training` | `iso-9001` | `["7.2","7.3"]` | `7.2` → `competence-management`; `7.3` → `management-system-awareness` |
| `asset-inventory` | `soc-2` | `["CC6.1"]` | `CC6.1` → `access-control-policy`, `mfa` |
| `data-classification` | `coppa` | `["312.8(b)(2)"]` | `312.8(b)(2)` → `risk-assessment` |
| `secure-development` | `gdpr` | `["Art.25"]` | — nobody (a header; `Art.25(1)` is now uncovered, see below) |
| `data-retention-disposal` | `sox` | `["P13"]` | `P13` → `information-completeness-accuracy` |
| `nonconformity-capa` | `esg-essentials` | `["S.16"]` | `S.16` → `product-service-safety` |
| `customer-requirements` | `esg-essentials` | `["S.7"]` | `S.7` → `stakeholder-engagement` |
| `individual-privacy` | `us-employment-federal` | `["us.privacy.electronic-monitoring"]` | — nobody |
| `fraud-risk-assessment` | `esg-essentials` | `["G.3"]` | `G.3` → `anti-bribery` |
| `ai-system-inventory` | `iso-42001` | `["A.4.2"]` | — nobody |
| `ai-system-inventory` | `eu-ai-act` | `["HOBL-5"]` | `HOBL-5` → `human-oversight`, `ai-monitoring-incidents` |
| `ai-impact-assessment` | `eu-ai-act` | `["HREQ-1"]` | `HREQ-1` → `ai-risk-management` |
| `neutral-age-screen` | `coppa` | `["312.5(c)(8)"]` | `312.5(c)(8)` → `childrens-consent-exceptions` |

### BREAKING — 84 edges re-pointed, and every section header is gone

Eighty-four edges changed their clause refs. This is the large, mechanical half of the diff
and the part most likely to break you.

The previously published dataset contained **83 mappings pointing at a section *header***
— a row with children — across **68 distinct header refs**. It now contains **zero**.

Representative examples:

| Control | Framework | Was | Now |
|---|---|---|---|
| `access-control-policy` | `gdpr` | `["Art.32"]` | `["Art.32(1)"]` |
| `asset-inventory` | `cis-controls` | `["1", "2"]` | `["1.1", "2.1"]` |
| `nonconformity-capa` | `iso-9001` | `["8.7", "10.2"]` | `["8.7.1", "8.7.2", "10.2.1", "10.2.2"]` |
| `encryption` | `hipaa` | `["164.312(a)(1)", "164.312(e)(1)"]` | `["164.312(a)(2)(iv)", "164.312(e)(2)(ii)"]` |
| `ai-risk-management` | `nist-ai-rmf` | `["MAP-4", "MEASURE-1", "MANAGE-1"]` | `["MEASURE-1.1", "MANAGE-1.2", "MANAGE-1.3"]` |
| `individual-privacy` | `gdpr` | `["Art.12", "Art.15", "Art.16", "Art.17", "Art.21"]` | `["Art.12(1)", "Art.12(2)", "Art.15(1)", "Art.16", "Art.17(1)", "Art.21(1)"]` |

**This is breaking for you if you match clause refs as strings.** `"Art.32"` no longer
appears for any control; `"Art.32(1)"` does. If you join this dataset to a framework clause
list, expect the join keys to have moved to a finer grain across GDPR, HIPAA, ISO 9001,
ISO 27001, CIS Controls, NIST SP 800-171, NIST SP 800-53 and NIST AI RMF.

A header is not merely imprecise. In Keel a header row is structural and is not scored, so
an edge aimed at one displays as coverage while contributing nothing to a readiness score —
a claim the product's own numbers contradict. That is why these moved rather than being
left as harmless approximations.

**24 control descriptions were also reworded.** No key, name or type changed, so this is not
breaking; but if you display or index `description`, the text is not the text you had.

### Mappings were removed on purpose — 17 requirements now have no control

Between the two published states, Keel audited the semantic fit of every non-HIPAA edge in
its control library: **598 edges read, 47 judged false and 169 partial**. A false mapping is
the worst kind of defect in this dataset, because it renders as coverage — a green tick
somebody shows an auditor — and no count goes down when you add one.

**Nothing was backfilled to hold the numbers up.** Against the previously published state,
**17 scored requirements lost their last control** and were left uncovered:

| Framework key | Requirements with no control |
|---|---|
| `esg-essentials` | `G.6` |
| `google-play-families` | `families/requirements/bluetooth-cdm` |
| `iso-27001` | `A.5.2` |
| `iso-42001` | `A.4.2` |
| `iso-9001` | `6.3` |
| `nist-800-171` | `3.13.11` |
| `nist-csf` | `PR.PS-05` |
| `soc-2` | `CC1.5`, `CC3.1` |
| `sox` | `P2`, `P6`, `P7` |
| `us-employment-federal` | `us.hiring-onboarding.i9`, `us.leave.pump-act`, `us.privacy.electronic-monitoring`, `us.privacy.polygraph`, `us.wage-hour.recordkeeping` |

(GDPR `Art.25(1)` is uncovered too, but was uncovered in the previous published state as
well — the edge it inherited pointed at the `Art.25` header. Measured against Keel's own
pre-audit library rather than against `c6a0277`, the audit orphaned **18** requirements
across **11** frameworks; 17 across 10 is the number visible from *this* file's history.)

A further **68 header refs** also lost their last mapping. Those are not a coverage loss:
headers are structural and were never scored. Do not add the two numbers.

**A requirement with no honest control is an honest gap, and it is published as one.** If
you are using this dataset to plan coverage, an absent clause is information — it says Keel
does not currently claim to satisfy it. Substituting the nearest-looking control to keep a
percentage up is exactly the defect the audit removed.

### Addition — `meta.version`, the one schema change here, and it is additive

`meta` gains a `version` key. Nothing was removed, renamed or retyped to make room for it;
the other seven keys are byte-for-byte where they were.

```json
"meta": {
  "version": "sha256-d1cdf31e736bbe0eb056958b01e473cd98a074772ab1fefb5366d29955d5606a",
  "name": "Keel compliance crosswalks",
  …
}
```

It is a **content digest** of this exact published document, derived by the generator on
every run. Nobody increments it, so it cannot go stale. Equal versions mean the same data;
a different version means something in the document changed.

**It deliberately carries no order.** A digest cannot tell you whether the copy you hold is
older or newer than another — do not build a staleness check on it. This file is the
ordered record, and every entry from this one forward states its version.

**This release is the first identifiable published state.** The eleven before it have no
version, so a consumer holding one cannot name it from inside the file. That ordering is
worth stating plainly: the field arrives *in* the breaking release rather than after it,
which means the state that removes 22 keys and moves 84 sets of join keys is pinnable, and
every unpinnable state is now behind you.

`crosswalks.csv` is unchanged by this addition and gains no version column — a sixth column
would break every CSV parser to carry a value the JSON already carries.

**Could an added key break you?** Only if you validate this document against a schema that
rejects unknown properties. **This dataset publishes no schema** — there is no JSON Schema,
Frictionless `datapackage.json` or OpenAPI document here or in the producer repo, and the
`## Schema (JSON)` section of [`README.md`](./README.md) is illustrative prose, not a
machine-readable contract. So nothing we ship forbids extra keys. But we cannot see your
validator: if you have written one of your own with `additionalProperties: false`, or a
strict deserializer in a typed language that errors on unknown fields (rather than ignoring
them, which most default to), this addition will fail it. That is the one way a purely
additive change bites, and it is worth thirty seconds of checking rather than an assumption.

### Addition — sixteen new controls

| Control | Crosswalks |
|---|---|
| `credential-management` — Password & credential management | `iso-27001`: `["A.5.17"]`, `pci-dss`: `["8.3"]`, `hipaa`: `["164.308(a)(5)(ii)(D)"]`, `cis-controls`: `["5.2"]`, `nist-800-171`: `["3.5.7"…"3.5.10"]`, `nist-800-53`: `["IA-5", "IA-5(1)"]` |
| `penetration-testing` — Penetration testing programme | `pci-dss`: `["11.4"]`, `cis-controls`: `["18.1"…"18.5"]` |
| `security-privacy-officers` — Named security & privacy officers | `hipaa`: `["164.308(a)(2)", "164.530(a)(2)"]` |
| `disciplinary-process` — Disciplinary & sanctions process | `iso-27001`: `["A.6.4"]`, `hipaa`: `["164.308(a)(1)(ii)(C)", "164.530(e)(2)"]`, `nist-800-53`: `["PS-8"]` |
| `data-segregation` — Segregation of regulated data inside a larger organization | `hipaa`: `["164.308(a)(4)(ii)(A)"]` |
| `endpoint-security` — Workstation & endpoint security | `iso-27001`: `["A.7.7", "A.8.1"]`, `hipaa`: `["164.310(b)", "164.310(c)", "164.312(a)(2)(iii)"]`, `nist-800-53`: `["AC-11", "AC-12"]` |
| `data-integrity` — Data integrity verification | `hipaa`: `["164.312(c)(2)", "164.312(e)(2)(i)"]`, `nist-800-53`: `["SI-7"]` |
| `risk-opportunity-planning` — Risk & opportunity planning | `iso-9001`: `["6.1.1", "6.1.2"]`, `iso-42001`: `["6.1.1"]` |
| `management-system-awareness` — Management-system awareness | `iso-9001`: `["7.3"]`, `iso-27001`: `["7.3"]`, `iso-42001`: `["7.3"]` |
| `records-of-processing` — Record of processing activities (RoPA) | `gdpr`: `["Art.30(1)"]` |
| `dpia-process` — Data protection impact assessment (DPIA) process | `gdpr`: `["Art.35(1)", "Art.35(7)"]` |
| `breach-notification` — Breach assessment & notification | `hipaa`: 12 refs across `164.404`–`164.414` |
| `privacy-notice` — Privacy notice & transparency | `hipaa`: `["164.520(b)"…"164.520(e)", "164.530(i)(4)"]` |
| `individual-rights-requests` — Individual rights request handling | `hipaa`: 14 refs across `164.522`–`164.530` |
| `disclosure-accounting` — Record & accounting of disclosures | `hipaa`: `["164.528(b)", "164.528(c)", "164.528(d)"]` |
| `information-completeness-accuracy` — Completeness & accuracy of information used by controls | `soc-2`: `["CC2.1"]`, `sox`: `["P13"]` |

Adding a control is additive: no existing key changes. Ten of the sixteen carry HIPAA
duties, as that framework went from 16 mappings to 93.

`information-completeness-accuracy` is the one authored by the semantic-fit audit itself.
SOX `P13` previously had three controls claiming it and nothing that performed its duty —
a requirement three times covered and zero times satisfied.

### Diffing this yourself

```bash
git diff HEAD~1 -- crosswalks.csv | grep '^-[^-]'   # every mapping that went away
git diff HEAD~1 -- crosswalks.csv | grep '^+[^+]'   # every mapping that arrived
```

Or, for the requirements nobody covers, join `clause_ref` against the framework's own
requirement list — this dataset publishes only the mappings that exist, so a gap is visible
as an absence rather than as a row.

---

## Before this file existed

This changelog starts on 2026-08-17. Earlier changes are in the commit history; the sync
commits carry the control and mapping counts in their subject lines, and the producer
commit SHA in the body.

```bash
git log --oneline -- crosswalks.json
```

Note that the automated sync (`sync-open-data`, in the producer repo) writes only
`crosswalks.json` and `crosswalks.csv`. It does **not** write this file, so an entry here
is added by hand and a sync can land without one.
