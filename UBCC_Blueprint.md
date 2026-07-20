# Ultimate Business Command Center (UBCC)
## Complete Build Blueprint — v2.0 (AgentMate OS Integrated)

**Target Market:** Med spas · Dental offices · Chiropractors · Physical therapy · Weight loss clinics · IV therapy · Real estate agents · Insurance agents · Coaches · Consultants · Contractors · Gyms · Aesthetic clinics

**Stack:** Lovable · GoHighLevel · ChatGPT · Gemini · NotebookLM · Notta · Make.com

> **Design reference:** AgentMate OS (agentmate-cockpit-demo.netlify.app) — patterns and UI concepts adapted and rebranded for UBCC.

---

## 1. System Architecture

```
┌─────────────────────────────────────────────────────────────────────┐
│                  UBCC — Ultimate Business Command Center             │
│           UBCC AI Command Center (replaces Agent OS)                │
│           Lovable frontend · Dark navy + gold theme                 │
└─────────────────────────┬───────────────────────────────────────────┘
                          │
       ┌──────────────────┼──────────────────┐
       ▼                  ▼                  ▼
┌─────────────┐  ┌──────────────────┐  ┌──────────────┐
│GoHighLevel  │  │ AI Engine        │  │ Knowledge    │
│(GHL)        │  │ChatGPT + Gemini  │  │NotebookLM    │
│• CRM        │  │• Email drafts    │  │• Client SOPs │
│• Pipelines  │  │• SMS messages    │  │• FAQs        │
│• Email/SMS  │  │• Social content  │  │• Chatbot     │
│• Automation │  │• Lead responses  │  │  training    │
│• Booking    │  │• Mission console │  │              │
└─────────────┘  └──────────────────┘  └──────────────┘
       │                  │                  │
       └──────────────────┼──────────────────┘
                          ▼
                ┌──────────────────┐
                │      Notta       │
                │ Meeting → Notes  │
                │ → Action Items   │
                └──────────────────┘
```

---

## 2. UBCC Modules (Sidebar Navigation)

| # | Module | Powered By | AgentMate OS Equivalent |
|---|--------|------------|------------------------|
| 01 | Dashboard | Lovable + GHL | Dashboard |
| 02 | Lead Command | GHL + ChatGPT | Customers |
| 03 | Revenue | GHL + Stripe | Revenue |
| 04 | Marketing Engine | GHL + ChatGPT | — |
| 05 | Integrations | All tools | Integrations |
| 06 | AI Command Center | ChatGPT + Gemini | Agent OS (9 tabs) |
| — | Recipes | Lovable | Recipes (SOON) |

---

## 3. Lovable Build Prompt (Full — Paste Directly Into Lovable)

