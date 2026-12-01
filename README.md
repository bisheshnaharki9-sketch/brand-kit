<div align="center">
  <img src="./icons/oniontalk-badge.svg" alt="OnionTalk Official Badge" width="116" height="116" />
  <h1>OnionTalk Brand &amp; Media Kit</h1>
  <p><strong>Official SVG Vector Icons, <code>Onion Mesh</code> WCAG 2.1 AA/AAA Color Tokens, 6 Procedural Theme Palettes &amp; Open Beta Media Guidelines</strong></p>
</div>

---

## 1. Official Vector Logos (`256×256` Zero-Dependency SVG Grid)

| Asset | Preview | File | Primary Usage |
| :--- | :---: | :--- | :--- |
| **App Badge (`oniontalk-badge.svg`)** | <img src="./icons/oniontalk-badge.svg" width="72" alt="Badge" /> | [`icons/oniontalk-badge.svg`](./icons/oniontalk-badge.svg) | App Launcher Tile, Vault Unlock/Create Hero, Browser Favicon, Social Avatars |
| **Minimal Mark (`oniontalk-mark.svg`)** | <img src="./icons/oniontalk-mark.svg" width="72" alt="Mark" /> | [`icons/oniontalk-mark.svg`](./icons/oniontalk-mark.svg) | True negative-space `<mask>` cutout — adapts cleanly across dark (`#0A0E14`) and light (`#F8FAFC`) surfaces, Sidebar Header &amp; Empty State |
| **Android Adaptive Vectors** | <img src="./icons/oniontalk-logo-512.png" width="72" alt="Android 512" /> | [`android/`](./android/) | `ic_launcher_background.xml`, `ic_launcher_foreground.xml`, `ic_launcher_monochrome.xml` (Material You) &amp; `ic_stat_oniontalk.xml` (24dp Status Bar) |

---

## 2. Exact `Onion Mesh` Color Tokens (`onion-talk-web` &amp; Android `Color.kt`)

Machine-readable exports: [`tokens/onion-mesh-tokens.json`](./tokens/onion-mesh-tokens.json) and [`tokens/onion-mesh-tokens.css`](./tokens/onion-mesh-tokens.css).

| CSS Variable (`onion-talk-web`) | Android `Color.kt` Constant | Hex Code | Contrast Ratio | UI Role |
| :--- | :--- | :--- | :--- | :--- |
| `--bg-root` | `TelegramBg` | `#0A0E14` | `18.0:1` (`AAA`) | Root workspace &amp; vault background (*Obsidian Slate*) |
| `--bg-sidebar` | `TelegramSurface` | `#111720` | — | TopAppBar, BottomNav, Sidebar &amp; dialogs |
| `--bg-surface` / `--bg-bubble-in` | `TelegramBubbleIn` / `TelegramInputBar` | `#151C26` | — | Incoming message bubbles, cards &amp; message input bar |
| `--bg-elevated` | `ElevatedCard` | `#1C2533` | — | Dropdown menus, hover states &amp; elevated sheets |
| `--bg-bubble-out` | `TelegramBubbleOut` | `#19375E` | `12.0:1` (`AAA`) | Outgoing E2EE message bubble (*Deep Cobalt*) |
| `--bg-bubble-out-meta` | `TelegramBubbleOutMeta` | `#C8DEFF` | `8.77:1` (`AAA`) | Timestamps &amp; delivery checks inside outgoing bubbles |
| `--accent` | `TelegramPrimary` / `TelegramShieldTor` | `#5899FF` | `6.20:1` (`AA`) | Links, active icons, headings &amp; active Tor shield |
| `--btn-primary` | `TelegramButtonPrimary` / `TelegramFab` | `#1D63DC` | `5.43:1` (`AA`) | Primary CTA buttons &amp; floating action buttons |
| `--btn-primary-hover` | `TelegramPrimaryPressed` | `#174FB3` | — | Pressed / hover primary button state |
| `--lock-green` | `TelegramLock` | `#34D399` | `8.91:1` (`AAA`) | Verified PQC/E2EE lock badge &amp; active voice call indicator |
| `--gold` | `TelegramShieldConnecting` | `#F59E0B` | — | Tor circuit bootstrap / warning indicator |
| `--burn-orange` | `BurnTimerAccent` | `#F97316` | — | Ephemeral `1x` burn-on-read &amp; self-destruct timers |
| `--danger` | `TelegramDanger` | `#C92A2A` | `5.46:1` (`AA`) | Destructive actions, duress wipe &amp; block actions |
| `--text-main` | `TelegramTextPrimary` | `#F4F7FB` | `18.0:1` (`AAA`) | Primary message text, titles &amp; contact names |
| `--text-muted` | `TelegramTextSecondary` | `#94A3B8` | `6.68:1` (`AA`) | Subtitles, timestamps &amp; input placeholders |
| `--divider` | `TelegramDivider` | `#1A2230` | — | `1px` list &amp; split-pane dividers |
| `--border` | `InputBorder` | `#243042` | — | Form input, card &amp; modal borders |

