<div align="center">
 
<img src="https://capsule-render.vercel.app/api?type=waving&color=0:000000,60:E60012,100:E60012&height=220&section=header&text=MYDAILY&fontSize=78&fontColor=FFFFFF&fontAlignY=38&desc=%E2%99%A0%20The%20Phantom%20Planner%20%E2%99%A0&descSize=22&descAlignY=60&animation=fadeIn" alt="MyDaily banner" width="100%" />
 
<a href="https://mydaily.infinityfreeapp.com">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=700&size=20&duration=3000&pause=900&color=E60012&center=true&vCenter=true&width=620&lines=Take+your+tasks.;Steal+back+your+time.;Never+miss+a+deadline+again." alt="typing tagline" />
</a>
 
<br/>
 
![Laravel](https://img.shields.io/badge/Laravel-13-E60012?style=for-the-badge&logo=laravel&logoColor=white&labelColor=000000)
![PHP](https://img.shields.io/badge/PHP-8.3+-E60012?style=for-the-badge&logo=php&logoColor=white&labelColor=000000)
![MySQL](https://img.shields.io/badge/MySQL-Existing_DB-E60012?style=for-the-badge&logo=mysql&logoColor=white&labelColor=000000)
![Vite](https://img.shields.io/badge/Vite-Assets-E60012?style=for-the-badge&logo=vite&logoColor=white&labelColor=000000)
<br/>
![Firebase](https://img.shields.io/badge/FCM-Push-FFFFFF?style=for-the-badge&logo=firebase&logoColor=E60012&labelColor=000000)
![Cloudflare](https://img.shields.io/badge/Cloudflare-Worker-FFFFFF?style=for-the-badge&logo=cloudflare&logoColor=E60012&labelColor=000000)
![Telegram](https://img.shields.io/badge/Telegram-Bot-FFFFFF?style=for-the-badge&logo=telegram&logoColor=E60012&labelColor=000000)
![WhatsApp](https://img.shields.io/badge/WhatsApp-Bot-FFFFFF?style=for-the-badge&logo=whatsapp&logoColor=E60012&labelColor=000000)
 
**[🎭 Live Hideout](https://mydaily.infinityfreeapp.com)** &nbsp;•&nbsp; **[🚪 Infiltration Route](#-infiltration-route-local-setup)** &nbsp;•&nbsp; **[📨 Calling Cards](#-calling-cards-push-notifications)** &nbsp;•&nbsp; **[🐈 Navigators](#-navigators-whatsapp--telegram-bots)**
 
</div>
 
---
 
<div align="center">
 
```text
╔══════════════════════════════════════════════════════════╗
║                                                          ║
║   Dear Pile of Unfinished Tasks,                         ║
║                                                          ║
║   Your chaos has been noticed. We will steal it          ║
║   and turn it into a tidy, color-coded schedule.         ║
║                                                          ║
║   Expect us at 08:00 Asia/Jakarta.                       ║
║                                                          ║
║                        — MyDaily, Phantom Planner  ♠     ║
║                                                          ║
╚══════════════════════════════════════════════════════════╝
```
 
</div>
 
## 🎭 The Premise
 
MyDaily now runs on **Laravel 13** and keeps using the existing MySQL database and application tables. The Laravel front controller is `public/index.php`. All active user-facing templates, shared navigation, and reusable UI fragments are Blade files under `resources/views`.
 
## 🗝️ The Palace: Features
 
| Palace Room | Codename | What it does |
| :-- | :-- | :-- |
| Authentication | **Mask On** | Sign in with Laravel sessions, validation, and an optional "Ingat saya" remember-me |
| Dashboard | **Safe Room** | Attendance overview |
| Tasks + Daily To-do | **Heists** | One *Tugas* page: recurring tasks, subtasks, Excel import, task images, and per-date daily to-do checklists |
| Finance | **Treasure Vault** | Income/expense tracking, optional item names and prices, receipt scanning with OCR |
| Notes | **Thieves' Log** | Personal notes |
| Calendar | **The Calendar** | Calendar marks and clock settings |
| File Manager | **The Stash** | Upload and organize files |
| Profile & Admin | **Identity** | Profile page and admin database-structure screens |
| Push + Bots | **Calling Cards** | FCM push, Telegram bot, WhatsApp bot, Cloudflare Worker reminders |
 
> Tasks and daily to-dos share the Tugas page while staying in their existing database tables. Combining the interface does **not** migrate or alter stored records.
 
---
 
## 🚪 Infiltration Route (Local Setup)
 
1. Use **PHP 8.3 or newer** with `pdo_mysql`, `mysqli`, and `gd` enabled.
2. Install Node.js and npm, then run `npm install`.
3. Run `composer install`.
4. Copy `.env.example` to `.env`, then set the database connection values for the existing `daily` database.
5. Run `php artisan key:generate`.
6. For local development, run `npm run dev` in one terminal and start the application with `php artisan serve` in another. For a production build, run `npm run build` before serving the application.
 
The Laravel bootstrap connects to the existing `daily` database; it does **not** create, migrate, or delete application tables. Keep a database backup before future schema changes. Vite compiles frontend assets from `resources/` into `public/build/`; the favicon and other static files remain in `public/`. The root Apache rewrite also supports a Laragon document root at the project directory. Existing accounts and application data remain in place, but users must sign in again because Laravel uses its own session format.
 
> ⚠️ **Do not run `php artisan migrate` against an existing `daily` database.** Initial table migrations under `database/migrations` are only for setting up a **new, empty database**. They describe the current `daily` schema and are not a baseline/import operation.
 
### 📋 Daily To-do
 
Daily to-do checklists are stored separately for each user and date. The Daily To-do tab lets users select dates in the current Monday-to-Sunday week. To add the table on an existing deployment, back up the database and run:
 
```bash
php artisan migrate --path=database/migrations/2026_11_10_000001_create_daily_todos_table.php
```
 
---
 
## 💴 Treasure Scanner (Receipt Scanning)
 
The finance page uses **Tesseract.js** to read receipt images in the user's browser. No Tesseract executable or OCR PHP extension is required on the web server.
 
- Accepts JPEG, PNG, and WebP images up to 10 MB.
- The image is processed locally and is **not uploaded to Laravel**.
- Tesseract.js downloads its worker, OCR core, and Indonesian/English language data from jsDelivr on first use and caches language data in the browser, so the first run needs internet access.
- OCR only fills **suggestions** in the transaction form. Users must review the fields and submit to save.
 
Money transactions can optionally include item names and prices. The browser calculates the grand total, and the server recalculates it before saving the transaction and its item details. Apply the new item-table migration when deploying this change:
 
```bash
php artisan migrate --path=database/migrations/2026_10_14_000001_create_money_plan_items_table.php
```
 
Task images require this additive migration:
 
```bash
php artisan migrate --path=database/migrations/2026_10_16_000001_add_image_to_tugas_table.php
```
 
---
 
## 📨 Calling Cards (Push Notifications)
 
Push reminders use **Firebase Cloud Messaging (FCM)** and require the deployed site to use **HTTPS**.
 
<details>
<summary><b>🔥 Firebase setup</b></summary>
 
<br/>
 
In Firebase Console, create a Web App, enable Cloud Messaging, copy its Web App configuration to the `FIREBASE_*` settings in `.env`, and create a Web Push certificate key pair. Set the certificate's public key as `FIREBASE_VAPID_KEY`.
 
For server sending, create a service-account key with permission to send FCM messages. Keep its JSON private: base64-encode the file and set the result as `FIREBASE_SERVICE_ACCOUNT_BASE64` in the hosting environment. **Do not commit the JSON key or share it in chat.** On Windows PowerShell, encode a local key file with:
 
```powershell
[Convert]::ToBase64String([IO.File]::ReadAllBytes("firebase-service-account.json"))
```
 
Set `FIREBASE_PROJECT_ID` to the Firebase project ID and set `PUSH_CRON_SECRET` to a unique random value of at least 32 characters. Generate a value with:
 
```bash
php -r "echo bin2hex(random_bytes(32)), PHP_EOL;"
```
 
After changing environment values, clear Laravel's cached configuration if your deployment uses it. Apply the push tables and build frontend assets when deploying:
 
```bash
php artisan migrate --path=database/migrations/2026_10_19_000001_create_push_notification_tables.php
php artisan migrate --path=database/migrations/2026_10_21_000001_add_reminders_to_tugas_table.php
npm run build
```
 
</details>
 
Users can opt in to device notifications from the bell menu after signing in. The app sends due-date reminders at **08:00 Asia/Jakarta** and user-scheduled task reminders at their selected date and time, only for unfinished main tasks.
 
> 📱 Push delivery also requires each user to grant browser permission on each device. iPhone users need **iOS 16.4 or newer** and must add the site to the Home Screen before enabling web notifications.
 
### ☕ The Hideout: Cloudflare Worker
 
InfinityFree free hosting does not provide a reliable scheduled PHP process and blocks PHP requests to Cloudflare Workers. For scheduled task reminders there is an optional Cloudflare Worker under `cloudflare/push-worker/`; the website can remain on InfinityFree.
 
```mermaid
flowchart LR
    A[🎭 Browser<br/>signed in] -- signed sync ticket --> B[Laravel]
    B -- short-lived ticket --> A
    A -- reminders + FCM tokens --> C[☁️ Worker]
    C --> D[(D1 snapshot)]
    E[⏰ Cron every minute] --> C
    C -- due pushes --> F[📲 Devices]
    C -- reminders + summary --> G[✈️ Telegram]
```
 
Laravel returns a short-lived signed sync ticket and the authenticated browser sends the current reminders and FCM tokens directly to the Worker. The Worker uses D1 for that snapshot and sends due pushes from its Cron Trigger. Its D1 delivery rows are the source of delivery state; the MySQL `tugas.reminder_sent_at` field is **not** updated by the Worker.
 
<details>
<summary><b>🛠️ Deploy the Worker (7 steps)</b></summary>
 
<br/>
 
1. Create a D1 database named `mydaily-reminders` and run `cloudflare/push-worker/schema.sql` in the D1 SQL console.
2. Deploy `cloudflare/push-worker/src/index.js` as the Worker entrypoint.
3. Add a D1 binding named `DB` pointing to `mydaily-reminders`.
4. Add a Cron Trigger with `* * * * *` (once per minute).
5. Add Worker secrets `FIREBASE_SERVICE_ACCOUNT_JSON` (the raw Firebase service-account JSON) and `SYNC_SECRET` (a random secret of at least 32 characters). Add the Worker variable `FIREBASE_PROJECT_ID`.
6. Set `CLOUDFLARE_PUSH_WORKER_URL` to the Worker `workers.dev` URL and `CLOUDFLARE_PUSH_SYNC_SECRET` to the same value as `SYNC_SECRET` in the Laravel environment. Do not expose either secret in frontend code.
7. After deploying those Laravel settings and the latest frontend build, open MyDaily while signed in and activate push on each device. The authenticated browser synchronizes existing reminders and registered FCM tokens on page load. New or edited reminders synchronize after the task form returns to the app. The short-lived ticket is scoped to the signed-in user and is signed by the shared secret; never expose that secret in frontend code.
 
The Worker checks due reminders once per minute. Its D1 table `task_reminder_deliveries` records successful device sends, and `task_reminders.completed_at` indicates that all registered devices and the linked Telegram chat were handled.
 
InfinityFree's cron feature and its browser security challenge make a third-party cron call to the Laravel endpoint unreliable. On another host, the Laravel endpoint `/notifications/cron/due-tasks` still accepts POST requests with `Authorization: Bearer <PUSH_CRON_SECRET>`.
 
</details>
 
<details>
<summary><b>✈️ Telegram through the Worker</b></summary>
 
<br/>
 
The same Worker can receive Telegram updates at `/telegram/webhook` and queue them in D1, so it does not need to call InfinityFree. Re-run `cloudflare/push-worker/schema.sql` in the existing D1 database to add the Telegram queue table; the SQL is safe to run alongside the existing push tables. Apply the additive Worker migration for Telegram push delivery:
 
```bash
npx wrangler d1 migrations apply mydaily-reminders --remote --config cloudflare/push-worker/wrangler.toml
```
 
Worker migration `0004_telegram_media_uploads.sql` adds file metadata to the pending update queue. The Wrangler migration command above applies it to an existing D1 database.
 
The Worker sends task reminders and a daily task/to-do summary to linked Telegram chats from its Cron Trigger, even when MyDaily is closed. Open MyDaily after changing tasks or linking Telegram so the signed browser snapshot can refresh in D1. Incoming Telegram POST updates still wait in the existing queue until MyDaily is opened and processes them.
 
Add Worker secrets `TELEGRAM_BOT_TOKEN` (the active bot token) and `TELEGRAM_WEBHOOK_SECRET` (the same value as Laravel's setting), then deploy the updated Worker. Keep the existing `SYNC_SECRET` unchanged; Laravel uses it to sign short-lived, per-user browser tickets. MySQL remains the source of truth. D1 stores the current reminder snapshot, delivery markers, and temporary Telegram queue entries.
 
Build the latest frontend assets with `npm run build`, then upload the changed Laravel files and the complete `public/build` directory to InfinityFree.
 
Register the webhook from a local project copy whose `.env` has the active bot token and matching webhook secret:
 
```bash
php artisan config:clear
php artisan telegram:webhook-register https://<worker-host>/telegram/webhook
php artisan telegram:webhook-info
```
 
While a user is signed in, MyDaily checks that user's Telegram queue on page load and when the page regains focus. Laravel processes only updates for that user's linked chat (or active pairing code), then the Worker sends the reply back to Telegram. Messages stay queued for up to seven days, but they are not processed while MyDaily is closed; open MyDaily and sign in to process them. Pairing codes still expire after 10 minutes, so open MyDaily while the code is valid to complete a new link.
 
</details>
 
---
 
## 🐈 Navigators: WhatsApp & Telegram Bots
 
### 💬 WhatsApp Bot, "Morgana"
 
The WhatsApp Cloud API integration supports text commands for listing, creating, editing, completing, and deleting the signed-in user's tasks and daily to-dos.
 
- Account linking uses a one-time code that expires after **10 minutes**.
- Deletion commands require the explicit `KONFIRMASI` suffix.
- The bot does not migrate or replace task or to-do records; it adds separate tables for linked phone numbers and webhook message deduplication.
 
On an existing database, back up the database and apply the additive migrations. The daily-to-do migration is needed if it has not already been applied:
 
```bash
php artisan migrate --path=database/migrations/2026_11_10_000001_create_daily_todos_table.php
php artisan migrate --path=database/migrations/2026_11_13_000001_create_whatsapp_bot_tables.php
```
 
In the Meta developer dashboard, configure a WhatsApp Cloud API phone number and a webhook callback to `https://your-domain.example/webhooks/whatsapp`. Subscribe the webhook to the `messages` field. Set these server-side environment variables; **never commit or share the access token or app secret**:
 
```env
WHATSAPP_ACCESS_TOKEN=
WHATSAPP_PHONE_NUMBER_ID=
WHATSAPP_APP_SECRET=
WHATSAPP_VERIFY_TOKEN=
WHATSAPP_GRAPH_API_VERSION=
```
 
Use the Graph API version currently supported by the Meta app. Configure the same random `WHATSAPP_VERIFY_TOKEN` in Meta and the Laravel environment. The webhook verification challenge is checked against that token, and each POST request is authenticated with Meta's `X-Hub-Signature-256` HMAC before it is processed. The callback must be reachable over HTTPS. The hosting environment must also allow outbound HTTPS to `graph.facebook.com` for bot replies; verify this capability with the host because outbound connectivity can vary.
 
After deployment, sign in to MyDaily, open **WhatsApp Bot**, generate a code, and send `TAUTKAN <kode>` to the bot number. Then use `BANTUAN` for available commands. Task completion reuses MyDaily's recurring-task behavior.
 
### ✈️ Telegram Bot, "Oracle"
 
The Telegram bot accepts dedicated slash commands for daily to-dos, including recurring schedules. It only accepts private chats, links through a one-time code, and deduplicates Telegram updates before processing them. Existing task commands remain available.
 
Create a bot with Telegram's `@BotFather`, then configure these environment values on the server. Keep the bot token and webhook secret private. The secret must contain only letters, numbers, underscores, or hyphens:
 
```env
TELEGRAM_BOT_TOKEN=
TELEGRAM_BOT_USERNAME=
TELEGRAM_WEBHOOK_SECRET=
```
 
Apply the Telegram schema migrations and deploy the application over HTTPS. The first migration creates the tables if it has not already run; the second adds retry-safe reply data to an existing installation:
 
```bash
php artisan migrate --path=database/migrations/2026_12_08_000001_create_telegram_bot_tables.php
php artisan migrate --path=database/migrations/2026_12_08_000002_add_reply_data_to_telegram_inbound_updates.php
```
 
Configure the Cloudflare Worker as described above, then register its webhook URL from a local project copy with the bot token and webhook secret in `.env`:
 
```bash
php artisan telegram:webhook-register https://<worker-host>/telegram/webhook
php artisan telegram:webhook-info
```
 
Webhook registration also publishes the command menu in Telegram. Then open the same page as a user, create a link code, and send `/start <kode>` to the bot. When `TELEGRAM_BOT_USERNAME` is set, the page also provides a direct link that starts the bot with the code. Telegram sends updates to the Worker; the authenticated browser transfers eligible updates to Laravel, and the Worker sends replies through Telegram's API. This avoids InfinityFree's outbound-connection and JavaScript-challenge restrictions.
 
Use `/help` in Telegram for the full command guide.
 
<details>
<summary><b>📜 Command list</b></summary>
 
<br/>
 
**Daily to-dos**
 
| Command | Purpose |
| :-- | :-- |
| `/todo [YYYY-MM-DD]` | List to-dos |
| `/todo_add <judul>` | Add a to-do |
| `/todo_add_date YYYY-MM-DD <judul>` | Add a to-do on a specific date |
| `/todo_done <id>` / `/todo_undo <id>` | Complete / undo |
| `/todo_edit <id> [satu\|semua] <judul>` | Edit |
| `/todo_repeat <id> <none\|daily\|weekly\|monthly\|yearly\|days:senin,rabu>` | Set recurrence |
| `/todo_delete <id> [satu\|semua] KONFIRMASI` | Delete |
 
Editing or deleting a recurring series supports `semua`; `satu` affects only the selected occurrence.
 
**Tasks**
 
| Command | Purpose |
| :-- | :-- |
| `/tasks` | List tasks |
| `/task_add <judul>` | Add a task (deadline today) |
| `/task_add_date YYYY-MM-DD <judul>` | Add a task with a deadline |
| `/task_add_no_deadline <judul>` | Add a task without a deadline |
| `/task_edit <id> <judul>` | Edit |
| `/task_deadline <id> YYYY-MM-DD\|hapus` | Set or remove the deadline |
| `/task_repeat <id> <none\|daily\|weekly\|monthly\|yearly>` | Set recurrence |
| `/task_done <id>` / `/task_undo <id>` | Complete / undo |
| `/task_delete <id> KONFIRMASI` | Delete (also removes subtasks) |
 
**Finance**
 
| Command | Purpose |
| :-- | :-- |
| `/money_summary [YYYY-MM]` | Monthly summary |
| `/money_history [YYYY-MM]` | Transaction history |
| `/money_add <income\|expense> <cash\|online> <jumlah> [YYYY-MM-DD] <kategori> [\| catatan]` | Add a transaction |
| `/money_delete <id> KONFIRMASI` | Delete a transaction |
| `/money_limit <cash\|online> <jumlah>` | Set a spending limit |
 
Transaction amounts use digits with an optional decimal point, such as `25000` or `25000.50`.
 
**Files**
 
Send `/upload` to see the file upload guide, then send a supported photo, video, or document in the private bot chat. Files are saved to the linked account's root in File Manager; supported types follow File Manager's allowlist and Telegram's hosted Bot API download limit is **20 MB per file**.
 
</details>
 
---
 
## 🕶️ Stay Hidden: Sessions & Security
 
- Sessions expire after **15 minutes** without a request, and the browser session cookie expires when the browser is closed.
- Apply the remember-token activity migration so the "Ingat saya" option follows the same 15-minute idle timeout:
 
```bash
php artisan migrate --path=database/migrations/2026_10_17_000001_add_last_used_at_to_remember_tokens.php
```
 
- Never commit `.env`, the Firebase service-account JSON, the WhatsApp access token/app secret, the Telegram bot token, or any `SYNC_SECRET` / `PUSH_CRON_SECRET`.
 
## 🗑️ Cut Content
 
The old daily-quest toggle endpoint has no corresponding tables in the active database (`daily_quest` and `achievements` are absent), so it is not exposed as a working Laravel feature without its intended schema.
 
---
 
<div align="center">
 
**♠ &nbsp; Take your time. We'll handle the deadlines. &nbsp; ♠**
 
<sub>Built with stubborn rebellion by <a href="https://github.com/asddd7">asddd7</a></sub>
 
<img src="https://capsule-render.vercel.app/api?type=waving&color=0:E60012,100:000000&height=100&section=footer" alt="footer" width="100%" />
 
</div>
 