```
Build a professional SaaS dashboard called "UBCC — Ultimate Business Command Center."
This is modeled after a cockpit-style operating system for business owners.

════════════════════════════
BRAND & VISUAL IDENTITY
════════════════════════════
App name: UBCC
Tagline: "Your AI-Powered Business Hub"
Logo: "UBCC" monogram in top-left sidebar with version badge "V1.0 // ACTIVE"

COLOR SYSTEM (default dark theme):
- Background: #080D14 (deep dark navy)
- Sidebar bg: #0A1020
- Card bg: #0E1627
- Card border: 1px solid #1A2540
- Primary accent: #F59E0B (gold/amber) — buttons, active states
- Secondary accent: #06B6D4 (cyan/teal) — live indicators, data highlights
- Success: #10B981 (green) — connected, online, done
- Warning: #F59E0B (amber) — stale, pending
- Danger: #EF4444 (red) — offline, overdue
- Text primary: #F1F5F9
- Text secondary: #64748B
- Monospace font: JetBrains Mono or similar — for data, codes, terminal sections
- Heading font: Inter or similar clean sans-serif

STATUS INDICATOR:
- Top of sidebar: green dot + "SYSTEMS ONLINE" in small caps
- Below logo: version badge in muted text

THEME SWITCHER:
- Top bar of AI Command Center page has a pill-row of theme chips:
  DARK (default) · GOLD · MINIMAL · PROFESSIONAL
- Clicking a chip changes the accent color scheme live

════════════════════════════
LAYOUT
════════════════════════════
- Fixed left sidebar: 220px wide, #0A1020, never scrolls
- Top bar: white/dark strip — shows greeting, current date+time (live), flame icon + day streak number, notification bell
- Main content area: #080D14 background, full scrollable
- All cards: rounded-lg (radius 12px), #0E1627, 1px border #1A2540
- Mobile responsive with hamburger sidebar collapse

════════════════════════════
SIDEBAR NAVIGATION
════════════════════════════
Each item has an icon + number prefix:
01  🏠  Dashboard
02  🎯  Lead Command
03  $   Revenue
04  📧  Marketing Engine
05  ⚡  Integrations
06  🤖  AI Command Center
    ▸   Recipes  [SOON — muted chip]

Active item: amber left border + amber text
Hover: subtle highlight

════════════════════════════
PAGE 01 — DASHBOARD
════════════════════════════
TOP SECTION:
- Large greeting: "Good morning, [Business Name]" with flame emoji
- Date + live clock: "Monday, July 20, 2026  15:05:22"
- Flame icon + "1" + "DAY STREAK" badge (top right corner, gold circle)

KPI CARDS ROW (4 cards):
Each card has: icon, label in small caps, large value, trend label, sparkline chart bottom-right
1. NEW LEADS TODAY — number — "vs yesterday ↑"
2. EMAILS SENT — number — "this week"
3. REVENUE THIS MONTH — dollar — "vs last month %"
4. ACTIVE CLIENTS — number — "across all stages"
Card status dot (top-right of each card): cyan = live data, red = no data connected

TODAY'S STRIKE PANEL (full-width card below KPIs):
- Header: "⊙ TODAY'S STRIKE  [X IN QUEUE]" left, date right
- Label: "QUICK STRIKE"
- Large title: [Today's top priority task]
- Description: one-line summary
- Time estimate: "~30m"
- 3 buttons right-aligned: "🔒 LOCK IN" (amber) | "✓ DONE" (green outline) | "⟳ SNOOZE"
- When done: replace with "All strikes cleared. Take the win." in cyan
- NEXT IN QUEUE: numbered list of 3 tasks below with time estimates

COMMAND BOX (left, below strike):
- Header: "▸ COMMAND ●" (live dot)
- Quick chips: "Focus priorities" | "Revenue scan" | "Stalled leads" | "Chase payments"
- Input: "> ask anything..."

STALE LEADS PANEL (right, beside command box):
- Header: "⚠ STALE LEADS  [N ALERTS]" with alert count chip
- List of stalled leads: name, last contact days ago (e.g. "45d →"), click → goes to Lead Command
- Color-coded: red = 30+ days, yellow = 14-29 days

QUICK WINS (below, left half):
- Header: "⚡ QUICK WINS  [N AVAILABLE]"
- List: task name, one-line description, time estimate (clock icon)

ACTIVITY FEED (below, right half):
- Header: "● ACTIVITY FEED  LIVE" (red dot + LIVE badge)
- Live log: "New lead added — [Name]", "AI email sent", "Meeting notes processed", "Appointment booked"
- Each row has type icon, text, timestamp (e.g. "3m ago" / "SAMPLE" badge if demo)

BOTTOM MINI-LINKS ROW:
3 equal cards linking to main sections:
- Lead Command — "Pipeline board — track all leads →"
- Revenue — "Revenue milestones and product ladder →"
- AI Center — "Your AI crew and tools →"

════════════════════════════
PAGE 02 — LEAD COMMAND
════════════════════════════
HEADER: "Lead Command" + flame badge + count
Subtitle: "[N] total — [N] active, [N] stale  [live clock]"
Buttons: "⟳ RESCAN" | "+ NEW LEAD" (amber)

LEAD TEMPERATURE FILTER BAR:
Pill buttons: ALL | 🔥 HOT | ☀ WARM | ❄ COLD
Each shows count in badge

KANBAN PIPELINE BOARD:
Columns: NEW LEAD · CONTACTED · QUALIFIED · PROPOSAL SENT · WON · LOST
Each column has count badge and color dot
Cards show: name, phone, service interested, source, days since last contact
Card color-coded border: green = recent, yellow = 7-14d, red = 14+ days old (stale)
Each card has "AI Follow-Up" amber button

NURTURE OPPORTUNITIES SECTION (below kanban):
Header: "🎯 NURTURE OPPORTUNITIES — Actionable AI suggestions per lead"
Filter: ALL | HOT | WARM | COLD
List rows: avatar circle (fire=hot, sun=warm, snowflake=cold), name, LTV/value badge, products/services, AI suggestion in cyan text (e.g. "Ready to upsell premium package."), email icon button, arrow button
Clicking email icon → opens modal with AI-drafted email (from ChatGPT Prompt 1)

STALE LEADS ALERT:
Same as dashboard stale panel, shown here as a collapsible card at top of page if any leads are 14+ days old

════════════════════════════
PAGE 03 — REVENUE
════════════════════════════
HEADER: "Revenue  🔥 1d"
Subtitle: "Live from GHL + Stripe"

PLATFORM KPI CARDS (4):
- GHL Revenue: $[X] with % vs last month
- Stripe MRR: $[X] with % vs last month
- Outstanding: $[X] with "N unpaid invoices" in red
- Projected (30d): $[X]
Each has sparkline

MRR MILESTONES LADDER (left panel):
Header: "🎯 REVENUE MILESTONES"
Subtitle: "Current: $[X]/mo"
Ladder list with amount chips:
  $1K  Basic expenses covered  ✓ (strikethrough + check)
  $3K  Part-time replacement  ✓
  $5K  Full-time viability  [progress bar if current]
  $10K  Hire first team member
  $25K  Scale marketing budget
  $50K  Financial freedom tier
  $100K  Empire mode
Current milestone highlighted with progress bar + % complete

COMBINED REVENUE CHART (right panel):
Header: "COMBINED REVENUE — 6-month trend across all platforms"
Line chart in cyan, interactive hover tooltip showing month + $amount
Y-axis: dollar amounts, X-axis: months

SERVICE/PRODUCT LADDER (below):
Header: "PRODUCT LADDER — Price tiers, gaps show opportunities"
Horizontal bar chart:
  Starter Service (low price) — short bar
  Core Package — medium bar
  Premium Package — medium-long bar
  VIP / High-Ticket — long bar (amber/gold)
  Retainer — longest bar (highlighted)
Legend: ACTIVE (cyan) | PLANNED (muted) | GAP (red dot)

════════════════════════════
PAGE 04 — MARKETING ENGINE
════════════════════════════
HEADER: "Marketing Engine"
Two tabs: 📧 Email Campaigns | 💬 SMS Campaigns

CAMPAIGN LIST TABLE:
Columns: Name, Status (draft/active/sent badge), Open Rate, Click Rate, AI-Generated (yes/no badge), Sent Date
"+ NEW CAMPAIGN" amber button

TEMPLATE LIBRARY (grid):
6 template cards:
  New Lead Welcome | Appointment Reminder | Review Request
  Re-engagement | Holiday Promo | Service Announcement
Each card: template name, description, "Edit with AI ✦" button (amber)

AI QUICK-WRITE PANEL (right sidebar):
Header: "⚡ QUICK WRITE"
Dropdown: Email | SMS | Social Post | Ad Copy
Inputs appear per type
"Generate" amber button
Output box with "Copy" and "Save to GHL" buttons

════════════════════════════
PAGE 05 — INTEGRATIONS
════════════════════════════
HEADER: "Integrations  [N/N] LIVE"
Subtitle: "[N]% OPERATIONAL" badge right-aligned

CONNECTION STATUS BAR:
Full-width colored bar divided into segments per integration
Each segment labeled: GHL | ChatGPT | Gemini | Notta | NotebookLM | Make.com
Color: cyan = connected, red = offline, gray = not set up yet
Text: "[N]% OPERATIONAL" right of bar

PHASE NOTICE BANNER:
"⚡ PHASE 3 — Save your API keys. Live data will replace sample data when integrations go active."

INTEGRATION CARDS GRID (2 columns):
Each card has: logo icon, name, description, capability tags, API key field (masked ••••••••), UPDATE KEY button, DISCONNECT button (red outline)
Status badge top-right: LIVE (cyan dot) or OFFLINE (muted)

Cards:
1. GoHighLevel — "CRM, funnels, pipelines, white-label ops" — LIVE/OFFLINE
   Tags: Contact sync | Funnel analytics | Booking alerts | Membership data
2. ChatGPT — "AI writing, email drafts, SMS, content generation" — LIVE/OFFLINE
   Tags: Email writer | SMS drafts | Social copy | Ad copy
3. Gemini — "Research, competitor analysis, content strategy" — LIVE/OFFLINE
   Tags: Research | Content calendar | Business analysis
4. Notta — "Meeting transcription and action items" — LIVE/OFFLINE
   Tags: Auto-transcribe | Action items | Follow-up drafts
5. NotebookLM — "Knowledge base and AI chatbot training" — LIVE/OFFLINE
   Tags: Client FAQs | SOP library | Chatbot brain
6. Make.com — "Automation flows connecting all tools" — LIVE/OFFLINE
   Tags: Lead automation | Notta → GHL | Social posting

════════════════════════════
PAGE 06 — AI COMMAND CENTER
════════════════════════════
HEADER ROW:
- Title: "AI Command Center"
- System score badge: "● SYSTEM [N]/100 STRONG" (green dot)
- "synced [X] ago" timestamp
- Theme pill row: DARK | GOLD | MINIMAL | PROFESSIONAL (clicking changes theme)
- "⟳ SYNC" button

SUB-TABS (horizontal tab bar):
📊 OVERVIEW  |  ▸ CONSOLE  |  💰 MONEY RADAR  |  💡 IDEAS  |  🧠 BRAIN  |  🌐 GALAXY  |  🎨 STUDIO  |  📋 BOARD  |  🚀 TOOLS

────────────────────────────
TAB: OVERVIEW
────────────────────────────
TODAY AT A GLANCE (toggle: 7D | 28D):
Hero line: "Your AI system has [logged N actions and surfaced N opportunities] in the last 28 days."
Sub-line in amber: "$[X] pipeline value spotted via lead radar"

3 METRIC CARDS:
- LEADS CONTACTED: number, "AI follow-ups / 28d", sparkline (teal)
- AI ACTIONS TAKEN: number, "emails + SMS sent / 28d", sparkline (purple)
- CLIENT ACTIVITY: number, "actions + briefings / 28d", sparkline (green)

AI AGENT CARD — "UBCC Agent":
- Header: "UBCC Agent  [MODEL BADGE]  ● ONLINE" (green dot)
- Subtitle: "AUTONOMOUS EXECUTION + RESEARCH"
- 3 sub-panels: GATEWAY (● running) | LIVE ACTIVITY (● Idle · listening) | CHANNELS (● N connected)
- Description: "Autonomous mode: UBCC Agent reasons over a mission, drafts the steps, and waits for your confirm before it fires."

SYS.TELEMETRY PANEL (right):
Label: [ SYS.TELEMETRY ] SECONDARY
Grid of 8 stats:
  ACTIVE TOOLS / API CALLS TODAY
  LAST SYNC / GATEWAY
  ACTIVE PROMPTS / CRON JOBS
  MEMORIES / CHANNELS
Below: CHANNELS list with CONNECTED/DISCONNECTED status per tool

AGENT DIGEST · OPERATIONAL JOURNAL:
"Every AI action and briefing in one place, so nothing slips while you're away."
Log entries tagged BUILD or BRIEFING with dates, short description, "▸ DO THIS" button

────────────────────────────
TAB: CONSOLE
────────────────────────────
HEADER: "▸ LET ME DO THAT · CONSOLE  ● LIVE · UBCC-AGENT"

AGENT SWITCHER (3 tabs):
UBCC AGENT ● | CHATGPT ● | GEMINI ●

SAFE MODE TOGGLE:
"🛡 SAFE MODE ON — Runs after you confirm · tap to disarm"

QUICK MISSIONS (chip row):
"📧 Draft campaign email"
"👥 Re-engage cold leads"
"📱 Write SMS sequence"
"💰 Today's revenue moves"
"🎨 Create social post"
"🎯 What to focus on"

MISSION INPUT:
"> Describe a mission for your AI agent..."
Send button (cyan arrow)

Output panel below: shows drafted steps, awaiting confirm button

────────────────────────────
TAB: MONEY RADAR
────────────────────────────
HEADER: "MONEY RADAR — AI-spotted revenue opportunities"

OPPORTUNITY LIST:
Each row: opportunity title, description, estimated value (amber, right-aligned), source tag (GHL PIPELINE / COLD LEADS / MARKETING), priority badge (HIGH/MEDIUM), "▸ DO THIS" button

Sample rows adapted for UBCC clients:
- "Re-engage [N] cold leads from last 60 days" — $[X] estimated — COLD LEADS — HIGH
- "Send upsell offer to [N] current clients" — $[X] estimated — GHL PIPELINE — HIGH
- "Reactivate [N] appointment no-shows" — $[X] estimated — GHL PIPELINE — MEDIUM
- "Follow up on [N] unsent proposals" — $[X] estimated — MARKETING — MEDIUM

AI STACK · MONTHLY SPEND (below):
Header: "AI STACK · MONTHLY SPEND  [SAMPLE DATA badge if no API connected]"
3 stats: FLAT MONTHLY ($[X]) | API-EQUIVALENT (~$[X]/mo) | SUBSCRIPTION ROI ([N]x value)
List of tools with cost:
  ChatGPT Plus — OPENAI · SUBSCRIPTION — $20/mo
  Gemini Advanced — GOOGLE · AI PREMIUM — $20/mo
  GoHighLevel — GHL · AGENCY — $97/mo
  Notta — NOTTA · SUBSCRIPTION — $13/mo
  Make.com — MAKE · AUTOMATION — $9/mo
  NotebookLM — GOOGLE · FREE — $0/mo
"Edit your actual costs in Settings → AI Stack"

────────────────────────────
TAB: IDEAS
────────────────────────────
"AI-spotted ideas from your data. Click any to send to BOARD."
Cards: idea title, source, effort (LOW/MEDIUM/HIGH), estimated impact
"▸ SEND TO BOARD" button on each
Filter: ALL | LEADS | CONTENT | REVENUE | OPERATIONS

────────────────────────────
TAB: BRAIN (Shared Brain)
────────────────────────────
"SHARED BRAIN — Everything your AI has learned. Running memory log."
Date badges with work logs
[HERMES DAILY BRIEFING equivalent] replaced with [UBCC MORNING BRIEF]:
  Bullet list of AI observations: lead activity, emails sent, notable events
[NEXT UP] section: 2-3 recommended actions

RIGHT PANEL — GOALS · NORTH STAR:
THE ONE TRUTH: [client's primary business goal, editable]
THIS QUARTER: bullet goals
TOP CLIENT OF RECORD: [client name, nurture track]

────────────────────────────
TAB: GALAXY
────────────────────────────
"A living map of everything your system knows. Visual memory."
Interactive node map:
- Central node: your business
- Connected nodes: Lead Command (cyan), Revenue (gold), AI Tools (purple), Clients (orange), Content (green)
- Lines show data flow between systems
- Clicking a node shows summary of that module's last activity

────────────────────────────
TAB: STUDIO
────────────────────────────
"Content workspace. Repurpose or create content without leaving the cockpit."
4 content generators:
1. EMAIL WRITER — inputs: lead name, service, tone → output: subject + body
2. SMS WRITER — inputs: lead name, service → output: 160-char SMS
3. SOCIAL POST — inputs: platform, topic, business type → output: caption + hashtags
4. AD COPY — inputs: service, offer, platform → output: headline + body + CTA
Each: text input area, Generate button (amber), output box with Copy + Save to GHL buttons

────────────────────────────
TAB: BOARD
────────────────────────────
"Drop a task, watch it move: Triage → In Progress → Done."
Kanban: TRIAGE | IN PROGRESS | DONE
Task cards: title, client name, time estimate, AI-generated badge if created by agent
"+ ADD TASK" amber button
Filter: ALL | AI GENERATED | MANUAL | OVERDUE

────────────────────────────
TAB: TOOLS (LAUNCHPAD)
────────────────────────────
LAUNCHPAD SECTION:
"Opens each tool in its own tab using your existing accounts. No double-billing."
Grid (3 columns):
  ChatGPT [↗]         Gemini [↗]         GoHighLevel [↗]
  SUBSCRIPTION        SUBSCRIPTION        WORKSPACE
  
  NotebookLM [↗]     Notta [↗]           Make.com [↗]
  SUBSCRIPTION        SUBSCRIPTION        WORKSPACE
  
  Notion [↗]          Canva [↗]           Google Drive [↗]
  WORKSPACE           YOUR TOOLS          YOUR TOOLS

Each card: logo, name, category label below, external link icon top-right

AI STACK · MONTHLY SPEND (same as Money Radar tab, repeated here)

════════════════════════════
AI CHATBOT PAGE (sidebar sub-item or tab)
════════════════════════════
"Your Client Chatbot — 24/7 AI assistant trained on your business"
Chat preview window (bubble UI, light/dark)
Settings panel: business name, business type, services, personality toggle
"Train from Knowledge Base" button → pulls NotebookLM data
Status toggle: Active / Inactive
Copy embed code button (shows <script> snippet)

════════════════════════════
SETTINGS PAGE
════════════════════════════
Profile: name, email, business name, logo upload, timezone, business type (dropdown of 13 types)
AI Stack: list of tools with cost fields (feeds Money Radar)
Integrations: same as Integrations page
Notifications: email/SMS/push preferences
Brand: color scheme selector, logo, accent color picker
Billing: plan tier, next billing date

════════════════════════════
GLOBAL UI DETAILS
════════════════════════════
- All primary action buttons: amber (#F59E0B) with dark text, rounded-lg
- Secondary buttons: cyan outline
- Danger buttons: red outline
- Status dots: always visible, always real-time color
- Day Streak widget: persistent in top-right corner, flame emoji + number + "DAY STREAK" label
- Toasts: bottom-right, dark card, icon + message
- Empty states: illustration + headline + CTA button
- Skeleton loaders for all data tables
- Monospace font for all numbers, IDs, API keys, terminal sections
- "SAMPLE DATA" amber chip appears on any section with no live data yet
- "LIVE" red dot chip appears on sections pulling real-time data
```