### SVG Icon Gradient Stops
- **`oniontalk-badge.svg` Radial Tile**: `#9333EA` (`0%`) → `#581C87` (`55%`) → `#2E1065` (`100%`) · Inner Core: `#6D28D9` → `#3B0764` · Dots: `#4C1D95`
- **`oniontalk-mark.svg` Linear Cutout**: `#A855F7` (`0%`) → `#7C3AED` (`55%`) → `#4F46E5` (`100%`)

### 6 Live Procedural Constellation Themes (`ONION_THEME_PRESETS`)

| Theme ID | Display Name | Base Canvas Hex | Primary Glow Hex (`RGB`) | Secondary Glow Hex (`RGB`) |
| :--- | :--- | :--- | :--- | :--- |
| `default` | **Onion Mesh** *(Default)* | `#0A0E14` | `#2563EB` (`37, 99, 235`) | `#10B981` (`16, 185, 129`) |
| `sapphire` | **Cobalt Vault** | `#091322` | `#3B82F6` (`59, 130, 246`) | `#1D4ED8` (`29, 78, 216`) |
| `emerald` | **PQC Shield** | `#081915` | `#10B981` (`16, 185, 129`) | `#059669` (`5, 150, 105`) |
| `cyber_purple` | **Tor Night** | `#120D20` | `#8B5CF6` (`139, 92, 246`) | `#6366F1` (`99, 102, 241`) |
| `slate` | **Brushed Slate** | `#10161F` | `#475569` (`71, 85, 105`) | `#334155` (`51, 65, 85`) |
| `amoled` | **Stealth OLED** | `#000000` | `#000000` (`0, 0, 0`) | `#000000` (`0, 0, 0`) |

---

## 3. Live Product Screenshots (`v1.8.2` Build `76` — Android &amp; Web)

| **Android 16 Vault (`New Account` — `ic_oniontalk_logo`)** | **Android 16 App Drawer (`Adaptive Icon`)** |
| :---: | :---: |
| <img src="./screenshots/android-vault-new-account.png" width="280" alt="Android New Account SVG Icon" /> | <img src="./screenshots/android-16-app-drawer.png" width="280" alt="Android 16 App Drawer Adaptive Icon" /> |

| **Web Vault Unlock (`oniontalk-badge.svg`)** | **Web Split-Pane Workspace (`oniontalk-mark.svg`)** |
| :---: | :---: |
| <img src="./screenshots/web-vault-unlock.png" width="430" alt="Web Vault Unlock" /> | <img src="./screenshots/web-workspace-mark.png" width="430" alt="Web Split-Pane Workspace" /> |

<div align="center">
  <img src="./screenshots/svg-icon-system-overview.png" width="880" alt="OnionTalk SVG Icon System Overview" />
</div>

---

## 4. Community Demo &amp; Social Media Guidelines (YouTube, TikTok, X, Instagram)

1. **Honest Open Beta Framing**: Always present OnionTalk transparently as an **Open Beta** sovereign messenger — highlight verifiable engineering facts (zero phone/email sign-up, Tor Hidden Services v3 `.onion` routing, hybrid `X25519 + NIST FIPS 203 ML-KEM-768` E2EE, SQLCipher / `OTPQCV2` Argon2id local vault, `VISIBILITY_SECRET` zero-text OS notifications, and instant tab-hide DOM shredding) without claiming "unhackable" or formal third-party audit completion before one is published.
2. **Visual Consistency**: Use `#0A0E14` (*Obsidian Slate*) backgrounds, `#F4F7FB` crisp typography, `#5899FF` / `#1D63DC` Cobalt UI accents, `#34D399` lock indicators, and the unmodified [`oniontalk-badge.svg`](./icons/oniontalk-badge.svg) / [`oniontalk-mark.svg`](./icons/oniontalk-mark.svg) vectors.
3. **Zero PII in Captures**: Only record fresh demo accounts/CryptoIDs on clean emulators or isolated browser profiles — never expose personal contacts or real conversations.

---

## Credits

- **Core Architecture, Cryptography &amp; Mobile/Rust Engineering**: [@eriktonon](https://github.com/eriktonon)
- **Official `256×256` SVG Icon System (`badge` + `mark`), Anti-Forensic UX Concepts &amp; Brand Kit Collaboration**: [@bisheshnaharki9-sketch](https://github.com/bisheshnaharki9-sketch)
- **Relay Minimum-Version Enforcement (`PR #6`)**: [@BrunoGuimaraesSilva](https://github.com/BrunoGuimaraesSilva)
