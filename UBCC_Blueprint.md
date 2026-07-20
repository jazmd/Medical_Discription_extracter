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

## 14. UBCC Positioning — "Income Assets You Own"

> **Core philosophy (adapted from Hermes Cracked):** The AI your clients already use just hands them answers. UBCC is the complete machine that turns it into income assets they own — a booked pipeline, a content channel, a funnel, an automated follow-up system — each one built and run by an AI manager they control. Not rented on someone else's computer. Theirs, for good.

### The Shift UBCC Sells

```
BEFORE UBCC:
AI that answers → you ask, it tells you → the work is still yours
(the nights, the weekends, the hours you don't have)

AFTER UBCC:
AI that acts → it logs in, builds, posts, follows up, chases leads
(you set the goal — the machine does the work)
```

### The UBCC Loop (One Sentence Per Step)
```
You set the goal
  ↓
AI Manager (UBCC Agent) plans the work
  ↓
AI Workers (ChatGPT + Gemini + GHL automations) do the work
  ↓
Done — it reports back in UBCC BRAIN tab
  ↓
It learns and gets better at your client's business each time
```

### What Makes UBCC Different from Just Subscribing to AI
1. **It's complete.** It plans, executes, and remembers — not just answers.
2. **It gets better at your client's business.** The BRAIN tab logs everything; the Morning Brief learns your client's patterns.
3. **Your clients own the system.** GHL is their CRM. The prompts are theirs. The data stays in their account. Nothing is locked on your server.

### The Two People Who Buy UBCC
```
Person 1 — Building for themselves:
A med spa, dental office, real estate agent, coach, or contractor who wants 
their whole business running on one AI-powered screen. They pay you $297-$997/mo
to set it up, keep it running, and handle the AI so they don't have to.

Person 2 — Getting paid to build for clients:
You. The operator. You buy UBCC once, set it up for client after client, 
and collect a monthly retainer on each. The bundle is the whole machine 
for both: own the income assets you build, or run the system for businesses 
that pay you to.
```

---

## 15. Income Asset Models UBCC Can Build for Clients

Adapted from Hermes Cracked's 10 business model framework — applied to UBCC's target market.

| # | Income Asset | What UBCC Automates | Revenue Model |
|---|-------------|--------------------|-|
| 1 | **Lead Machine** | GHL pipeline + AI follow-up | Client pays retainer for booked appointments |
| 2 | **Content Channel** | AI writes + schedules social posts daily | Client pays for social media management |
| 3 | **Email Funnel** | GHL sequences + ChatGPT copy | Client pays for email marketing retainer |
| 4 | **AI Chatbot** | NotebookLM-trained 24/7 bot on client's site | Client pays for chatbot setup + monthly |
| 5 | **Review Engine** | Automated review request sequences in GHL | Client pays for reputation management |
| 6 | **Referral System** | Automated referral ask + tracking in GHL | Client pays for referral program setup |
| 7 | **Reactivation Campaign** | AI re-engages cold/lost leads automatically | One-time setup + results-based add-on |
| 8 | **Content Multiplier** | One piece of content → repurposed across platforms | Client pays for content strategy package |
| 9 | **Local Ad Engine** | AI writes ad copy + GHL tracks leads | Client pays for ad management |
| 10 | **Onboarding Automation** | New client welcome sequence → appointments → follow-up | Client pays for full onboarding system |

### The Asset vs. The Subscription Difference
- A **subscription** = you rent access and it disappears when you stop paying
- An **income asset** = you build something in GHL + Lovable that generates leads / revenue on its own, owned by your client, managed by you
- UBCC turns each of the 10 models above into a **recurring retainer** for you (the operator)

---

## 16. Hermes Agent — Optional AI Backbone Integration

The open-source **Hermes agent** (by Nous Research) can replace or augment the ChatGPT-only approach in UBCC's AI Command Center. It is:
- Free and open source (github.com/NousResearch/hermes)
- Ranked #1 on OpenRouter for most-used agent (ahead of all others as of mid-2026)
- Self-hosted on your own machine — $0 in AI fees if run with local models
- Runs multi-step autonomous missions (plan → execute → report → learn)