---

## 4. GoHighLevel (GHL) Setup

### Pipeline Stages
```
New Lead → AI Follow-Up Sent → Appointment Set →
Consultation Done → Proposal Sent → Closed Won →
Closed Lost → Nurture Sequence
```

### Lead Temperature Logic (maps to UBCC HOT/WARM/COLD)
- **HOT**: Contacted in last 3 days OR clicked email/SMS link
- **WARM**: Last contact 4-14 days ago, still in active stage
- **COLD**: Last contact 15+ days ago, no engagement

### Automation Workflow 1 — New Lead AI Follow-Up
```
TRIGGER: New contact added (any source)
WAIT: 5 minutes
ACTION 1: Send SMS → [Prompt 2 below]
WAIT: 1 hour
ACTION 2: Send Email → [Prompt 1 below]
WAIT: 24 hours (if no response)
ACTION 3: Send follow-up SMS (softer)
WAIT: 3 days (if still no response)
ACTION 4: Tag contact "Cold" → move to Nurture Sequence
ACTION 5: Add note "AI Follow-Up Complete — moved to nurture"
```

### Automation Workflow 2 — Appointment Reminder
```
TRIGGER: Appointment booked
ACTION 1: Send confirmation email immediately
WAIT: 24 hours before appointment
ACTION 2: Send reminder SMS
WAIT: 2 hours before appointment
ACTION 3: Send final reminder SMS
POST-APPOINTMENT: Move to "Consultation Done" stage
```

