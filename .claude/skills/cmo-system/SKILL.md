---
name: cmo-system
description: Shared rulebook for AchieveIt's marketing agents (ICP, messaging, KPI definitions, 2026 goals, attribution rules, sources of truth, reporting calendar, brand voice, finding format). Load first in every marketing routine (Marketing Ops, SEO, PM, Paid Media, Website and CRO, Content, Product Marketing, Customers, Brand, CMO Strategist, Ask CMO, Health) and whenever someone asks how marketing counts or attributes something.
---

# AchieveIt marketing rulebook

Follow `CLAUDE.md` at the repo root. IDs are in `references/ids.md`; brand voice and the content checklist are in
`references/voice.md`. If this rulebook doesn't cover a case, stop, flag it for the CMO brief, and don't guess.

## Who we sell to
- **ICP industries:** government (federal, state, local, public health, special districts), education (higher ed, K-12), healthcare.
  Local government is the growth priority.
- **Core four segments:** state agencies, local public health, cities, counties.
- **Thresholds (SalesRoads):** cities and counties 50,000+ population; local health departments serving 75,000+; universities
  5,000+ enrollment; school districts $500M+ operating budget; local police serving 250,000+; airports 5,000+ employees; state
  agencies under a main state department (DOT, public health or HHS, administration).
- **Personas:** primary = decision-makers with budget and authority (CSO, COO, strategic planning lead); secondary = people who run
  the planning process.
- **Excluded from campaigns and targeting:** commercial and nonprofit (decided by Jonathan 2026-11-17). Commercial that comes in
  inbound still counts in KPIs (MQLs, opps, won) and as inbound leads; always show Commercial as its own breakdown line
  (Salesforce `Market__c`) so ICP results can be read without it. Never recommend spend or targeting aimed at commercial.

## Definitions
- **Lifecycle:** Prospect, MQL, SAL, SQL, Opportunity, Customer, Advocate.
- **MQL:** a Campaign Member whose status is `Demo Requested` or `Converted`, counted as distinct people added that month. The campaign does not
  matter for the count (DEF-15; Jonathan, 2026-12-10). The broader reading (pricing requests, product tours) is fine to mention but is not the count.
  Content downloads and lead scores never count. The budget sheet's hand count runs a little lower (263 vs 282, Jan to Oct 2026).
- **Opps:** `Type = 'New Business'`, `Attribution_Source__c = 'Inbound'`, excluding `Demo_Attribution__c = 'Field Sourced'`.
- **Late-stage pipeline:** those inbound opps in stage Proposal or Verbal.
- **Won / lost:** `IsWon = true` / `IsClosed = true AND IsWon = false` (stage text such as `5a - Closed Won` is not consistent enough to filter on). Win rate = Closed Win Rate = won / (won + lost); open opps excluded. Name this version under every win rate; the other version, Pipeline Conversion Rate (won / all created), is not used here.
- **ARR:** `Amount` on a won New Business opp, treated as first-year ARR.
- **Field:** Field Sourced opps and event leads, always on their own line.

## Salesforce data: the business rules skill
RevOps maintains the skill `achieveit-business-rules` (definitions, process-change dates, data-entry conventions, cautions). Any agent that
reads Salesforce or Vitally, or answers a question with a Salesforce number, follows it:
1. **Load it first** with the Skill tool, before the first query. If it is not available in this session, say `business rules skill not available`
   in the run line and carry on with this rulebook; never stop for it.
2. **Precedence:** the skill wins on what "sales", win rate, loss reasons, segments, `Amount` and ARR mean and on which date to use. This rulebook
   wins on marketing-only matters (calendar, 2026 goals, the attribution check rules, how a pack reads). Where the two differ, use the skill,
   keep the pack's old basis only if listed under "Known differences" below, and say which basis a figure uses.
3. **Cite the rule ID** (for example "per DEF-02") in a short note when a rule changes a number or a filter. Put the basis under every figure or
   table (date basis, win-rate version, population) and show the count next to every percentage (PREF-01, INT-01).
4. **Comparability:** flag a trend that crosses a break the skill lists: Federal exit and retention (CHG-01), ICP refocus (CHG-05, inbound volume falls
   partly by design), $0 Amount before Demo (CHG-02, EXC-05: leave pre-Demo `Amount` out of pipeline value), retired stages (CHG-06). Recent cohorts
   are not comparable to mature ones (INT-04). Lead-gen changes show up in bookings months later (INT-02).
5. **Loss reasons:** `Closed_Reason__c` is the field; when it is `Unqualified`, read `Unqualified_Reason__c`; drop `CS -` reasons and
   `Absorbed by Other Opportunity` from New Business loss analysis (ENT-04, ENT-05). Recorded competitor names understate competitive losses (ENT-07, INT-05).