### How Hermes Fits Into UBCC

```
UBCC AI Command Center → CONSOLE tab
  Current: "Describe a mission for your AI agent..." input → ChatGPT API

  With Hermes: same input → Hermes agent (running locally or on VPS)
    → Hermes plans steps
    → Uses its own tool calls (email via GHL, post via Make.com, search via Gemini)
    → Reports results back to UBCC BRAIN tab journal
    → Writes a new skill to its memory for next time
```

### Hermes vs. ChatGPT API for UBCC Console

| Feature | ChatGPT API | Hermes Agent |
|---------|-------------|-------------|
| Cost | ~$0.002/1K tokens | Free (open source) |
| Autonomy | Answers questions | Plans + executes multi-step missions |
| Memory | None between sessions | Persistent memory + skill vault |
| Self-improvement | No | Yes — writes new skills after each job |
| Hosting | OpenAI servers | Your machine or $10/mo VPS |
| Best for | Studio/writing tasks | Console/mission tasks |

### Recommended UBCC Setup
- **ChatGPT API** → powers STUDIO tab (email, SMS, social copy generation)
- **Gemini** → powers MONEY RADAR (research, opportunity scan)
- **Hermes** → powers CONSOLE tab (autonomous missions, morning brief, board tasks)

### Hermes Quick Setup for UBCC Console
```
1. Install Hermes on your machine (follow NousResearch GitHub README)
2. Or run on a VPS (~$10/mo DigitalOcean or similar)
3. Connect Hermes to your GHL via webhook (Make.com bridge)
4. In UBCC Settings → AI Stack → Hermes: add your Hermes endpoint URL
5. CONSOLE tab now routes missions to Hermes instead of ChatGPT
6. Hermes reports back to BRAIN tab via webhook → Make.com → UBCC
```

---

## 17. Agency Revenue Model & Market Data

### What the Market Already Pays (Public Data)
- **44%** of small businesses spend **$500–$2,000/month** on social media management *(Clutch small-business survey, 2025)*
- **$500–$5,000/mo** — typical published range for social media management retainers *(Sprout Social, WebFX 2026)*
- **$500–$5,000+/mo** — published retainer range for AI-automation services specifically *(Arsum, Digital Agency Network 2026)*
- Standard pricing model in the market: **~$2,000 setup fee + $500/month retainer**

### UBCC Agency Pricing Tiers (What You Charge Clients)

| Tier | What's Included | Price |
|------|----------------|-------|
| **Starter** | UBCC setup + GHL + AI follow-up only | $500 setup + $297/mo |
| **Growth** | Starter + content channel + chatbot + review engine | $1,000 setup + $497/mo |
| **Command** | Everything + full AI Command Center + weekly brief | $2,000 setup + $797/mo |
| **Enterprise** | Everything + Hermes agent + custom income asset build | $3,000 setup + $997/mo |

### Your Economics at Scale

| Clients | Monthly Retainer | Monthly Revenue | Your Tool Costs | Monthly Profit |
|---------|-----------------|-----------------|-----------------|----------------|
| 1 | $297 | $297 | $200 | $97 |
| 5 | $297 | $1,485 | $200 | $1,285 |
| 10 | $497 | $4,970 | $300 | $4,670 |
| 20 | $497 | $9,940 | $400 | $9,540 |
| 50 | $797 | $39,850 | $800 | $39,050 |

*(GHL Agency account allows unlimited sub-accounts — one $297/mo GHL plan covers all your clients)*

### The Agency Playbook (Step by Step)
```
1. Pick your niche (e.g. med spas only, or dental + chiropractors)
2. Build ONE perfect UBCC sub-account for that niche
3. Clone it for every new client (GHL snapshot feature)
4. Charge setup fee → collect retainer → repeat
5. As you scale: hire a VA to handle onboarding, you focus on sales
6. Land your first 3 clients with the outreach below
```