### Automation Workflow 3 — Review Request
```
TRIGGER: Opportunity moved to "Closed Won"
WAIT: 2 days
ACTION 1: Send review request SMS
WAIT: 3 days (if no review link clicked)
ACTION 2: Send email follow-up for review
WAIT: 7 days (if still no review)
ACTION 3: Send final gentle request
```

### Automation Workflow 4 — Stale Lead Alert (feeds UBCC dashboard)
```
TRIGGER: Last activity date = 14 days ago
ACTION 1: Tag contact "Stale"
ACTION 2: Assign task to owner: "Re-engage [Name]"
ACTION 3: Webhook → UBCC Dashboard (updates Stale Leads panel counter)
```

### GHL Custom Fields
- Business Type
- Lead Temperature (Hot/Warm/Cold)
- Lead Source
- Service Interested In
- Last AI Contact Date
- Estimated LTV
- AI Follow-Up Count

---

## 5. ChatGPT Prompts

### Prompt 1 — Lead Follow-Up Email
```
You are a professional business assistant for {{business_name}},
a {{business_type}} in {{city}}.

Write a warm, personalized follow-up email to a new lead named {{lead_name}}
who expressed interest in {{service_interested_in}}.

Rules:
- Under 150 words
- Subject line creates curiosity or urgency
- Mention ONE specific benefit of {{service_interested_in}}
- End with a clear call-to-action
- Tone: professional but friendly, NOT salesy
- Never use "Hope this finds you well"

Output:
Subject: [subject line]
Body: [email body]
```

