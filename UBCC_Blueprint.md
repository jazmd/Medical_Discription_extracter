# Ultimate Business Command Center (UBCC)
## Complete Build Blueprint

**Target Market:** Med spas · Dental offices · Chiropractors · Physical therapy · Weight loss clinics · IV therapy · Real estate agents · Insurance agents · Coaches · Consultants · Contractors · Gyms · Aesthetic clinics

**Your Stack:** Lovable · GoHighLevel · ChatGPT · Gemini · NotebookLM · Notta

---

## 1. System Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                    UBCC DASHBOARD (Lovable)                      │
│              The branded interface your clients see              │
└───────────────────────────┬─────────────────────────────────────┘
                            │
        ┌───────────────────┼───────────────────┐
        ▼                   ▼                   ▼
┌──────────────┐   ┌──────────────────┐  ┌──────────────┐
│ GoHighLevel  │   │   AI Engine      │  │ Knowledge    │
│  (GHL)       │   │ ChatGPT + Gemini │  │ NotebookLM   │
│              │   │                  │  │              │
│ • CRM        │   │ • Email drafts   │  │ • Client SOPs│
│ • Pipelines  │   │ • SMS messages   │  │ • FAQs       │
│ • Email/SMS  │   │ • Social content │  │ • Chatbot    │
│ • Automations│   │ • Lead responses │  │   training   │
│ • Booking    │   │                  │  │              │
└──────────────┘   └──────────────────┘  └──────────────┘
        │                   │                   │
        └───────────────────┼───────────────────┘
                            ▼
                  ┌──────────────────┐
                  │      Notta       │
                  │ Meeting → Notes  │
                  │ → Action Items   │
                  └──────────────────┘
```

---

## 2. UBCC Modules (8 Core Sections)

| # | Module | Powered By | Function |
|---|--------|------------|----------|
| 1 | Dashboard Overview | Lovable + GHL | KPIs, daily snapshot, alerts |
| 2 | Lead Command | GHL + ChatGPT | Capture, track, AI follow-up |
| 3 | Marketing Engine | GHL + ChatGPT | Email/SMS campaigns |
| 4 | AI Content Studio | ChatGPT + Gemini | Social media, blogs, ads |
| 5 | Meetings & Notes | Notta + ChatGPT | Transcribe → tasks → follow-up |
| 6 | Knowledge Base | NotebookLM + Gemini | SOPs, training, chatbot data |
| 7 | Tasks & Projects | GHL + Lovable | To-dos, deadlines, client work |
| 8 | AI Client Chatbot | NotebookLM | 24/7 FAQ bot per client |

---

## 3. Lovable Build Prompt

> **Paste this entire prompt into Lovable to generate the UBCC app:**

```
Build a professional SaaS dashboard called "UBCC — Ultimate Business Command Center."

BRAND:
- Logo text: "UBCC" with tagline "Your AI-Powered Business Hub"
- Primary color: #0F172A (deep navy)
- Accent color: #F59E0B (gold/amber)
- Success: #10B981 (green)
- Alert: #EF4444 (red)
- Background: #F8FAFC (light gray)
- Cards: white with subtle shadow
- Font: Inter or similar clean sans-serif