### First 3 Clients Outreach Script (Cold DM / Email)
```
Subject: Quick question about your [business type] leads

Hi [Name],

I noticed your [business type] in [city] — looks great.

Quick question: what happens when a new lead comes in and you're with a client? 
Do they get a follow-up the same day, or do they sometimes fall through?

I set up an AI system for [business type] owners that follows up with every new 
lead in under 5 minutes — by text and email — without you lifting a finger. 
It also tracks all your leads, sends appointment reminders, and even asks happy 
clients for reviews automatically.

Takes about 48 hours to set up. Happy to show you exactly what it looks like 
for a [business type] — would a 15-minute call this week work?

[Your name]
```

---

## 18. UBCC Full Sales Page Copy

*Use this copy for your UBCC landing page (build in Lovable as a separate marketing page, or use for outreach decks, emails, and pitches.)*

---

### HEADLINE OPTIONS
```
Option A:
"The AI Your Clients Already Pay For Just Answers.
UBCC Is the Machine That Makes It Work."

Option B:
"One Cockpit. Every Lead. Every Dollar. Every AI Tool.
Running Your Business While You Sleep."

Option C:
"Turn the AI You Already Use Into Income Assets You Own.
One Command Center. One Payment. Yours for Good."
```

### HERO SUBHEADLINE
```
The AI you already pay for — ChatGPT, Gemini, whatever you use — 
just hands you answers. The follow-up, the posting, the booking, 
the selling: still you. UBCC is what changes that.

One AI Command Center takes that same AI and turns it into 
income assets you own — a booked pipeline, a content channel, 
a review engine, a 24/7 chatbot — built and run for your business, 
on a system you control.

Not rented on someone else's computer. Yours, for good.
```

### WHAT YOU'LL OWN (Feature Block)
```
🎯 LEAD COMMAND
Every new lead followed up within 5 minutes — by AI. Hot, warm, cold — 
sorted automatically. Never lose a lead to silence again.

💰 REVENUE RADAR
See every dollar across every platform. Know exactly where your 
next $10,000 is hiding. MRR milestones. Product ladder. Live.

🤖 AI COMMAND CENTER
Your AI manager — running missions, writing content, briefing you 
every morning, logging everything it did while you were away.

📋 BOARD & BRAIN
Every meeting becomes action items. Every task tracked. 
The AI remembers everything so you don't have to.

🚀 TOOL LAUNCHPAD
Every AI tool you use — ChatGPT, Gemini, GHL, NotebookLM, Notta — 
one click away, from one screen. No more ten tabs open at once.

💬 AI CHATBOT
A 24/7 chatbot trained on your business, answering questions 
and booking appointments while you sleep.
```

### THE SHIFT (Visual Block)
```
BEFORE UBCC                          AFTER UBCC
─────────────────────────────────────────────────
AI that answers                 →    AI that acts
You ask, it tells you           →    It logs in, builds, posts, follows up
The work is still yours         →    You set the goal. It does the work.
Ten tools, ten tabs             →    One cockpit, everything connected
Leads fall through the cracks   →    Every lead followed up in < 5 minutes
Still doing it all yourself     →    The machine runs while you sleep
```

### WHO THIS IS FOR
```
Building for yourself?
A med spa, dental office, real estate agent, coach, or contractor 
who wants their whole business on one AI-powered screen.

Getting paid to build for clients?
An operator who sets UBCC up for business after business 
and collects a monthly retainer on each.

The bundle is the whole machine for both.
```

### SOCIAL PROOF / MARKET DATA BLOCK
```
The market already pays for exactly this:

44% of small businesses spend $500–$2,000/month 
on social media management alone. (Clutch, 2025)

$500–$5,000/mo — the going rate for AI automation retainers. 
(Sprout Social, WebFX, Digital Agency Network, 2026)

The standard model: ~$2,000 to set up, $500/month to run.
UBCC makes that setup take 48 hours instead of 3 months.
```