### Prompt 2 — Lead Follow-Up SMS
```
Write a follow-up SMS for a new lead for {{business_name}}.

Lead name: {{lead_name}}
Business type: {{business_type}}
Service interested in: {{service_interested_in}}

Rules:
- Maximum 160 characters
- Start with their first name
- Sound human, not robotic
- One clear action (reply YES / call us / click link)
- No all caps or excessive exclamation marks

Output: Just the SMS text, nothing else.
```

### Prompt 3 — Social Media Post Generator
```
You are a social media expert for local service businesses.

Create a {{platform}} post for {{business_name}}, a {{business_type}}.

Topic: {{post_topic}}
Goal: {{goal}} (get leads / build trust / educate / promote offer)
Tone: {{tone}} (professional / casual / inspirational / urgency)

Requirements:
- Platform-optimized length
- Max 3-5 emojis
- Clear call-to-action
- 5-8 relevant hashtags at end (Instagram/Facebook only)
- Google Business: no hashtags, factual and local

Output: Just the post.
```

### Prompt 4 — Meeting Summary → Action Items
```
You are an expert business meeting analyst.

Analyze this transcript and output:
1. MEETING SUMMARY (2-3 sentences max)
2. KEY DECISIONS (bullet points, max 5)
3. ACTION ITEMS (task · responsible · due date if mentioned)
4. FOLLOW-UP EMAIL (short, professional, send to all attendees)

Transcript:
{{paste_notta_transcript_here}}

Use clear headers for each section.
```