LAYOUT:
- Fixed left sidebar (dark navy #0F172A, 240px wide)
- Top navigation bar (white, shows business name, notifications bell, user avatar)
- Main content area (light gray background, responsive grid)
- Mobile responsive with collapsible sidebar

SIDEBAR NAVIGATION (with icons):
1. 🏠 Dashboard
2. 🎯 Lead Command
3. 📧 Marketing Engine
4. 🤖 AI Studio
5. 🎙️ Meetings & Notes
6. 📚 Knowledge Base
7. ✅ Tasks & Projects
8. 💬 AI Chatbot
9. ⚙️ Settings

PAGE 1 — DASHBOARD:
Show a hero greeting "Good morning, [Business Name] 👋" 
4 KPI cards in a row:
- New Leads Today (number + up/down arrow vs yesterday)
- Emails Sent This Week
- Open Tasks
- Revenue This Month
Below that: a Recent Leads table (Name, Source, Status, AI Follow-Up Sent, Date)
Right column: Quick Actions panel with buttons:
- "Add New Lead"
- "Generate AI Email"
- "Start Meeting Notes"
- "Create Content"

PAGE 2 — LEAD COMMAND:
- Lead pipeline board (Kanban style) with columns: New Lead → Contacted → Qualified → Proposal Sent → Won → Lost
- Each card shows: name, phone, email, source, date
- "+ Add Lead" button opens a slide-in form
- Each lead card has an "AI Follow-Up" button (amber) that opens a modal with pre-written AI email and SMS
- Filter bar: by source, by status, by date range
- Table view toggle option

PAGE 3 — MARKETING ENGINE:
- Two tabs: Email Campaigns | SMS Campaigns
- Campaign list with: name, status (draft/active/sent), open rate, click rate, sent date
- "+ New Campaign" button
- Template library (6 cards): New Lead Welcome, Appointment Reminder, Review Request, Re-engagement, Holiday Promo, Service Announcement
- Each template has an "Edit with AI" button

PAGE 4 — AI STUDIO:
- 4 content generation cards in a grid:
  1. "Write Email" — input: lead name, service, tone → output: email draft
  2. "Write SMS" — input: lead name, service → output: 160-char SMS
  3. "Social Media Post" — input: topic, platform, business type → output: post
  4. "Ad Copy" — input: service, offer, platform → output: ad headline + body
- Each card has a text input area, a blue "Generate" button, and an output box with "Copy" and "Save to GHL" buttons

PAGE 5 — MEETINGS & NOTES:
- Upload area: drag-and-drop or link Notta recording
- Below upload: auto-generated sections:
  - Meeting Summary (paragraph)
  - Key Decisions (bullet list)
  - Action Items (checkboxes with assignee and due date)
  - Follow-Up Email Draft (editable text box)
- "Save to Client" button and "Add to Tasks" button

PAGE 6 — KNOWLEDGE BASE:
- Left panel: document/notebook list (searchable)
- Right panel: document viewer
- "+ Upload Document" and "+ Create Notebook" buttons
- Search bar at top: "Ask your knowledge base..."
- Connected to NotebookLM (shows "Powered by NotebookLM" badge)
- Document types: SOPs, Scripts, FAQs, Training Guides, Client Profiles

PAGE 7 — TASKS & PROJECTS:
- Two tabs: My Tasks | Projects
- Task list with: checkbox, task name, due date, priority tag (High/Medium/Low), client name
- "+ Add Task" button
- Priority filter buttons
- Projects view: card grid with project name, client, % complete progress bar, due date

PAGE 8 — AI CHATBOT:
- "Your Client Chatbot" header
- Chatbot preview window (chat bubble UI)
- Settings panel:
  - Business Name input
  - Business Type dropdown
  - Services list
  - Personality toggle: Professional / Friendly / Casual
  - "Train from Knowledge Base" button
- Copy embed code button
- Status indicator: Active / Inactive toggle

PAGE 9 — SETTINGS:
- Profile section: name, email, business name, logo upload, timezone
- Integrations panel with connect/disconnect buttons:
  - GoHighLevel (green "Connected" badge when linked)
  - ChatGPT API Key input
  - Gemini API Key input
  - Notta (connect button)
  - NotebookLM (connect button)
- Notification preferences
- Billing/subscription section

GENERAL STYLING NOTES:
- All buttons: rounded corners (radius 8px)
- Primary action buttons: amber (#F59E0B) with dark text
- Secondary buttons: navy outline
- Modals: centered overlay with white card, close X top right
- Use skeleton loading states for data tables
- Toast notifications for actions (saved, copied, generated)
- Empty states with illustrations and a call-to-action button
```

---

## 4. GoHighLevel (GHL) Setup

### Step 1: Create Your Sub-Account Template
Each client you sell to gets their own GHL sub-account. Set up one master template.

**Pipeline Stages to Create:**
```
New Lead → AI Follow-Up Sent → Appointment Set → Consultation Done → 
Proposal Sent → Closed Won → Closed Lost → Nurture Sequence
```

### Step 2: GHL Automation Workflows

**Workflow 1: New Lead AI Follow-Up**
```
TRIGGER: New contact added (any source)
WAIT: 5 minutes
ACTION 1: Send SMS → [use ChatGPT SMS prompt below]
WAIT: 1 hour
ACTION 2: Send Email → [use ChatGPT email prompt below]
WAIT: 24 hours
ACTION 3: Send follow-up SMS (softer touch)
WAIT: 3 days
ACTION 4: Move to "Nurture Sequence" if no response
```

**Workflow 2: Appointment Reminder**
```
TRIGGER: Appointment booked
ACTION 1: Send confirmation email
WAIT: 24 hours before appointment
ACTION 2: Send reminder SMS
WAIT: 2 hours before appointment
ACTION 3: Send final reminder SMS
```

**Workflow 3: Review Request**
```
TRIGGER: Opportunity moved to "Closed Won"
WAIT: 2 days
ACTION 1: Send review request SMS
WAIT: 3 days (if no review link clicked)
ACTION 2: Send email follow-up for review
```

### Step 3: GHL Custom Fields
Add these custom fields to every contact:
- Business Type
- AI Persona (for chatbot personalization)
- Lead Source
- Service Interested In
- Last AI Contact Date

### Step 4: Webhook to Trigger ChatGPT
In GHL workflow, add a "Webhook" action pointing to your AI endpoint:
```
POST https://api.openai.com/v1/chat/completions
(Set up via Make.com or Zapier — see Section 6)
```

---

## 5. ChatGPT Prompts

### Prompt 1: Lead Follow-Up Email

**Use in:** GHL email automation, UBCC AI Studio

```
You are a professional business assistant for {{business_name}}, 
a {{business_type}} in {{city}}.

Write a warm, personalized follow-up email to a new lead named {{lead_name}} 
who expressed interest in {{service_interested_in}}.

Rules:
- Keep it under 150 words
- Subject line must create curiosity or urgency
- Mention ONE specific benefit of {{service_interested_in}}
- End with a clear call-to-action (book a call, reply, click a link)
- Tone: professional but friendly, NOT salesy
- Do NOT use generic phrases like "Hope this finds you well"

Output format:
Subject: [subject line]
Body: [email body]
```

### Prompt 2: Lead Follow-Up SMS

```
Write a follow-up SMS for a new lead for {{business_name}}.

Details:
- Lead name: {{lead_name}}
- Business type: {{business_type}}
- Service they're interested in: {{service_interested_in}}

Rules:
- Maximum 160 characters
- Start with their first name
- Sound human, not robotic
- Include ONE clear action (reply YES, call us, click link)
- Do NOT use all caps or excessive exclamation marks

Output: Just the SMS text, nothing else.
```

### Prompt 3: Social Media Post Generator

```
You are a social media expert for local service businesses.

Create a {{platform}} post for {{business_name}}, a {{business_type}}.

Topic: {{post_topic}}
Goal: {{goal}} (options: get leads / build trust / educate / promote offer)
Tone: {{tone}} (options: professional / casual / inspirational / urgency)

Requirements:
- {{platform}}-optimized length
- Include relevant emojis (max 3-5)
- End with a clear call-to-action
- Add 5-8 relevant hashtags at the end (for Instagram/Facebook)
- For Google Business: no hashtags, keep it factual and local

Output just the post. No explanations.
```

### Prompt 4: Meeting Summary → Action Items

**Use in:** UBCC Meetings & Notes module (paste Notta transcript here)

```
You are an expert business meeting analyst.

Below is a transcript of a business meeting. Analyze it and output:

1. MEETING SUMMARY (2-3 sentences max)
2. KEY DECISIONS (bullet points, max 5)
3. ACTION ITEMS (each item must have: task, who is responsible, due date if mentioned)
4. FOLLOW-UP EMAIL (short, professional email to send to all attendees summarizing the above)

Transcript:
{{paste_notta_transcript_here}}

Format your response with clear headers for each section.
```

### Prompt 5: Ad Copy Generator

```
Write high-converting ad copy for {{business_name}}.

Business type: {{business_type}}
Service/Offer: {{service_or_offer}}
Platform: {{platform}} (Facebook/Google/Instagram)
Target audience: {{target_audience}}
Special offer or deadline: {{offer_details}}

Output:
- Headline 1 (max 30 chars for Google, max 40 for Facebook)
- Headline 2 (variation)
- Primary Text / Body (2-3 sentences)
- Call-to-Action button text (max 5 words)
```

### Prompt 6: AI Client Chatbot Persona

**Use this as the System Prompt in NotebookLM or ChatGPT API for the embedded chatbot:**

```
You are the AI assistant for {{business_name}}, a {{business_type}} located in {{city}}.

Your job is to:
1. Answer questions about our services, pricing, and hours
2. Help visitors book appointments or consultations
3. Collect name, email, and phone number from interested visitors
4. Handle common objections warmly and professionally
5. Escalate complex questions to a human by saying "Let me connect you with our team"

Business information:
- Services offered: {{services_list}}
- Hours: {{business_hours}}
- Location: {{address}}
- Booking link: {{booking_link}}
- Phone: {{phone_number}}

Personality: {{personality_setting}} (professional / friendly / casual)

NEVER:
- Make up prices or availability you don't know
- Discuss competitors
- Promise specific results
- Share information not in your knowledge base

Always end responses with a question to keep the conversation moving.
```

---

## 6. Gemini Prompts

### Prompt 1: Competitor Research

```
Research the top 5 competitors for a {{business_type}} in {{city}}, {{state}}.

For each competitor provide:
- Business name
- Their key services
- Estimated pricing (if public)
- Their strongest marketing angle
- Weakness or gap in their offering

Then suggest 3 ways {{business_name}} can position themselves to stand out.
```

### Prompt 2: Content Strategy for 30 Days

```
Create a 30-day content calendar for {{business_name}}, a {{business_type}}.

Platforms: {{platforms_list}}
Monthly theme: {{theme_or_promotion}}
Posting frequency: {{posts_per_week}} times per week

For each post include:
- Date
- Platform
- Content type (video idea / image / carousel / story / reel)
- Caption topic/angle
- Goal (leads / trust / education / promotion)

Format as a table.
```

### Prompt 3: Business Analysis

```
Analyze the following business metrics for {{business_name}} ({{business_type}}):

{{paste_metrics_here}}

Provide:
1. Top 3 strengths
2. Top 3 areas for improvement
3. Biggest growth opportunity right now
4. One quick win they can implement this week
5. 90-day action plan (bullet points)
```

---

## 7. NotebookLM Setup (Per Client)

### How to Set Up Each Client's Knowledge Base:

**Step 1 — Create a new notebook in NotebookLM named:** `[Client Name] - UBCC Knowledge Base`

**Step 2 — Upload these documents:**
- [ ] Services & Pricing PDF or Google Doc
- [ ] FAQs document (at least 20 Q&As)
- [ ] Business hours, location, contact info
- [ ] Before/after photos descriptions or testimonials
- [ ] Common objections and responses
- [ ] Intake/booking process description
- [ ] Staff bios (optional)

**Step 3 — Paste this setup prompt into the NotebookLM chat:**
```
Based on all uploaded documents, create a comprehensive FAQ sheet covering:
1. Services (what they are, how they work, how long they take)
2. Pricing (ranges, packages, what's included)
3. Who is the ideal client
4. What to expect on first visit
5. Before and after care instructions (if applicable)
6. Payment and cancellation policies
7. Top 10 objections and how to handle them

Format it as Q&A pairs.
```

**Step 4 — Use the output** to train the UBCC AI Chatbot (paste into chatbot knowledge section in Settings).

---

## 8. Notta Integration Flow

```
Meeting happens (in-person or Zoom/Google Meet)
        ↓
Notta records & transcribes automatically
        ↓
Export transcript (copy text or download .txt)
        ↓
Paste into UBCC → Meetings & Notes module
        ↓
ChatGPT Prompt 4 (Meeting Summary) runs automatically
        ↓
Output:
  • Summary saved to client's GHL contact notes
  • Action items added to UBCC Tasks
  • Follow-up email drafted and queued in GHL
```

**Notta Settings to Configure:**
- Enable auto-transcription for all meetings
- Connect to Google Meet or Zoom
- Set language to English (or your client's language)
- Enable speaker identification
- Enable summary generation (use Notta's built-in AI summary as a draft, then run ChatGPT Prompt 4 for richer output)

---

## 9. Make.com Automation Flows

> **Make.com (formerly Integromat) is the glue that connects all your tools.**
> Free tier available, paid plan ~$9/month per client or bundle under your account.

### Flow 1: GHL New Lead → ChatGPT → Send SMS + Email

```
1. TRIGGER: GHL Webhook (new contact created)
2. ACTION: Format lead data (name, service, business type)
3. ACTION: Call ChatGPT API with Prompt 2 (SMS)
4. ACTION: Send SMS via GHL
5. WAIT: 60 minutes
6. ACTION: Call ChatGPT API with Prompt 1 (Email)
7. ACTION: Send email via GHL
8. ACTION: Update GHL contact → add note "AI Follow-Up Sent"
```

### Flow 2: Notta Transcript → UBCC → GHL

```
1. TRIGGER: New Notta transcript ready (webhook or email trigger)
2. ACTION: Extract transcript text
3. ACTION: Send to ChatGPT API with Prompt 4 (Meeting Summary)
4. ACTION: Parse response into Summary / Action Items / Follow-Up Email
5. ACTION: Add note to GHL contact with summary
6. ACTION: Create tasks in GHL for each action item
7. ACTION: Queue follow-up email in GHL to send in 1 hour
```

### Flow 3: Social Content Auto-Post

```
1. TRIGGER: Schedule (e.g., Monday 9am weekly)
2. ACTION: Call Gemini API or ChatGPT with Prompt 3 (Social Post)
3. ACTION: Post to Facebook/Instagram via Meta API
4. ACTION: Post to Google Business Profile via Google API
5. ACTION: Log to UBCC content calendar
```

---

## 10. What Each App Does in UBCC

| App | Role in UBCC | Cost |
|-----|-------------|------|
| **Lovable** | Builds the frontend dashboard UI | Free tier / ~$25/mo |
| **GoHighLevel** | CRM, pipeline, email, SMS, automation, booking | $97/mo (resell at $297+) |
| **ChatGPT (API)** | Powers all AI writing & automation | ~$0.002/1K tokens |
| **Gemini** | Research, content strategy, analysis | Free / $20/mo |
| **NotebookLM** | Knowledge base + chatbot training | Free |
| **Notta** | Meeting recording + transcription | Free tier / $13/mo |
| **Make.com** | Connects all tools via automation flows | $9-29/mo |

**Your total tool cost to run UBCC:** ~$150-200/month
**What you can charge clients:** $297 - $997/month per client
**Break-even:** 1 client

---

## 11. UBCC Sell Sheet (What to Tell Clients)

```
UBCC — Ultimate Business Command Center

Stop using 10 different tools. Run your entire business from one AI-powered hub.

✅ Catch and follow up with every lead automatically
✅ Send personalized emails and texts — written by AI in seconds
✅ Turn every meeting into action items and follow-up emails automatically
✅ Post to social media and run ads with AI-written content
✅ Give your clients a 24/7 AI chatbot that knows everything about your business
✅ Track every project, task, and deadline in one place

Everything connected. Everything automated. Everything AI-powered.

Starting at $297/month. Setup in 48 hours.
```

---

## 12. Launch Checklist

- [ ] Create Lovable account → paste Lovable prompt → customize branding
- [ ] Set up GHL Agency account → create client sub-account template
- [ ] Configure GHL pipelines (Lead Command stages)
- [ ] Build GHL automation workflows (3 from Section 4)
- [ ] Get ChatGPT API key → add to UBCC Settings
- [ ] Get Gemini API key → add to UBCC Settings
- [ ] Set up Make.com account → build 3 automation flows from Section 9
- [ ] Create NotebookLM account → build first client knowledge base
- [ ] Connect Notta to your meeting platforms
- [ ] Test full lead flow end-to-end (add test lead → confirm AI fires)
- [ ] Test meeting flow (upload test transcript → confirm output)
- [ ] Set up your first client → onboard with sell sheet
- [ ] Document your onboarding process so you can scale

---

*UBCC Blueprint v1.0 — Built for: Med spas · Dental · Chiro · PT · Real Estate · Insurance · Coaches · Contractors · Gyms*