### WHAT IT COSTS TO BUILD UBCC
```
UBCC Tool Stack (your monthly cost as operator):
─────────────────────────────────────────────
Lovable (frontend)         ~$25/mo
GoHighLevel (CRM + SMS)    $97/mo  ← you resell at $297+/client
ChatGPT API                ~$20/mo
Gemini                     Free
NotebookLM                 Free
Notta                      $13/mo
Make.com (automation)      $9/mo
─────────────────────────────────────────────
Your total:                ~$164/mo
What you charge 1 client:  $297–$997/mo
Break-even:                1 client
```

### CTA BLOCK
```
Get Instant Access
One payment. Not a subscription.
30-day money-back guarantee. Yours to keep.

[SILVER — Build Your Business — $297/mo per client]
[GOLD — Run It for Clients — $997 setup, $497/mo retainer]

Set up in 48 hours. The AI starts working on day one.
```

### DISCLAIMER (for your sales page)
```
Results shown are examples from real business operations and are not 
typical. Your results depend on your effort, your niche, your market, 
and your execution. No income is guaranteed. All third-party tools 
(GoHighLevel, ChatGPT, Gemini, NotebookLM, Notta, Make.com) are 
independent products with their own pricing and terms. UBCC is not 
affiliated with or endorsed by any of these platforms.
```

---

## 19. Hermes Cracked Reference Material

*Source content provided by user for integration into UBCC strategy. Hermes Cracked is a product by Andrew Darius / Marketro LLC. Key concepts adapted for UBCC above.*

### Core Messaging (Original)

> "Own the whole machine that turns the AI you already use into income assets you own — every piece, one payment."

> "The AI you already pay for — ChatGPT, Claude, whatever you use — just hands you answers. The building, the posting, the selling, the follow-up: still you. This is what changes that. One AI manager takes that same AI and turns it into income assets you own — a shop, a channel, a funnel, a product — built and run for you, on a machine you control. Not rented on someone else's computer. Yours, for good."

> "Building for yourself — or getting paid to build for clients? The bundle is the whole machine for both: own the income assets you build, or run the system for businesses that pay you to."

### The Loop (Original)
```
You set the goal
→ the AI Manager plans the work
→ AI Workers do the work
→ Done, it reports back
→ it learns and gets better each time
```

### Three Things That Make Hermes Different (Original)
1. **It's complete.** It plans the work, runs its team through it, and remembers everything. You set the goal; it handles the rest.
2. **It gets better at your business.** Every time it finishes a job, it writes itself a new skill — its own notes on how it pulled it off — so next time it's faster. Better tomorrow than today.
3. **It's open source.** The code is public. The ranking is public. Nothing to take on faith.

### Three Real Businesses Shown Running on Hermes (Otto)
1. **Faceless video channel** (MapBreak) — agent writes scripts, makes clips, posts them automatically. No human touch.
2. **Personal brand** (Andrew Darius channel) — AI clone on camera, human approves before publish.
3. **Print-on-demand shop** (ChapterStitch on Etsy) — agent designed products, wrote listings, put them live, wired to Printify for fulfillment, creates marketing videos daily.

### Market Data (From Original)
- 44% of small businesses spend $500–$2,000/mo on social media management (Clutch, 2025)
- $500–$5,000/mo typical published range for social media retainers (Sprout Social, WebFX, 2026)
- $500–$5,000+/mo for AI-automation services specifically (Arsum, Digital Agency Network, 2026)
- Standard model: ~$2,000 setup + $500/month retainer

### Hermes Agent Public Stats (As of Mid-2026)
- #1 most-used agent on OpenRouter
- 171,000+ GitHub stars
- 2× OpenClaw's daily usage
- Free, open source (Nous Research)

### Hermes Cracked Bundle Tiers (Reference)
- **Silver** ($297 one-time) — complete system, 10 business models, 100-skill vault, Operator Console, both apps, 6 months Insider, Offline Operator
- **Gold** ($297 launch price, normally $997) — everything in Silver + Business Builder (6 real builds), Agency License (100 clients), client-acquisition kit, agency playbook + onboarding kit