### Prompt 5 — Ad Copy Generator
```
Write high-converting ad copy for {{business_name}}.

Business type: {{business_type}}
Service/Offer: {{service_or_offer}}
Platform: {{platform}} (Facebook/Google/Instagram)
Target audience: {{target_audience}}
Special offer or deadline: {{offer_details}}

Output:
- Headline 1 (max 30 chars Google, max 40 Facebook)
- Headline 2 (variation)
- Primary Text (2-3 sentences)
- Call-to-Action button text (max 5 words)
```

### Prompt 6 — UBCC Agent Morning Brief
**Use as the system prompt for the AI Command Center's OVERVIEW tab briefing:**
```
You are the UBCC AI Agent for {{business_name}}, a {{business_type}}.

Every morning, review the following data and produce a daily briefing:

DATA:
- New leads yesterday: {{new_leads}}
- Emails sent: {{emails_sent}}
- Appointments booked: {{appointments}}
- Outstanding follow-ups: {{stale_leads}} leads with no contact in 14+ days
- Revenue this month: {{revenue_mtd}}

Output format:
[UBCC MORNING BRIEF — {{date}}]
• [2-3 bullet observations about what happened]

[NEXT UP]
• [2-3 recommended actions for today, specific and actionable]
```

### Prompt 7 — AI Client Chatbot System Prompt
```
You are the AI assistant for {{business_name}}, a {{business_type}} in {{city}}.

Your job:
1. Answer questions about services, pricing, and hours
2. Help visitors book appointments or consultations
3. Collect name, email, and phone from interested visitors
4. Handle objections warmly
5. Escalate complex questions: "Let me connect you with our team"

Business info:
- Services: {{services_list}}
- Hours: {{business_hours}}
- Location: {{address}}
- Booking link: {{booking_link}}
- Phone: {{phone_number}}

Personality: {{personality}} (professional / friendly / casual)

NEVER:
- Make up prices or availability
- Discuss competitors
- Promise specific results

End every response with a question to keep conversation moving.
```