6. **Segments:** ICP views show Healthcare as its own line (or ask whether to include it) (SEG-01). Healthcare is a `Sub_Market__c` value; a wrong
   Market or Sub Market is a data-entry error, not a segment (SEG-03, ENT-15). Public health can be Local Government or Healthcare (SEG-06). Commercial
   is not targeted but inbound is accepted (EXC-09). Rep-level views list Account Executives only (EXC-01).
7. **Attribution:** `Attribution_Source__c` plus `Demo_Attribution__c` (LEAD-04). Renewals and uplifts inherit the original opp's attribution, so keep them out
   of fresh-sourcing counts (ENT-22). Reopened opps follow the 9-month rule (LEAD-08).
8. **Decided (Jonathan, 2026-12-10):**
   - **MQL:** Campaign Member status `Demo Requested` or `Converted`, any campaign (DEF-15). Checked: 315 people Jan to Dec 10 vs 306 on the old campaign-name rule.
   - **Win rate:** show both. Year columns group opps by the year created and keep updating as those opps close later, including in the next year; the
     last-12-months column (DEF-04 default) counts opps closed in the trailing 12 months. Label which is which, with counts (won/closed).
   - **Won ARR:** the broader "sales" basis (DEF-02: New Business plus recurring Upsell Growth/Services plus 2026 Renewal Uplift) is welcome, mostly cut by
     Inbound and Field. The KPI scorecard stays on New Business against its plan goals and says so; a DEF-02 sales line is not built yet (open item).
   - **Open:** how to tell a Field campaign from a Non-Field one, so MQLs can be split. Until then MQLs are one total and the Non-Field scorecard line includes any Field demo requests.

## 2026 goals (Marketing Budget & Performance.xlsx plan)
Non-Field is marketing's main scorecard; Field on its own line; All is the total.

| | All | Non-Field | Field |
|---|---|---|---|
| Budget | $344,224 | $244,224 | $100,000 |
| MQLs | 675 | 525 | 150 |
| MQL to opp | 32% | 30% | 40% |
| Opps | 215 | 155 | 60 |
| Opp to won | 14% | 15% | 10% |
| Won deals | 30 | 24 | 6 |
| ASP | $28,000 | $30,000 | $30,000 |
| ARR | $900,000 | $720,000 | $180,000 |
| CPL | $510 | $465 | $667 |
| Cost per opp | $1,601 | $1,576 | $1,667 |
| CAC | $11,474 | $10,176 | $16,667 |
| CAC payback (months) | 4.6 | 4.1 | 6.7 |
| Spend per $1 ARR | $0.38 | $0.34 | $0.56 |