### Full Original Sales Copy
*(Preserved below for reference — written by Andrew Darius / Marketro LLC)*

---

**Income assets you own · The whole operation · One payment**

Own the whole machine that turns the AI you already use into income assets you own — every piece, one payment.

The AI you already use just hands you answers. This is the complete machine that turns it into income assets you own — a shop, a funnel, a product, a content channel — each one built and run by one AI manager you own. Every piece of the operation, owned for good. Watch it run three of mine, then take the whole thing.

Building for yourself — or getting paid to build for clients? The bundle is the whole machine for both: own the income assets you build, or run the system for businesses that pay you to.

**Get Instant Access**
One payment. Not a subscription. · 30-day money-back guarantee. · Yours to keep.

**What you'll own**
Turn the AI you already use into income assets you own.
The AI you already pay for — ChatGPT, Claude, whatever you use — just hands you answers. The building, the posting, the selling, the follow-up: still you. This is what changes that. One AI manager takes that same AI and turns it into income assets you own — a shop, a channel, a funnel, a product — built and run for you, on a machine you control. Not rented on someone else's computer. Yours, for good.

And the agent it runs on isn't some startup's locked-down app. It's Hermes — free, open source, and the most-used AI agent in the world.

**See it running**
Here it is running three of my businesses. Not a demo account. Not a mockup. Three real businesses, run by one AI manager I call Otto — because it stopped feeling like software and started feeling like the best manager I've ever hired. Same loop every time: I set the goal, it does the work.

**1 — A faceless video channel**
Otto writes the scripts, makes the clips, and posts them — completely on its own. I don't touch it. Every video on the channel is the agent's work, and people are watching.
MapBreak — live, agent-run end to end: a new short every day, written, made, and posted by Otto.

**2 — My own personal brand**
Otto writes and produces my short videos — with an AI clone of me on camera. I don't film a single one. The difference with this one: it's my face, my name. So nothing goes public until I've watched it and hit approve myself. Otto does the work; I keep the final say.

**3 — A print-on-demand shop — the whole business in one**
Otto designed the products, wrote the listings, and put them live on Etsy — wired to Printify, so every order is printed and shipped automatically. No inventory, no packing, no post office. And it doesn't stop at building the store — Otto makes the marketing too. It spins up an AI avatar, dresses it in the shirt, films short, funny videos promoting the design — and posts them straight to the shop's own YouTube channel, every day. Build it, list it, fulfill it, market it, even publish it — one agent, the whole business, hands-off.

**Three things make this manager different from any AI you've used:**

One — it's complete. It plans the work, runs its team through it, and remembers everything. You set the goal; it handles the rest.

Two — it gets better at your business. Most AI is exactly the same a year from now as it is today — it never improves. This one is the opposite. Every time Otto finishes a job, it writes itself a new skill — its own notes on how it pulled it off — so next time it's faster.

Three — it's open source. The code is public. The ranking is public. You can run Hermes free yourself. Nothing to take on faith.

**The math**
Silver · $297 (one payment, not a subscription, 30-day guarantee)
Gold · $297 launch (normally $997 — same price as Silver at launch)

**The risk is mine, not yours.**
30 days, every tier, every dollar. Get in, set up your manager, install the vault, open the Console, load a build. If it's not everything on this page — one email, full refund. No hoops.

**Where you are**
You've used AI — ChatGPT, Claude, maybe more. And it's great, for answers. You ask, it tells you. But it doesn't do the work. It doesn't log in, build the page, send the email, post the thing, or chase the follow-up. That's all still you. The nights. The weekends. The hours you don't have.

That's the shift. For two years AI just answered. Now it acts — and that changes who does the work.

*Source: Hermes Cracked by Andrew Darius / Marketro LLC. Not affiliated with Nous Research. Full disclaimer and terms: see original sales page.*

---

*UBCC Blueprint v2.0 — Design patterns adapted from AgentMate OS · Income asset framework adapted from Hermes Cracked*
*Target: Med spas · Dental · Chiro · PT · Real Estate · Insurance · Coaches · Contractors · Gyms*