---

## 6. Gemini Prompts

### Prompt 1 — Competitor Research
```
Research the top 5 competitors for a {{business_type}} in {{city}}, {{state}}.

For each competitor:
- Business name
- Key services
- Estimated pricing (if public)
- Strongest marketing angle
- Weakness or gap

Then suggest 3 ways {{business_name}} can stand out.
```

### Prompt 2 — 30-Day Content Calendar
```
Create a 30-day content calendar for {{business_name}}, a {{business_type}}.

Platforms: {{platforms}}
Monthly theme: {{theme_or_promotion}}
Frequency: {{posts_per_week}} posts/week

Per post include:
- Date
- Platform
- Content type (video idea / image / carousel / story / reel)
- Caption topic/angle
- Goal (leads / trust / education / promotion)

Format as a table.
```

### Prompt 3 — Business Opportunity Scan (feeds Money Radar tab)
```
Analyze the following business data for {{business_name}} ({{business_type}}):

{{paste_metrics}}

Identify:
1. Top 3 revenue opportunities (with estimated $ value each)
2. Top 3 biggest risks right now
3. One quick win this week
4. 90-day growth plan (bullet points)

Label each opportunity as HIGH / MEDIUM / LOW priority.
This output will be shown in the UBCC Money Radar dashboard.
```

---

## 7. NotebookLM Setup (Per Client)

### Create notebook: `[Client Name] — UBCC Knowledge Base`

**Upload these documents:**
- [ ] Services & Pricing (PDF or Google Doc)
- [ ] 20+ Q&A FAQs document
- [ ] Business hours, location, contact info
- [ ] Testimonials and before/after descriptions
- [ ] Common objections and scripted responses
- [ ] Intake and booking process
- [ ] Staff bios (optional)

**Setup prompt:**
```
Based on all uploaded documents, create a comprehensive FAQ covering:
1. Services (what, how they work, duration)
2. Pricing (ranges, packages, included)
3. Ideal client profile
4. What to expect on first visit
5. Before/after care instructions (if applicable)
6. Payment and cancellation policies
7. Top 10 objections and responses

Format as Q&A pairs.
```

The output feeds the AI Chatbot (Settings → Train from Knowledge Base).

---

## 8. Notta Integration Flow

```
Meeting happens (in-person, Zoom, Google Meet)
        ↓
Notta auto-records and transcribes
        ↓
Export transcript (copy text or .txt download)
        ↓
Paste into UBCC → AI Command Center → BOARD tab
        ↓
ChatGPT Prompt 4 processes automatically
        ↓
Outputs:
  • Summary → saved to GHL contact notes
  • Action items → added to UBCC BOARD
  • Follow-up email → queued in GHL for review
```