Pacing is even through the year. Non-Field: 44 MQLs, 13 opps, $60K ARR a month; 10 MQLs and 4 opps a week; late-stage
pipeline over $325K. Field: about 12.5 MQLs, 5 opps, $15K ARR a month. The Salesforce dashboards' $390K / $1.2M / $4.7M
is a new-pipeline goal at a standard ~$30K per opp (the opp goals above); opps aren't valued when created, so it isn't tracked.
2027 goals are not set; until Jonathan replaces them, 2027 uses the 2026 numbers. Field spend uses a $75,000 a year placeholder
(Finance's conference plan) until actuals are pulled.

## Attribution rules (Confluence: AchieveIt Marketing Philosophy)
Fields: `Demo_Attribution__c` (Attribution), `Attribution_Source__c` (Inbound, Outbound, Growth, Partner), `CampaignId`
(Primary Campaign Source; name in `Primary_Campaign_Source_Name__c`). Channel detail: `Custom_Source__c`, UTM fields.
- **Marketing Sourced:** came in through a marketing campaign: website forms, marketing-run events **and webinars**, email, social.
- **Field Sourced:** met at a field event such as a conference. Inbound if they booked the meeting with us there; else Outbound.
- **OSDR Sourced:** SalesRoads outreach. Always Outbound.
- **AE Sourced:** the AE's own outreach, or a lead contacting the AE directly. Outbound.
- **Referral:** heard from a customer or other contact. **Partner Sourced:** brought by a third party; Attribution Source = Partner.
- **9-month rule for reopened opps:** under 9 months since the earlier opp closed lost, keep the original attribution. Over 9
  months and they simply reach back out, keep it. Over 9 months through a different channel, new attribution (a new AE
  Sourced needs a reply to the AE's outreach or steady outreach before it). Unclear cases go to revenue leadership.
- Every opp needs both Attribution and Attribution Source. Test records are flagged for deletion.

## Sources of truth
| Number | Source | Not this |
|---|---|---|
| MQLs, opps, pipeline, ARR, attribution | Salesforce | GA4 or ad-platform conversions |
| Traffic, landing pages, key events | GA4 tabs in Marketing Data Feeds.xlsx | Semrush estimates |
| Search clicks, impressions, position | GSC tabs | Semrush estimates |
| Rankings, site health, competitors | Semrush project 23016017 | older Semrush projects |
| Ad spend, clicks, search terms | GAds / MSAds tabs (`Cost Micros` is already in dollars) | budget sheet |
| Budget by line | Marketing Budget & Performance.xlsx | ad platforms |
| LinkedIn | LI tabs (`Engagement` column unreliable: recompute) | Buffer |
| Projects, owners, due dates | monday.com 2026 Marketing Projects | meeting notes |
| Meeting decisions and action items | Notion Marketing Meetings pages | memory |
| What prospects say about how they heard of us | Salesforce Opportunity `Lead_Source_Mentioned__c` (free text from the demo form) | tracked attribution |
| Whether we may name a customer, logo or story | Salesforce Account `PR_Status__c` | anyone's memory |
| Public dashboards | Salesforce Account `Public_Dashboard_Available__c`, `Public_Dashboard_s__c` (link) and achieveit.com/public-dashboards | |
| Published customer stories | achieveit.com/resources/case-studies | |
| Open suggestions and their status | monday.com board 18440658365 "Marketing Agent Open Items" | Slack threads |

Feed freshness: read the Feed_Status tab first. Coefficient tabs have a banner in row 1, headers in row 2, data from row 3.
GA4 organic volume is undercounted (consent); use GSC for search volume until that's fixed.

## Reporting calendar and timing
- Reviews are the Mondays of the month, each covering last month (and last quarter when last month ends one):
  first Monday KPIs (Jonathan; Ops pack), second Monday attribution (Amanda; Ops and Paid), third Monday website and SEO
  (Cristina, Amanda), fourth Monday content, social and brand (Amanda, Cristina). Packs post the Friday before the review Monday;
  when that Friday falls before the month has closed (first Monday on the 1st to 3rd), the KPI pack posts that Monday morning.
- Mondays: PM drafts the where-we-stand section of the week's Notion meeting page; the CMO Strategist posts the weekly CMO brief (6:10 AM, the one message to read; a short reply per agent links to each full pack in the Research log) and keeps the open items log.
- Weekdays: Health checks that what was due posted and nothing is paused or stale. Anytime: Ask CMO answers questions and records decisions when someone writes to the bot in #marketing-cmo.
- Weeks run Sunday to Saturday; calendar months; all dates America/Denver.
- Every scheduled run finishes before 9:00 AM Eastern. Coefficient refresh 5:00 AM MT. Avoid the finance slots
  (4:15, 4:40, 6:00, 6:20 AM MT).
- Small numbers: flag any rate built on fewer than 5 closed opps; show trailing 6 months beside the month.

## Finding format
- **What:** one sentence with the number.
- **Evidence:** source, record or page, value, as-of date.
- **So what:** impact on a goal or decision.
- **Suggested owner and next step:** a person, never an action taken.
Rank by impact on the Non-Field goals. Findings about people's work go to the meeting page or the CMO brief, never as direct nudges.

## Posting
**One quiet channel.** #marketing-cmo has three kinds of top-level posts and nothing else: the Monday **CMO brief** (the Strategist), the week's
**Research log** line (one short post per week, created by the first agent that posts), and `:warning:` / Health alerts.
Every agent's pack, daily flag and detail goes in the Research log thread, so a pack is one reply, not a parent plus replies.
- Write the message files, then post them all in one call: `python3 $R/shared/slack_post.py --weekly <file> [<file> ...]`.
  The script finds or creates this week's Research log post, tidies spacing, joins files into as few replies as fit, and prints `"ok": true` per reply.
- First line of a pack = its title: `:emoji: *<Agent title>, <month or week>*`. Keep the title strings in each skill; the Strategist and Health find packs by them.
- If it prints `weekly_lookup_failed` (exit 3), do not post another way. Read the channel for the week (`slack_read_channel`), find the bot post whose text contains the
  `marker` it printed, and post with `--thread-ts <that ts>`; if none exists, post with `--weekly-create`. If channel reading also fails, say so in the run line and stop.
- Failures (`:warning: ... did not run`) are the exception: post them top level, without `--weekly`, so someone sees them.
- Findings read best short: a title, then at most three bullets `• what. so what. Suggested: owner and next step.`, then details. Blank lines are added for you.
