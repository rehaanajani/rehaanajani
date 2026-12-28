<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/header-light.svg">
  <img alt="Rehaan Ajani. AI engineer and co-founder of NOETOS, Chennai." src="assets/header-light.svg" width="100%">
</picture>

I build AI products and take them all the way to production. I co-founded [NOETOS](https://noetos.co), where we build MANTRA and TGOI, and I'm the tech lead of [Zuraksha](https://zuraksha.in). Currently interning at [Excellon Software](https://www.excellonsoft.com), Nagpur; previously SDE Intern (AI) at MEDNET Labs. Second-year B.Tech CSE (AI and ML) at SRM.

<a href="https://rehaanajani.me"><img alt="Rehaan Ajani's website" src="assets/website.jpg" width="100%"></a>

**[See the full website ↗](https://rehaanajani.me)**

**9.07** CGPA at SRM · **3,000+** people use MANTRA · **10** companies run on TGOI · **4** hackathon achievements · <!-- count:start -->**73** open-source fixes merged<!-- count:end -->

### Building

<table>
<tr>
<td width="33%" valign="top"><a href="https://zuraksha.in"><img src="assets/zuraksha.jpg" alt="Zuraksha app showing a private QR code" width="100%"></a></td>
<td width="33%" valign="top"><a href="https://noetos.co/mantra/"><img src="assets/mantra-app.jpg" alt="Three MANTRA app screens" width="100%"></a></td>
<td width="33%" valign="top"><a href="https://tgoi.work"><img src="assets/tgoi-chat.jpg" alt="TGOI office chat answering from project files" width="100%"></a></td>
</tr>
<tr>
<td valign="top"><b><a href="https://zuraksha.in">Zuraksha</a></b><br>Digital identity shield. One private code replaces your phone number, and every field is shared only when you approve it. I'm the tech lead and built it end to end.<br><br><sub>React Native, Expo, Supabase, Postgres RLS</sub></td>
<td valign="top"><b><a href="https://noetos.co/mantra/">MANTRA</a></b><br>Private personal intelligence that learns one person's triggers and patterns. Local-first. About 31% of users come back every day.<br><br><sub><a href="https://apps.apple.com/in/app/mantra-personal-intelligence/id6761471323">App Store</a> · <a href="https://play.google.com/store/apps/details?id=com.vms.mantra">Google Play</a></sub></td>
<td valign="top"><b><a href="https://tgoi.work">TGOI</a></b><br>The AI workspace that knows your company. It answers from a team's own documents and shows the source and cost of every answer.<br><br><sub>B2B, 100+ users, 20+ models, auto-routed</sub></td>
</tr>
</table>

### Experience

**[Excellon Software](https://www.excellonsoft.com)** · Intern, Nagpur, on-site · Dec 2026 to now

**[NOETOS Private Limited](https://noetos.co)** · Co-founder and Engineering Lead, Chennai · May 2026 to now
- Own architecture, build, deployment and client delivery.
- Took our first paid engagement from cold call to signed quotation: 11 deliverables as one fixed-price package.
- Started in a hostel room at SRM; now an incorporated company with an office in Guindy.

**MEDNET Labs** · SDE Intern, AI, Nagpur, hybrid · Jul to Oct 2026
- Invoice to GRN: reads the signed e-invoice QR first and calls a vision model only when a document is genuinely unstructured.
- Identity documents: one API for four kinds of ID, with check-digit verification so a misread number is never saved.
- Insurance pre-authorisation: rules first, model only for gaps, taking responses from 20+ seconds to about one.

### Hackathons

<table>
<tr>
<td width="50%" valign="top"><img src="assets/sarvam.jpg" alt="Rehaan presenting patao" width="100%"><br><b>1st, Sarvam Campus × Kivi Build-a-thon</b><br>Sep 2026, solo. Built <a href="https://patao.vercel.app">patao</a>, a voice talking-stage simulator on Sarvam's full speech stack.</td>
<td width="50%" valign="top"><img src="assets/ideathon.jpg" alt="Team California Burrito with their certificates" width="100%"><br><b>1st, Ideathon 3.0</b><br>Oct 2026, team California Burrito. Built <a href="https://github.com/solnikhil/Socius">Socius</a>, an open-source local AI that does the work instead of describing it.</td>
</tr>
<tr>
<td valign="top"><img src="assets/ossome.jpg" alt="The team on stage with the Ossome Hacks cheque" width="100%"><br><b>2nd, Ossome Hacks 3.0</b><br>Apr 2026, 36 hours, ₹10,000. Built <a href="https://github.com/rehaanajani/Sentinel-Shield">Sentinel-Shield</a>, a security layer between AI agents and a trading API.</td>
<td valign="top"><img src="assets/hackblr.jpg" alt="Rehaan with his team behind him at HackBLR" width="100%"><br><b>Top 50, HackBLR 2026, national finalist</b><br>Apr 2026, Bengaluru. Built <a href="https://github.com/rehaanajani/SUPREME">SUPREME</a>, an AI courtroom you argue in by voice.</td>
</tr>
</table>

### Open source

<!-- total:start -->
**73 pull requests merged in 42 projects** since 13 December 2026.
<!-- total:end -->

Most come with a test that fails without the fix. I use AI coding tools for this work.

| Project | What I fixed | Merged by |
| :-- | :-- | :-- |
| **[webpack](https://github.com/webpack/webpack)**<br><sub>66k stars</sub> | Kept function names that the minifier used to drop after logical assignments. Also stopped a false warning about unused aliases. [#24083](https://github.com/webpack/webpack/pull/24083) [#24081](https://github.com/webpack/webpack/pull/24081) | [Alexander Akait](https://github.com/alexander-akait) |
| **[Jitsi Meet](https://github.com/jitsi/jitsi-meet)**<br><sub>30k stars</sub> | Highlighted chat search matches on mobile when the search has extra spaces. [#18766](https://github.com/jitsi/jitsi-meet/pull/18766) | [Damian Minkov](https://github.com/damencho) |
| **[vanilla-extract](https://github.com/vanilla-extract-css/vanilla-extract)**<br><sub>10k stars</sub> | Stopped quoting revert-layer, which broke the CSS keyword. [#1839](https://github.com/vanilla-extract-css/vanilla-extract/pull/1839) | [Adam Skoufis](https://github.com/askoufis) |
| **[Frappe Gantt](https://github.com/frappe/gantt)**<br><sub>6k stars</sub> | Kept all three digits of milliseconds in formatted dates. [#632](https://github.com/frappe/gantt/pull/632) | [Sumit Jain](https://github.com/sumitjain236) |
| **[doggo](https://github.com/mr-karan/doggo)**<br><sub>4.6k stars</sub> | Loaded the documented config file on macOS and Windows, where it was silently ignored. [#280](https://github.com/mr-karan/doggo/pull/280) | [Karan Sharma](https://github.com/mr-karan) |
| **[Pact](https://github.com/pact-foundation)**<br><sub>JS and Go</sub> | Returned the example array from a JavaScript matcher, and respected zero as an example value in Go. [#2088](https://github.com/pact-foundation/pact-js/pull/2088) [#700](https://github.com/pact-foundation/pact-go/pull/700) | [Matt Fellows](https://github.com/mefellows) |
| **[dungbeetle](https://github.com/zerodha/dungbeetle)**<br><sub>Zerodha, 1.3k stars</sub> | Stored long text results instead of failing the whole job. [#91](https://github.com/zerodha/dungbeetle/pull/91) | [Kailash Nadh](https://github.com/knadh) |

<details>
<summary><b>Show more projects</b></summary>

| Project | What I fixed | Merged by |
| :-- | :-- | :-- |
| **[Lion](https://github.com/ing-bank/lion)**<br><sub>ING Bank, 2k stars</sub> | Rounded negative amounts the same way as positive ones. [#3026](https://github.com/ing-bank/lion/pull/3026) | [Thijs Louisse](https://github.com/tlouisse) |
| **[PHP Barcode Generator](https://github.com/picqer/php-barcode-generator)**<br><sub>1.8k stars</sub> | Rejected letters in the first half of EAN and UPC codes. [#231](https://github.com/picqer/php-barcode-generator/pull/231) | [Casper Bakker](https://github.com/casperbakker) |
| **[PostgreSQL JDBC](https://github.com/pgjdbc/pgjdbc)**<br><sub>1.8k stars</sub> | Worked out a line from two points the way PostgreSQL does. [#4580](https://github.com/pgjdbc/pgjdbc/pull/4580) | [Dave Cramer](https://github.com/davecramer) |
| **[Capsize](https://github.com/seek-oss/capsize)**<br><sub>SEEK, 1.7k stars</sub> | Escaped double quotes in font family names. [#277](https://github.com/seek-oss/capsize/pull/277) | [Michael Taranto](https://github.com/michaeltaranto) |
| **[BrowserGym](https://github.com/ServiceNow/BrowserGym)**<br><sub>ServiceNow, 1.5k stars</sub> | Read an agent's code action even when text comes before the code block. [#441](https://github.com/ServiceNow/BrowserGym/pull/441) | [Surya P R](https://github.com/Surya-5555) |
| **[Frappe UI](https://github.com/frappe/frappe-ui)**<br><sub>1.2k stars</sub> | Kept the chosen date range when typed input is invalid. [#1446](https://github.com/frappe/frappe-ui/pull/1446) | [Faris Ansari](https://github.com/netchampfaris) |
| **[Silverstripe](https://github.com/silverstripe)**<br><sub>Framework and assets</sub> | Read a test email's sender as one address, and matched the longest image operation first. [#12134](https://github.com/silverstripe/silverstripe-framework/pull/12134) [#735](https://github.com/silverstripe/silverstripe-assets/pull/735) | [Chloe Sartorelli](https://github.com/ChloeSartorelli), [Michal Kleiner](https://github.com/michalkleiner) |
| **[Laravel Decomposer](https://github.com/lubusIN/laravel-decomposer)**<br><sub>Lubus</sub> | Counted app size correctly when the path contains an excluded folder name. [#46](https://github.com/lubusIN/laravel-decomposer/pull/46) | [Ajit Bohra](https://github.com/ajitbohra) |
| **[Meilisearch JS plugins](https://github.com/meilisearch/meilisearch-js-plugins)**<br><sub>536 stars</sub> | Returned map search results when placeholder search is off. [#1531](https://github.com/meilisearch/meilisearch-js-plugins/pull/1531) | [Laurent Cazanove](https://github.com/Strift) |
| **[open_pdks](https://github.com/fossi-foundation/open-pdks)**<br><sub>Chip design kits</sub> | Joined Verilog lines that end in a single backslash. [#609](https://github.com/fossi-foundation/open-pdks/pull/609) | [Leo Moser](https://github.com/mole99) |
| **[dbt-bouncer](https://github.com/godatadriven/dbt-bouncer)**<br><sub>Xebia</sub> | Read model names from package and versioned references, and ignored comments in a fallback scan. [#1245](https://github.com/godatadriven/dbt-bouncer/pull/1245) [#1243](https://github.com/godatadriven/dbt-bouncer/pull/1243) | [Pádraic Slattery](https://github.com/pgoslatara) |
| **[kubectl-rexec](https://github.com/Adyen/kubectl-rexec)**<br><sub>Adyen</sub> | Copied files inside read-only folders. [#279](https://github.com/Adyen/kubectl-rexec/pull/279) | [n-marton](https://github.com/n-marton) |
| **[Apra Fleet](https://github.com/Apra-Labs/apra-fleet)**<br><sub>Apra Labs, 19 merged</sub> | Installed role agents for Codex and sent work to them. Also fixed resume, billing and uninstall bugs in the agent workflow. [#955](https://github.com/Apra-Labs/apra-fleet/pull/955) [#964](https://github.com/Apra-Labs/apra-fleet/pull/964) [#952](https://github.com/Apra-Labs/apra-fleet/pull/952) | [Apra Labs](https://github.com/Apra-Labs) |
| **[Phoenix](https://github.com/HSF/phoenix)**<br><sub>High-energy physics</sub> | Kept values that sit exactly on the lower limit of a filter. [#1105](https://github.com/HSF/phoenix/pull/1105) | [Edward Moyse](https://github.com/EdwardMoyse) |
| **[carbonapi](https://github.com/bookingcom/carbonapi)**<br><sub>Booking.com</sub> | Corrected negative stops when cutting metric names. [#625](https://github.com/bookingcom/carbonapi/pull/625) | [Denis Zhdanov](https://github.com/deniszh) |
| **[Last Light](https://github.com/nearform/lastlight)**<br><sub>Nearform</sub> | Saved the build files written by script steps. [#576](https://github.com/nearform/lastlight/pull/576) | [Clifton Cunningham](https://github.com/cliftonc) |
| **[MetaSSR](https://github.com/metacall/metassr)**<br><sub>MetaCall</sub> | Escaped project descriptions in new package files. [#278](https://github.com/metacall/metassr/pull/278) | [Fahd Ashour](https://github.com/fahdfady) |
| **[Apertium APy](https://github.com/apertium/apertium-apy)**<br><sub>Translation</sub> | Mapped the Azerbaijani language code to the right standard. [#260](https://github.com/apertium/apertium-apy/pull/260) | [Tino Didriksen](https://github.com/TinoDidriksen) |
| **[cat-vrs-python](https://github.com/ga4gh/cat-vrs-python)**<br><sub>GA4GH</sub> | Matched genomic relations by both code and system. [#56](https://github.com/ga4gh/cat-vrs-python/pull/56) | [Kori Kuzma](https://github.com/korikuzma) |

</details>

Maintainers said: ["Good catch!"](https://github.com/ga4gh/cat-vrs-python/pull/56) (GA4GH) · ["Nice pick up. Thanks for the fix"](https://github.com/seek-oss/capsize/pull/277) (SEEK) · ["Thanks for catching this and adding a test for it!"](https://github.com/lubusIN/laravel-decomposer/pull/46) (Lubus)

#### Recently shipped

<!-- shipped:start -->
- [**graphql-kotlin-codegen**](https://github.com/ExpediaGroup/graphql-kotlin-codegen) · [Escape $ in descriptions so the generated Kotlin compiles](https://github.com/ExpediaGroup/graphql-kotlin-codegen/pull/200) <sub>4 hours ago</sub>
- [**cypress-codegen**](https://github.com/ExpediaGroup/cypress-codegen) · [Infer number type from negative numeric default arguments](https://github.com/ExpediaGroup/cypress-codegen/pull/506) <sub>4 hours ago</sub>
- [**python-utils**](https://github.com/edulinq/python-utils) · [Fixed Timestamp.guess() multiplying small float seconds by 1000 twice.](https://github.com/edulinq/python-utils/pull/16) <sub>4 hours ago</sub>
- [**sbmlutils**](https://github.com/matthiaskoenig/sbmlutils) · [Do not let a submodel inherit the attributes of the top-level model](https://github.com/matthiaskoenig/sbmlutils/pull/606) <sub>5 hours ago</sub>
- [**pkpdsim**](https://github.com/matthiaskoenig/pkpdsim) · [Refuse a ps of an organ which has no tissue to exchange with](https://github.com/matthiaskoenig/pkpdsim/pull/458) <sub>5 hours ago</sub>
<!-- shipped:end -->

<!-- updated:start -->
<sub>Pulled from merged pull requests and commits on public repos. Refreshed every six hours · last run 28 Dec 2026, 11:43 IST</sub>
<!-- updated:end -->

### Selected work

| Project | What it does | Built with |
| :-- | :-- | :-- |
| [**PharmCheck360**](https://pharmcheck360.com) | Hospital pharmacy auditing system: the audit report template, the document set and the public site. | Next.js, TypeScript, Python |
| [**SUPREME**](https://supreme-theta.vercel.app) | AI courtroom. Argue a landmark Supreme Court case by voice while an AI bench rules on objections. [Code](https://github.com/rehaanajani/SUPREME) | React, FastAPI, Qdrant, Vapi |
| [**Socius**](https://github.com/solnikhil/Socius) | Local AI that browses, drafts and books for you, and shows every change before it makes it. | 29 model providers, local models |
| [**patao**](https://patao.vercel.app) | Practise the conversations that scare you with real Indian voices. The server moves the score, not the model. | Saaras v3, Sarvam-105B, Bulbul v3 |
| [**Sentinel-Shield**](https://rehaanajani.me/sentinel) | Fixed rules between an AI agent and a trading API: eight attack surfaces closed. [Code](https://github.com/rehaanajani/Sentinel-Shield) | Python, FastAPI, Gemini |
| [**ETHRALENS**](https://github.com/rehaanajani/ETHRALENS) | Published GitHub Action that fails CI when a smart contract is too expensive for its users. | Node.js, Foundry, Solidity |
| [**Path Finder**](https://rehaanajani.me/path-finder) | Headset tracking that survives sensor failure: 0.20 m of drift against 2.16 m for standard fusion. [Code](https://github.com/rehaanajani/pathfinder-xr) | Python, ONNX |
| [**Paalam**](https://github.com/rehaanajani/paalam) | Turns messy voice notes, photos and forwards into checked actions. | TypeScript, Gemini |
| [**FairShift**](https://github.com/rehaanajani/fairshift) | Shift records workers can ask about by voice in 16 Indian languages. | TypeScript, Gemini, Google Cloud |
| [**OneSocial**](https://github.com/rehaanajani/onesocial) | One idea in, a caption and image for Instagram, LinkedIn and X out. | JavaScript, AWS Bedrock |

### Skills

- **AI and agents**: multi-agent orchestration, RAG over private documents, vector search, real-time voice over WebRTC, provider fallback, policy enforcement
- **Languages**: TypeScript, Python, JavaScript, Java, Solidity, SQL, CSS
- **Frameworks**: React, Next.js, React Native (Expo), Vite, Tailwind, FastAPI, Express, Node, Spring Boot, Electron, Foundry
- **Enterprise**: .NET, C++, Maven, REST APIs, Bash, PowerShell
- **Data and platforms**: Qdrant, Postgres, Supabase, MongoDB, Redis, SQLite, Docker, GitHub Actions, AWS Bedrock, NVIDIA NIM, Vercel, MCP, Claude Code

### Education and certificates

- **SRM Institute of Science and Technology**, Kattankulathur. B.Tech CSE (AI and ML), 2025 to 2029. CGPA 9.07.
- [Certificate of Merit, 1st place, Ideathon 3.0](https://rehaanajani.me/assets/img/ideathon-3-winner.jpg)
- [HackBLR 2026, top 50 national finalist](https://rehaanajani.me/assets/img/hackblr-2026-certificate.jpg)

### Have a role or a project?

[Write to me](mailto:rehaanajani123@gmail.com) · [Website](https://rehaanajani.me) · [Résumé](https://rehaanajani.me/assets/Rehaan-Ajani-Resume.pdf) · [LinkedIn](https://www.linkedin.com/in/rehaan-ajani) · [NOETOS](https://noetos.co)