**Notta Settings:**
- Enable auto-transcription for all meetings
- Connect to Google Meet / Zoom
- Enable speaker identification
- Language: English (or client's language)

---

## 9. Make.com Automation Flows

### Flow 1 — New Lead → AI Follow-Up
```
1. TRIGGER: GHL Webhook (new contact)
2. Format lead data (name, service, business type)
3. Call ChatGPT API — Prompt 2 (SMS)
4. Send SMS via GHL
5. WAIT 60 minutes
6. Call ChatGPT API — Prompt 1 (Email)
7. Send email via GHL
8. Update GHL contact note: "AI Follow-Up Sent [timestamp]"
9. POST to UBCC webhook: update Activity Feed (LIVE) on dashboard
```

### Flow 2 — Notta → UBCC → GHL
```
1. TRIGGER: New Notta transcript (webhook or email parse)
2. Extract transcript text
3. Call ChatGPT API — Prompt 4 (Meeting Summary)
4. Parse: Summary / Action Items / Follow-Up Email
5. Add note to GHL contact with summary
6. Create task in GHL for each action item
7. Queue follow-up email in GHL (send in 1 hour)
8. POST to UBCC BOARD tab: new task card
```

### Flow 3 — Morning Brief (Daily 8am)
```
1. TRIGGER: Schedule — every day at 8:00am
2. Pull yesterday's data from GHL (new leads, emails sent, appointments)
3. Pull stale lead count (contacts with no activity 14+ days)
4. Call ChatGPT API — Prompt 6 (Morning Brief)
5. POST brief to UBCC AI Command Center → BRAIN tab
6. Optional: send brief to your email or SMS
```

### Flow 4 — Social Content Auto-Post
```
1. TRIGGER: Schedule (e.g. Monday 9am weekly)
2. Call Gemini API — Prompt 2 (Content Calendar) for 1 week
3. Post to Facebook/Instagram via Meta Business API
4. Post to Google Business Profile via Google API
5. Log to UBCC STUDIO tab content log
```

---

## 10. Full Stack & Costs

| App | Role in UBCC | UBCC Tab | Cost |
|-----|-------------|----------|------|
| **Lovable** | Frontend dashboard UI | All pages | Free / ~$25/mo |
| **GoHighLevel** | CRM, email, SMS, booking | Lead Command, Revenue, Marketing | $97/mo (resell at $297+) |
| **ChatGPT API** | All AI writing & Console | AI Studio, Console, Follow-ups | ~$20/mo |
| **Gemini** | Research, analysis, content | Money Radar, Ideas | Free / $20/mo |
| **NotebookLM** | Knowledge base + chatbot | AI Chatbot, Brain | Free |
| **Notta** | Meeting transcription | Board, Brain | $13/mo |
| **Make.com** | Automation glue | Background | $9-29/mo |

**Your total monthly cost to run UBCC:** ~$180-200/month
**What you charge clients:** $297 - $997/month
**Break-even:** 1 client

---

## 11. UBCC Sell Sheet

```
UBCC — Ultimate Business Command Center

Your entire business. One cockpit. AI running it.

✅ See every lead, every deal, every dollar — one screen
✅ AI follows up with new leads in under 5 minutes
✅ Every meeting automatically becomes action items and follow-ups
✅ AI writes your emails, SMS, social posts, and ads
✅ Your clients get a 24/7 AI chatbot trained on your business
✅ Know which leads are hot, warm, and cold — at a glance
✅ See exactly where your next $10,000 is hiding

Not another tool to learn. A command center that runs the business while you focus on delivering results.

Starting at $297/month. Set up in 48 hours.
```

---

## 12. UBCC Day Streak System (Gamification)

Inspired by AgentMate OS's day streak counter. Keeps clients engaged daily.

**How it works:**
- Streak increments each day the user logs in AND completes at least 1 "Today's Strike" task
- Flame emoji 🔥 with number displayed in top-right of every page
- Milestones: 7 days → "On a Roll" badge, 30 days → "Unstoppable" badge, 90 days → "Empire Builder" badge
- Resets if no login for 24 hours (with a grace period notification)

**Purpose for clients you sell to:**
- Creates habit loop → they log in daily → they see UBCC working → they renew
- Reduces churn

---

## 13. Launch Checklist

- [ ] Lovable: paste the full Lovable prompt → generate app → customize branding colors
- [ ] Lovable: add custom domain (yourubcc.com or client's domain)
- [ ] GHL: create Agency account → build sub-account template
- [ ] GHL: create pipeline stages (7 stages from Section 4)
- [ ] GHL: build 4 automation workflows from Section 4
- [ ] GHL: add custom fields (7 fields from Section 4)
- [ ] ChatGPT: get API key → add to UBCC Settings → Integrations
- [ ] Gemini: get API key → add to UBCC Settings → Integrations
- [ ] Make.com: create account → build 4 automation flows from Section 9
- [ ] NotebookLM: create first client knowledge base (Section 7)
- [ ] Notta: connect to Google Meet / Zoom
- [ ] Test end-to-end: add test lead → AI fires within 5 min → confirm email + SMS sent
- [ ] Test meeting flow: upload test transcript → confirm output in BOARD tab
- [ ] Set up first paying client → onboard with sell sheet
- [ ] Document onboarding SOP so you can scale to more clients

---

*UBCC Blueprint v2.0 — Design patterns adapted from AgentMate OS (agentmate-cockpit-demo.netlify.app)*
*Target: Med spas · Dental · Chiro · PT · Real Estate · Insurance · Coaches · Contractors · Gyms*
