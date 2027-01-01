# 🌟 yangyws 的 GitHub 標記星號分類庫 (Awesome Stars)

[![Stars Count](https://img.shields.io/badge/Total%20Stars-351-blue?style=for-the-badge&logo=github)](https://github.com/yangyws?tab=stars)
[![Last Updated](https://img.shields.io/badge/Last%20Updated-2027-01-01-green?style=for-the-badge)](https://github.com/yangyws)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)](LICENSE)

> 本儲存庫為 **@yangyws** 在 GitHub 上已標記星號（Starred）的優質開源專案全方位分類索引。
> 內建多維度特徵演算法，新加星號自動智慧識別分類，並透過 GitHub Actions 定期自動排程更新。

---

<a id="toc"></a>
## 📑 目錄導覽 (點擊可直接跳轉)

### 📂 [🇹🇼 掌機繁體中文化共存版 (Handheld Coexistence)](#chinese-coexistence) (7)

### 📂 [🎮 掌機遊戲、模擬器與硬體調校 (Handheld Gaming & Emulators)](#handheld-gaming-emulators) (116)
- [掌機系統與前端啟動器 (Launchers & Frontends)](#handheld-launchers) `(26)`
- [開源模擬器專案 (Emulators)](#emulators) `(33)`
- [硬體調校、雙螢幕補丁與遊戲輔助 (Tweaks & Mods)](#tweaks-and-mods) `(28)`
- [Windows 轉譯與相容層 (Windows on ARM & Compatibility)](#windows-compatibility) `(18)`
- [控制器與遊戲輸入周邊 (Controllers & Peripherals)](#controllers-and-peripherals) `(11)`

### 📂 [📡 串流、遠端遙控與跨裝置協作 (Streaming & Remote Control)](#streaming-and-remote-control) (25)
- [Moonlight & Sunshine 生態系](#moonlight-and-sunshine) `(6)`
- [PlayStation / Xbox / 雲端串流](#console-and-cloud-streaming) `(9)`
- [跨裝置控制與桌面協作 (Remote Desktop & Control)](#remote-desktop-and-control) `(10)`

### 📂 [🤖 AI 代理、邊緣運算與開發輔助 (AI Agents & LLM DevTools)](#ai-agents-and-llm-devtools) (142)
- [AI 代理與 Harness 框架 (Agents & Harness)](#ai-agents-and-harness) `(78)`
- [Token 優化、程式碼圖譜與 Skills](#token-optimization-and-skills) `(19)`
- [邊緣 AI 與本地模型推論 (Edge AI & Local Inference)](#edge-ai-and-local-inference) `(28)`
- [文件解析、RAG 與情資視覺化 (Doc Scraping & Intelligence)](#doc-scraping-and-intelligence) `(17)`

### 📂 [🛠️ 系統優化、桌面工具與嵌入式 (System Utilities & IoT)](#system-utilities-and-iot) (57)
- [作業系統優化與瘦身 (OS Optimizer & Debloat)](#os-optimizer-and-debloat) `(20)`
- [實用周邊與日常生產力工具 (Productivity Tools)](#productivity-tools) `(31)`
- [嵌入式硬體與韌體工具 (Embedded & IoT)](#embedded-and-iot) `(6)`

---

<a id="chinese-coexistence"></a>
## 🇹🇼 掌機繁體中文化共存版 (Handheld Coexistence)
*專為 Android 掌機深度客製的台灣繁體中文化與獨立共存版開源專案，支援原生多語系熱切換與一鍵安裝部署。*

| 儲存庫名稱 | 提供程式碼 | 專案定位與亮點特色 |
| :--- | :---: | :--- |
| [**yangyws/megingiard-zh**](https://github.com/yangyws/megingiard/tree/main-zh) | ✅ 是 | Android 掌機雙螢幕與表格巨集板增強輔助模組（繁體中文共存版） |
| [**yangyws/Dolphin-MMJR2-VBI-zh**](https://github.com/yangyws/Dolphin-MMJR2-VBI-zh/tree/main-zh) | ✅ 是 | Dolphin MMJR2 分支，新增 VBI 垂直同步中斷跳過與掌機獨立共存（繁體中文版） |
| [**yangyws/azahar-zh**](https://github.com/yangyws/azahar-zh/tree/main-zh) | ✅ 是 | 基於 Citra 之新世代 3DS 掌機模擬器，支援掌機獨立共存與繁體中文（繁體中文版） |
| [**yangyws/pulse-zh**](https://github.com/yangyws/pulse-zh/tree/main-zh) | ✅ 是 | Android 掌機免 Root CPU/GPU 頻率調校工具，支援掌機獨立共存（繁體中文版） |
| [**yangyws/Cemu-zh**](https://github.com/yangyws/Cemu-zh/tree/main-zh) | ✅ 是 | Wii U 模擬器 Android 移植版，支援掌機獨立共存與 100% 繁體中文（繁體中文版） |
| [**yangyws/PPSSPP-Duo-zh**](https://github.com/yangyws/PPSSPP-Duo-zh) | ✅ 是 | PPSSPP 雙螢幕 PSP 模擬器，支援掌機獨立共存與繁體中文（繁體中文版） |
| [**yangyws/Heimdall-zh**](https://github.com/yangyws/Heimdall-zh) | ❌ 否 | AYN Thor 雙螢幕掌機開源下螢幕助理，支援掌機獨立共存與繁體中文（繁體中文版） |

[⬆ 回到目錄導覽](#toc)

---

<a id="handheld-gaming-emulators"></a>
## 🎮 掌機遊戲、模擬器與硬體調校 (Handheld Gaming & Emulators)
*涵蓋 Android 掌機 (AYN Thor / Odin)、SteamOS、各主機開源模擬器、雙螢幕補丁與 CPU/GPU 頻率調校工具。*

<a id="handheld-launchers"></a>
### 📌 掌機系統與前端啟動器 (Launchers & Frontends)

| 儲存庫名稱 | 提供程式碼 | 專案定位與亮點特色 |
| :--- | :---: | :--- |
| [**rommapp/romm**](https://github.com/rommapp/romm) | ✅ 是 | 美觀且功能強大的自託管 ROM 遊戲庫管理與串流遊玩系統 |
| [**rommapp/argosy-launcher**](https://github.com/rommapp/argosy-launcher) | ✅ 是 | RomM 原生 Android 用戶端，支援行動裝置同步、安裝與啟動遊戲 |
| [**TapiocaFox/Daijishou**](https://github.com/TapiocaFox/Daijishou) | ✅ 是 | Daijishō 復古遊戲啟動器，整合遊戲庫與封面刮削 |
| [**JoeCorrell/DualScreen-Launcher**](https://github.com/JoeCorrell/DualScreen-Launcher) | ❌ 否 | 雙螢幕專用 Android 啟動器 APK 發布頁（適用雙螢幕掌機） |
| [**blacksheepmvp/mjolnir**](https://github.com/blacksheepmvp/mjolnir) | ✅ 是 | 客製化雙螢幕 Android 桌面啟動器 (Mjolnir) |
| [**iisu-network/iiSU**](https://github.com/iisu-network/iiSU) | ❌ 否 | 視覺導向的 Android 掌機專屬啟動器 |
| [**inssekt/CocoonFE**](https://github.com/KansoMirai/CocoonFE) | ✅ 是 | Cocoon 前端啟動器，針對掌機與模擬器打造 |
| [**misobadev/neostation-frontend**](https://github.com/misobadev/neostation-frontend) | ✅ 是 | 跨平台復古模擬遊戲前端系統 (Neostation) |
| [**AverageConsumer/R-Shop**](https://github.com/AverageConsumer/R-Shop) | ✅ 是 | 控制器優先的 Android 復古遊戲管理器，支援串接 RomM 與本地/網路來源 |
| [**armada-os/armada**](https://github.com/armada-os/armada) | ✅ 是 | 類 SteamOS 風格的 ARM 架構掌機 Linux 發行版 |
| [**wang1025475397/Pegasus_GameRomManager**](https://github.com/wang1025475397/Pegasus_GameRomManager) | ❌ 否 | Pegasus 遊戲 ROM 管理工具，支援線上抓取遊戲媒體與封面資訊 |
| [**retrohrai/Releases**](https://github.com/retrohrai/Releases) | ❌ 否 | RetroHR 發布庫，掌機復古遊戲相關支援套件 |
| [**JoeCorrell/wemu-release**](https://github.com/JoeCorrell/wemu-release) | ❌ 否 | wemu 掌機模擬與啟動器發布版本 |
| [**Droid-Deck/DroidDeck**](https://github.com/Droid-Deck/DroidDeck) | ❌ 否 | 將 SteamOS 遊戲體驗帶到 Android 掌機的遊戲前端啟動器 |
| [**KansoMirai/CocoonFE**](https://github.com/KansoMirai/CocoonFE) | ✅ 是 | 掌機遊戲前端啟動器專案 (CocoonFE) |
| [**carcaschoi/tinfoil-json**](https://github.com/carcaschoi/tinfoil-json) | ❌ 否 | Switch Tinfoil JSON 索引與資源清單工具 |
| [**hardwaresteam/BetterFrame**](https://github.com/hardwaresteam/BetterFrame) | ❌ 否 | Steam Frame 掌機／裝置功能擴充與強化工具 |
| [**adrigm/avalon-releases**](https://github.com/adrigm/avalon-releases) | ✅ 是 | A free launcher for Android handhelds. Made for two screens, at home on one. |
| [**iagoesteevezz/toysRust**](https://github.com/iagoesteevezz/toysRust) | ✅ 是 | A lightweight, drop-in replacement for Microsoft PowerToys, written in Rust: 42 Windows utilities in one tiny process. |
| [**EreCore/NX2Phone**](https://github.com/EreCore/NX2Phone) | ✅ 是 | LineageOS 24.0 (Android 17) on Nintendo Switch 2, as a homebrew application. |
| [**iosue-iulianus/retro-ds**](https://github.com/iosue-iulianus/retro-ds) | ✅ 是 | Your favourite classics, with the second screen they never had: Super Nintendo, PlayStation and Dreamcast games on dual-screen Android handhelds (built for the Retroid Pocket Duo). Not a Nintendo DS emulator. |
| [**Lejiww/Triforge**](https://github.com/Lejiww/Triforge) | ✅ 是 | A fan-made port of A Link to the Past to C#, with a launcher, mods and a game editor. Needs your own copy of the game; no file of it is here. Not affiliated with Nintendo. |
| [**RetroidPocket/Retroid_Dual_Screen_Add-on_Support**](https://github.com/RetroidPocket/Retroid_Dual_Screen_Add-on_Support) | ✅ 是 | Retroid Dual Screen Add-on Support |
| [**VaderChen/AppleJuice**](https://github.com/VaderChen/AppleJuice) | ✅ 是 | Apple Silicon Mac 原生 Windows 相容層與啟動器，靜態連結 AppleJuiceKernel 執行 x86/x64 程式並將 Windows API 映射至 macOS 與 Metal |
| [**VivaLaVent/ps5-bazzite-deck**](https://github.com/VivaLaVent/ps5-bazzite-deck) | ✅ 是 | 將 PS5 改造成 Steam 主機：搭載 Bazzite 與 Steam 遊戲模式並支援一鍵更新 |
| [**EstebanPdN/zelda-tmc-3ds**](https://github.com/EstebanPdN/zelda-tmc-3ds) | ✅ 是 | 基於 Project Picori 開發的《薩爾達傳說：縮小帽》Nintendo 3DS 原生移植版 |

[⬆ 回到目錄導覽](#toc)

<a id="emulators"></a>
### 📌 開源模擬器專案 (Emulators)

| 儲存庫名稱 | 提供程式碼 | 專案定位與亮點特色 |
| :--- | :---: | :--- |
| [**shadps4-emu/shadPS4**](https://github.com/shadps4-emu/shadPS4) | ✅ 是 | 適用於 Windows、Linux、macOS 的 PlayStation 4 開源模擬器 (C++) |
| [**weihuoya/citra**](https://github.com/weihuoya/citra) | ✅ 是 | 經典任天堂 3DS 開源模擬器 Android / PC 分支 |
| [**azahar-emu/azahar**](https://github.com/azahar-emu/azahar) | ✅ 是 | 基於 Citra 開發的新一代開源 3DS 模擬器專案 |
| [**AzaharPlus/AzaharPlus**](https://github.com/AzaharPlus/AzaharPlus) | ✅ 是 | Azahar 3DS 模擬器增強分支，提供更多進階特色功能 |
| [**Medard22/Dolphin-MMJR2-VBI**](https://github.com/Medard22/Dolphin-MMJR2-VBI) | ✅ 是 | Dolphin MMJR2 分支，新增 VBI 跳過黑客修正與官方同步補丁 |
| [**SapphireRhodonite/Cemu**](https://github.com/SapphireRhodonite/Cemu) | ✅ 是 | Wii U 模擬器 Cemu 之 Android 移植版本 |
| [**SSimco/Cemu**](https://github.com/SSimco/Cemu) | ✅ 是 | Wii U 模擬器 Cemu 之 Android 移植開源專案 |
| [**mupen64plus-ae/mupen64plus-ae**](https://github.com/mupen64plus-ae/mupen64plus-ae) | ✅ 是 | 經典任天堂 64 (N64) 模擬器 Android 移植版本 (Mupen64Plus AE) |
| [**R-YaTian/DraStic_rev_i18n**](https://github.com/R-YaTian/DraStic_rev_i18n) | ✅ 是 | NDS 模擬器 DraStic 繁中與在地化逆向修正版 |
| [**ARMSX2/ARMSX2**](https://github.com/ARMSX2/ARMSX2) | ✅ 是 | PlayStation 2 模擬器 ARM64 Android 移植專案 |
| [**ARMSX2/ARMSX3**](https://github.com/ARMSX2/ARMSX3) | ✅ 是 | RPCS3 (PS3 模擬器) 之 ARM64 Android 移植專案 |
| [**rfandango/XenDroid**](https://github.com/rfandango/XenDroid) | ✅ 是 | XenDroid 模擬器相關核心與執行環境移植 |
| [**Maddex712/WiiDS**](https://github.com/Maddex712/WiiDS) | ✅ 是 | 在 AYN Thor 原生執行 Wii 與 GameCube 遊戲並支援 NDS 風格雙螢幕的模擬器專案 |
| [**igawa6/eden-duo**](https://github.com/igawa6/eden-duo) | ✅ 是 | 支援雙螢幕掌機的 Eden Nintendo Switch 模擬器分支 |
| [**mkaflowski/PPSSPP-Duo**](https://github.com/mkaflowski/PPSSPP-Duo) | ✅ 是 | 支援雙螢幕顯示的 PPSSPP PSP 模擬器分支 |
| [**NVIDIA/NOCA**](https://github.com/NVIDIA/NOCA) | ✅ 是 | NVIDIA Open Computer Agent (NOCA): a computer-use agent and CLI for desktop, browser, and terminal workflows on isolated target machines. |
| [**rfandango/azahar-rf**](https://github.com/rfandango/azahar-rf) | ✅ 是 | An open-source 3DS emulator project based on Citra. |
| [**kyannon/gba-ds**](https://github.com/kyannon/gba-ds) | ✅ 是 | Dual-screen GBA for your Android or Linux emulation handheld. |
| [**Olmectron/3ds-nx**](https://github.com/Olmectron/3ds-nx) | ✅ 是 | 3DS games you own, recompiled for Nintendo Switch (private while testing) |
| [**RoutineMiku/apkstart**](https://github.com/RoutineMiku/apkstart) | ✅ 是 | Windows 上的安卓应用运行器：双击 APK 即装，应用以独立窗口与桌面图标运行，自持 QEMU 运行时 |
| [**libretro/RetroArch**](https://github.com/libretro/RetroArch) | ✅ 是 | Cross-platform, sophisticated frontend for the libretro API. Licensed GPLv3. |
| [**hrydgard/ppsspp**](https://github.com/hrydgard/ppsspp) | ✅ 是 | A PSP emulator for Android, Windows, Mac, Linux and iOS, written in C++. Want to contribute? Join us on Discord at https://discord.gg/5NJB6dD or just send pull requests / issues. |
| [**danielcamilo1/cemu-plus**](https://github.com/danielcamilo1/cemu-plus) | ✅ 是 | Cemu Android port with Lossless Scaling frame generation |
| [**aedurappa/CemuBones**](https://github.com/aedurappa/CemuBones) | ❌ 否 | Cemu Bones is an Android emulator |
| [**wheresryan22/anatomy**](https://github.com/wheresryan22/anatomy) | ✅ 是 | An agent skill for creating detailed, interactive isometric illustrations of real-world machines and complex systems. Generates polished SVGs with optional WebGL shaders and 3D effects. |
| [**google-research/harness2**](https://github.com/google-research/harness2) | ✅ 是 | 暫無描述 |
| [**Roberto-Nessy/OoT3D_Standalone_Free_Cam**](https://github.com/Roberto-Nessy/OoT3D_Standalone_Free_Cam) | ✅ 是 | 暫無描述 |
| [**Eglantine-Community/Eglantine**](https://github.com/Eglantine-Community/Eglantine) | ✅ 是 | 支援 Windows、Linux 與 macOS 的實驗性 Switch 2 模擬器 |
| [**phforner0/Xendroid-Plus**](https://github.com/phforner0/Xendroid-Plus) | ✅ 是 | Xendroid 強化分支，推進 Android 平台的 Xbox 360 模擬效能、遊戲相容性與影音表現 |
| [**EstebanPdN/starwing-3ds**](https://github.com/EstebanPdN/starwing-3ds) | ✅ 是 | 基於 Starfox Enhanced 的 SNES《星際火狐》Nintendo 3DS 雙螢幕移植版 |
| [**EstebanPdN/zelda-alttp-3ds**](https://github.com/EstebanPdN/zelda-alttp-3ds) | ✅ 是 | 基於 zelda3 的《薩爾達傳說：眾神的三角神力》Nintendo 3DS 雙螢幕移植版 |
| [**abduzeedo/mapc-engine**](https://github.com/abduzeedo/mapc-engine) | ✅ 是 | MaPC 的開源遊戲執行核心：整合 Wine 引擎、圖形後端、商店串接與 mapc CLI |
| [**nachoverdon/Dolphin-MMJR2**](https://github.com/nachoverdon/Dolphin-MMJR2) | ✅ 是 | Dolphin MMJR2（GameCube / Wii 模擬器 Android 效能優化分支） |

[⬆ 回到目錄導覽](#toc)

<a id="tweaks-and-mods"></a>
### 📌 硬體調校、雙螢幕補丁與遊戲輔助 (Tweaks & Mods)

| 儲存庫名稱 | 提供程式碼 | 專案定位與亮點特色 |
| :--- | :---: | :--- |
| [**lonewolf0622/HelixSR**](https://github.com/lonewolf0622/HelixSR) | ✅ 是 | 讓舊顯示卡與 Steam Deck 透過一般 GPU Compute Shader 執行 DLSS 與 FSR 4 超解析及補幀 |
| [**keiretrogaming/pulse**](https://github.com/keiretrogaming/pulse) | ✅ 是 | Android 掌機 CPU/GPU 頻率調節工具（免 Root / PServer 調校） |
| [**stormpanda/megingiard**](https://github.com/stormpanda/megingiard) | ✅ 是 | Android 掌機效能與驅動增強輔助模組 |
| [**magiobus/thortranslate**](https://github.com/magiobus/thortranslate) | ✅ 是 | AYN Thor 掌機專用螢幕即時 OCR 翻譯與解說工具 |
| [**PerryKum/ImageOverlay**](https://github.com/PerryKum/ImageOverlay) | ✅ 是 | Android 掌機全域邊框與螢幕遮罩覆蓋工具 |
| [**samyost1/tmc-android**](https://github.com/samyost1/tmc-android) | ✅ 是 | AYN Thor 薩爾達傳說：不可思議的帽子 雙螢幕模組（下螢幕地圖/背包） |
| [**samyost1/zelda3-android**](https://github.com/samyost1/zelda3-android) | ✅ 是 | 薩爾達傳說：眾神的三角神力 Android 原生反編譯移植版 |
| [**viik4/iisu-asset-tool**](https://github.com/viik4/iisu-asset-tool) | ✅ 是 | 跨平台遊戲封面與客製化啟動器資源處理工具 |
| [**FrankBarretta/LSFG-Android**](https://github.com/FrankBarretta/LSFG-Android) | ❌ 否 | Lossless Scaling 幀生成演算法之 Android 應用實驗專案 |
| [**rakanki911/DLSS5-Swapper**](https://github.com/rakanki911/DLSS5-Swapper) | ❌ 否 | 一鍵安裝、調節與還原遊戲中 DLSS / FSR / XeSS 檔案與 OptiScaler 支援 |
| [**xXJSONDeruloXx/decky-dlss-enabler**](https://github.com/xXJSONDeruloXx/decky-dlss-enabler) | ✅ 是 | SteamOS / Steam Deck 之 DLSS Enabler 外掛補丁工具 |
| [**TexturesGuide/ALBW_4K_Setup**](https://github.com/TexturesGuide/ALBW_4K_Setup) | ❌ 否 | 薩爾達傳說：眾神的三角神力 2 4K 高畫質材質包設定指南 |
| [**TexturesGuide/MM3D_4K_SetupGuide**](https://github.com/TexturesGuide/MM3D_4K_SetupGuide) | ❌ 否 | 薩爾達傳說：穆修拉的面具 3D 4K 材質套件設定指南 |
| [**TexturesGuide/SM3DL_4K_SetupGuide**](https://github.com/TexturesGuide/SM3DL_4K_SetupGuide) | ❌ 否 | 超級瑪利歐 3D 大陸 4K 材質套件設定指南 |
| [**TexturesGuide/OoT3D_4K_SetupGuide**](https://github.com/TexturesGuide/OoT3D_4K_SetupGuide) | ❌ 否 | 薩爾達傳說：時之笛 3D 4K 高解析度材質包設定指南 |
| [**TwilitRealm/dusklight**](https://github.com/TwilitRealm/dusklight) | ✅ 是 | 經典冒險遊戲 PC 與現代掌機移植專案 |
| [**igawa6/dusklight**](https://github.com/igawa6/dusklight) | ✅ 是 | Dusklight 移植專案之社群維護分支 |
| [**huangqian8/SwitchScript**](https://github.com/huangqian8/SwitchScript) | ✅ 是 | 任天堂 Switch 大氣層客製化引導整合包產生指令碼 |
| [**easyworld/hekate**](https://github.com/easyworld/hekate) | ✅ 是 | 任天堂 Switch 繁體/簡體中文圖形介面引導載入程式 (Hekate) |
| [**rushiranpise/Shizuku-Next**](https://github.com/rushiranpise/Shizuku-Next) | ✅ 是 | 功能更豐富的 Shizuku 分支版本，強化設定流程、穩定度、介面與更多啟動方式 |
| [**gaho727/rockmanx-survivors**](https://github.com/gaho727/rockmanx-survivors) | ❌ 否 | 洛克人 X 主題倖存者風格同人遊戲專案 |
| [**ezBuilder/modiv**](https://github.com/ezBuilder/modiv) | ✅ 是 | 26 native macOS flagship studios in one ~47 MB Swift + Rust app. Replaces $1,227/yr of paid utilities (Logi Options+, BetterDisplay, Rectangle, Paste, CleanMyMac). 0-Byte uninstall, GPL-3.0. |
| [**Cosmo/pectin**](https://github.com/Cosmo/pectin) | ✅ 是 | Run macOS directly on Raspberry Pi 5, Compute Module 5 and Raspberry Pi 500+ with hardware-accelerated Metal graphics and native hardware integration. |
| [**locutus5382/Heimdall**](https://github.com/locutus5382/Heimdall) | ✅ 是 | We analyze how the handheld behaves, not how many frames the game renders. Read-only telemetry collector, session Start/Stop, a foreground recorder process, CPU/GPU temperatures and loads, frequency readings, RAM measurements, a Quick Settings tile, and CSV export. No network access. No root. absolutely closed app with no outside communication. |
| [**magnitudedev/magnitude**](https://github.com/magnitudedev/magnitude) | ✅ 是 | Open source inference engine that spreads models across your GPU, RAM, and SSD so they run on everyday Macs and PCs. Works on Apple Silicon, NVIDIA, AMD, Intel, or just a CPU. |
| [**Niko1221/Strata**](https://github.com/Niko1221/Strata) | ✅ 是 | Big AI models on any consumer hardware: one-click install for Windows / Linux / Mac. Strata inference engine supports all Intel, AMD, Nvidia and Apple hardware. |
| [**Sanster/IOPaint**](https://github.com/Sanster/IOPaint) | ✅ 是 | 由先進 AI 模型驅動的圖片修補工具，可移除照片中的多餘物件、瑕疵或路人（支援 Stable Diffusion 重繪） |
| [**wesbos/3d-model-anything**](https://github.com/wesbos/3d-model-anything) | ✅ 是 | 利用 iPhone LiDAR 與照片拍攝重建可編輯的 Three.js 3D 房間模型並在瀏覽器中瀏覽 |

[⬆ 回到目錄導覽](#toc)

<a id="windows-compatibility"></a>
### 📌 Windows 轉譯與相容層 (Windows on ARM & Compatibility)

| 儲存庫名稱 | 提供程式碼 | 專案定位與亮點特色 |
| :--- | :---: | :--- |
| [**WinNative-Emu/WinNative**](https://github.com/WinNative-Emu/WinNative) | ❌ 否 | Android 平台上直接執行 Windows 遊戲之原生環境工具 |
| [**utkarshdalal/GameNative**](https://github.com/utkarshdalal/GameNative) | ✅ 是 | Android 上原生執行 Steam、Epic、GOG 等 PC 遊戲的啟動與相容層 |
| [**brunodev85/winlator**](https://github.com/brunodev85/winlator) | ✅ 是 | 經典 Android 執行 Windows (x86_64) 應用程式與 PC 遊戲之轉譯容器 |
| [**Producdevity/gamehub-lite**](https://github.com/Producdevity/gamehub-lite) | ✅ 是 | GameHub Lite 社群維護修改版，支援掌機遊戲啟動 |
| [**The412Banner/BannerHub**](https://github.com/The412Banner/BannerHub) | ✅ 是 | GameHub ReVanced 增強版，擴展 GOG、Epic 支援與介面自訂 |
| [**kksimp/Mac.apk**](https://github.com/kksimp/Mac.apk) | ✅ 是 | 在 Apple Silicon Mac 上原生執行 Android 應用程式的工具 |
| [**LiberNT/LiberNT**](https://github.com/LiberNT/LiberNT) | ✅ 是 | 以 C 語言開發的自由開源 Windows 相容作業系統 |
| [**Rayekkk/FSR4Injector**](https://github.com/Rayekkk/FSR4Injector) | ✅ 是 | AMD's official FSR 4.1 in FSR 3.1+ games, for Decky Loader on SteamOS: built for RDNA 3.5 handhelds like the Legion Go 2, under Proton. One switch per game, a check that it really ran, clean rollback, no OptiScaler. |
| [**wesmar/wsa-next**](https://github.com/wesmar/wsa-next) | ✅ 是 | WSA-Next：支援 Windows 11 的 Android 15 子系統（內建 Google Play、藍牙、Windows Hello 指紋與一鍵安裝） |
| [**ValveSoftware/Proton**](https://github.com/ValveSoftware/Proton) | ✅ 是 | Valve 官方基於 Wine 與各組件打造的 Steam Play Windows 遊戲相容層 |
| [**eugeniosegala/MAKO**](https://github.com/eugeniosegala/MAKO) | ✅ 是 | 基於 Vulkan 的新一代 Linux 遊戲圖形層，為 Steam Deck 與桌面 Linux 帶來補幀與畫質縮放 |
| [**libracoder/kiri**](https://github.com/libracoder/kiri) | ✅ 是 | 支援 macOS、Windows 與 Linux 的輕量快速容器執行環境，並內建免費 Ngrok 替代方案 |
| [**kuscholar/iDeck**](https://github.com/kuscholar/iDeck) | ✅ 是 | 將 Steam Big Picture 大螢幕遊戲體驗帶到 iOS 裝置 |
| [**fxgl/steamac**](https://github.com/fxgl/steamac) | ✅ 是 | 在 Apple Silicon Mac 上透過輕量虛擬機（libkrun + Venus + MoltenVK）執行 Valve 官方 ARM64 SteamOS |
| [**KytyPS5/KytyPS5**](https://github.com/KytyPS5/KytyPS5) | ✅ 是 | 支援 Windows、Linux 與 macOS 的 PlayStation 5 轉譯相容層 |
| [**tarek369/KytyPS5-Android**](https://github.com/tarek369/KytyPS5-Android) | ✅ 是 | KytyPS5 Android 移植版：透過 FEXCore JIT 與 Mesa Turnip/Adreno 在 Android ARM64 執行 PS5 遊戲 |
| [**erickmendes22/KytyPS5Plus-Android**](https://github.com/erickmendes22/KytyPS5Plus-Android) | ✅ 是 | KytyPS5 Android 強化移植版：透過 FEXCore JIT 與 Mesa Turnip/Adreno 在 Android ARM64 執行 PS5 遊戲 |
| [**boykopovar/AnyPS5**](https://github.com/boykopovar/AnyPS5) | ✅ 是 | 將 PS5 執行檔自動移植至 Linux 與 Windows 的工具 |

[⬆ 回到目錄導覽](#toc)

<a id="controllers-and-peripherals"></a>
### 📌 控制器與遊戲輸入周邊 (Controllers & Peripherals)

| 儲存庫名稱 | 提供程式碼 | 專案定位與亮點特色 |
| :--- | :---: | :--- |
| [**ddeverill/SteamlessController**](https://github.com/ddeverill/SteamlessController) | ✅ 是 | 讓 2026 Steam Controller 與各類手把在非 Steam 環境中完美對應支援 |
| [**awalol/DS5Dongle**](https://github.com/awalol/DS5Dongle) | ✅ 是 | 將 Raspberry Pi Pico 2 W 轉為 DualSense 5 藍牙無線接收器 |
| [**OpenStickCommunity/GP2040-CE**](https://github.com/OpenStickCommunity/GP2040-CE) | ✅ 是 | 基於 RP2040 的開源多平台低延遲搖桿/格鬥手把韌體 |
| [**sezanzeb/input-remapper**](https://github.com/sezanzeb/input-remapper) | ✅ 是 | Linux / 掌機裝置按鍵映射與巨集客製化工具 |
| [**SplitScreen-Me/splitscreenme-nucleus**](https://github.com/SplitScreen-Me/splitscreenme-nucleus) | ✅ 是 | Nucleus Co-op 本地多人分割螢幕同樂多開管理工具 |
| [**azijnwater/Voimathor**](https://github.com/azijnwater/Voimathor) | ✅ 是 | Voimathor is one app for the AYN Thor: power, fan, sleep, stick lights, instant replay and the bottom-screen panel. |
| [**AprilNEA/OpenLogi**](https://github.com/AprilNEA/OpenLogi) | ✅ 是 | ⚡️A native, local-first alternative to Logitech Options+, written in Rust 🦀 — remap buttons, DPI, and SmartShift over HID++. No account, no telemetry. |
| [**Hidotu-Labs/AvoryOS**](https://github.com/Hidotu-Labs/AvoryOS) | ✅ 是 | 64 bit Open source Operating System that is compatible with linux ABI https://discord.gg/2kdRMbjTfu |
| [**DM74164/TaskbarPopup**](https://github.com/DM74164/TaskbarPopup) | ✅ 是 | Windows 10/11即用即走式任务栏：窗口最大化时自动藏起任务栏并铺满屏幕，使用按键快捷呼出迷你任务栏。Windows 10/11 Use-and-Go Taskbar: auto-hides and lets the window fill the screen whenever it's maximized; a hotkey instantly summons a mini taskbar. |
| [**playportdev/playport**](https://github.com/playportdev/playport) | ✅ 是 | 在未越獄的 iPhone 上本機執行 64 位元與 32 位元 Windows 遊戲（免串流、免雲端） |
| [**distilledorion-sketch/Initial-D-Arcade-Stage-3-Reimagined**](https://github.com/distilledorion-sketch/Initial-D-Arcade-Stage-3-Reimagined) | ✅ 是 | 以 Unity 重製的《頭文字D Arcade Stage 3》粉絲專案，支援原生玩法、線上對戰與排行榜重播 |

[⬆ 回到目錄導覽](#toc)

---

<a id="streaming-and-remote-control"></a>
## 📡 串流、遠端遙控與跨裝置協作 (Streaming & Remote Control)
*包含 Moonlight/Sunshine 高畫質低延遲串流、PlayStation/Xbox 遙控串流用戶端，以及 scrcpy、RustDesk 跨裝置遙控。*

<a id="moonlight-and-sunshine"></a>
### 📌 Moonlight & Sunshine 生態系

| 儲存庫名稱 | 提供程式碼 | 專案定位與亮點特色 |
| :--- | :---: | :--- |
| [**Axixi2233/Sunshine**](https://github.com/Axixi2233/Sunshine) | ✅ 是 | 自託管遊戲串流伺服端 Sunshine 社群最佳化版本 |
| [**Axixi2233/moonlight-qt**](https://github.com/Axixi2233/moonlight-qt) | ✅ 是 | Moonlight PC 端 (Windows/Mac/Linux) 增強自訂版 |
| [**Axixi2233/moonlight-android**](https://github.com/Axixi2233/moonlight-android) | ✅ 是 | Moonlight Android 端阿西西修改版（掌機觸控與效能優化） |
| [**moonlight-stream/moonlight-android**](https://github.com/moonlight-stream/moonlight-android) | ✅ 是 | Moonlight 官方 Android GameStream 串流用戶端 |
| [**moonlight-stream/moonlight-qt**](https://github.com/moonlight-stream/moonlight-qt) | ✅ 是 | Moonlight 官方 PC (Qt) GameStream 串流用戶端 |
| [**moonlight-stream/moonlight-ios**](https://github.com/moonlight-stream/moonlight-ios) | ✅ 是 | Moonlight 官方 iOS / Apple TV GameStream 串流用戶端 |

[⬆ 回到目錄導覽](#toc)

<a id="console-and-cloud-streaming"></a>
### 📌 PlayStation / Xbox / 雲端串流

| 儲存庫名稱 | 提供程式碼 | 專案定位與亮點特色 |
| :--- | :---: | :--- |
| [**Geocld/PeaSyo-rs**](https://github.com/Geocld/PeaSyo-rs) | ✅ 是 | 高效能 Android PlayStation 遠端遊玩用戶端 (Rust 核心) |
| [**Geocld/PeaSyo**](https://github.com/Geocld/PeaSyo) | ✅ 是 | 次世代開源 Android PlayStation 遠端串流用戶端 |
| [**Geocld/PeaSyo4Desk**](https://github.com/Geocld/PeaSyo4Desk) | ✅ 是 | PlayStation 桌面端遠端遊玩用戶端 (PeaSyo Desktop) |
| [**Geocld/XStreaming**](https://github.com/Geocld/XStreaming) | ✅ 是 | 開源 Xbox 遠端遊玩與雲端串流用戶端 (Android) |
| [**Geocld/XStreamingDesktop**](https://github.com/Geocld/XStreamingDesktop) | ✅ 是 | 開源 Xbox 桌面端串流應用程式 (Electron / TypeScript) |
| [**streamingdv/PSPlay-Application-Hosting**](https://github.com/streamingdv/PSPlay-Application-Hosting) | ❌ 否 | PXPlay / PSPlay 官方遠端串流發布庫 |
| [**OpenCloudGaming/OpenNOW**](https://github.com/OpenCloudGaming/OpenNOW) | ✅ 是 | 開源第三方 GeForce NOW 串流客戶端 (OpenNOW) |
| [**Steam-Headless/docker-steam-headless**](https://github.com/Steam-Headless/docker-steam-headless) | ✅ 是 | 無頭 (Headless) Steam Docker 映像檔，支援 NVIDIA GPU 串流 |
| [**alvr-org/ALVR**](https://github.com/alvr-org/ALVR) | ✅ 是 | 透過 Wi-Fi 將 PC VR 遊戲無線串流至獨立 VR 頭戴顯示器 (如 Quest) |

[⬆ 回到目錄導覽](#toc)

<a id="remote-desktop-and-control"></a>
### 📌 跨裝置控制與桌面協作 (Remote Desktop & Control)

| 儲存庫名稱 | 提供程式碼 | 專案定位與亮點特色 |
| :--- | :---: | :--- |
| [**Genymobile/scrcpy**](https://github.com/Genymobile/scrcpy) | ✅ 是 | 透過 USB / TCP-IP 投射與控制 Android 裝置螢幕（低延遲、高解析度） |
| [**rustdesk/rustdesk**](https://github.com/rustdesk/rustdesk) | ✅ 是 | 開源全平台遠端桌面連線工具，支援自建伺服器 |
| [**deskflow/deskflow**](https://github.com/deskflow/deskflow) | ✅ 是 | 在多台電腦之間共享一套鍵盤與滑鼠（Synergy/Barrier 開源繼承者） |
| [**tetheron/tetheron**](https://github.com/tetheron/tetheron) | ✅ 是 | 以 Rust 開發的跨網路 Android 連接 Linux 桌面協作工具（對標 Windows 手機連結） |
| [**Saffsanity/sill**](https://github.com/Saffsanity/sill) | ✅ 是 | 免伺服器開源工具：將 Mac 任一視窗即時投射到 iPhone / iPad 並支援觸控、Apple Pencil、觸控板與鍵盤 |
| [**jqssun/android-airplay-server**](https://github.com/jqssun/android-airplay-server) | ✅ 是 | 首款支援鏡像、影片與音訊的 Android 開源 AirPlay 接收伺服器 |
| [**tailscale/tailcat**](https://github.com/tailscale/tailcat) | ✅ 是 | 透過 Tailscale 資料平面運作（免控制平面）的類 netcat 網路傳輸工具 |
| [**net-merge/net-merge**](https://github.com/net-merge/net-merge) | ✅ 是 | 在 Windows、macOS、Linux 與 Android 同時整合 Wi-Fi、有線網路與行動網路的連線負載平衡工具 |
| [**InukaAsith/TwinDesk**](https://github.com/InukaAsith/TwinDesk) | ✅ 是 |  All your computers and your phone/iPhone, working as one desk. Screens, apps, files, clipboard, calls, texts, notifications, mouse and keyboard, shared between Mac, Windows, Linux , Android, Web and ios / ipados . Free and open source. No account, no cloud, and no shared network needed. |
| [**LewisOrton/tailremote**](https://github.com/LewisOrton/tailremote) | ✅ 是 | The fastest remote desktop. 0.5 MB native host (macOS · Windows · Linux), ultra-low-latency, butter smooth, over Tailscale & LAN. |

[⬆ 回到目錄導覽](#toc)

---

<a id="ai-agents-and-llm-devtools"></a>
## 🤖 AI 代理、邊緣運算與開發輔助 (AI Agents & LLM DevTools)
*涵蓋自主 AI Agent 框架、Claude Code / Codex 擴展能力、邊緣裝置小模型推論與網頁/文件爬蟲解析。*

<a id="ai-agents-and-harness"></a>
### 📌 AI 代理與 Harness 框架 (Agents & Harness)

| 儲存庫名稱 | 提供程式碼 | 專案定位與亮點特色 |
| :--- | :---: | :--- |
| [**affaan-m/ECC**](https://github.com/affaan-m/ECC) | ✅ 是 | AI Agent 執行環境效能最佳化系統，賦予 Claude Code / Cursor 技能與長效記憶 |
| [**NousResearch/hermes-agent**](https://github.com/NousResearch/hermes-agent) | ✅ 是 | Nous Research 開源自主 AI 代理系統 (Hermes Agent) |
| [**NousResearch/hermes-plugin-backsearch**](https://github.com/NousResearch/hermes-plugin-backsearch) | ✅ 是 | Hermes Agent 外掛：提供時間切片歷史新聞搜尋與擷取 |
| [**AstrBotDevs/AstrBot**](https://github.com/AstrBotDevs/AstrBot) | ✅ 是 | 多平台社群軟體 (Discord/Telegram 等) AI 代理與 LLM 外掛框架 |
| [**agenvoy/Agenvoy**](https://github.com/pardnchiu/Agenvoy) | ✅ 是 | 單一 Go 執行檔自託管 AI 代理，具備自我修復工具與沙盒測試能力 |
| [**bytedance/UI-TARS-desktop**](https://github.com/bytedance/UI-TARS-desktop) | ❌ 否 | 多模態 GUI 視覺操控 AI 代理框架 (UI-TARS) |
| [**onyx-dot-app/onyx**](https://github.com/onyx-dot-app/onyx) | ✅ 是 | 企業級開源 AI 知識庫檢索與多模型對話平台 (原 Danswer) |
| [**dongsheng123132/u-claw**](https://github.com/dongsheng123132/u-claw) | ✅ 是 | OpenClaw AI 助理離線免安裝整合環境 |
| [**shengyu-meng/ClawLibrary**](https://github.com/shengyu-meng/ClawLibrary) | ✅ 是 | 2D 像素遊戲風格的 AI 代理控制中心與視覺化介面 |
| [**anthropics/financial-services**](https://github.com/anthropics/financial-services) | ✅ 是 | Anthropic 官方金融服務相關 AI 應用與工具資源 |
| [**0x0funky/agent-sprite-forge**](https://github.com/0x0funky/agent-sprite-forge) | ✅ 是 | Agent skills that make 2D game assets: pixel art characters, spritesheets, character animation, tilemaps, effects and whole games you can play in the browser. An AI sprite generator for Claude Code, Codex, Grok and Antigravity, with export to Godot, Unity and Tiled. |
| [**DietrichGebert/ponytail**](https://github.com/DietrichGebert/ponytail) | ✅ 是 | Makes your AI agent think like the laziest senior dev in the room. The best code is the code you never wrote. |
| [**kajisho5/ffmpeg-skill**](https://github.com/kajisho5/ffmpeg-skill) | ✅ 是 | Video editing for AI agents: say what should change, one call makes it with FFmpeg on your machine and checks the file. Captions, vertical, pauses out, loudness. For Claude Code, Cursor and Codex. No cloud, no API keys. |
| [**marcohildebrandmh-ops/booca-all-sports**](https://github.com/marcohildebrandmh-ops/booca-all-sports) | ✅ 是 | Free 3D compendium of human movement: one muscle figure, man or woman, 414 sports, 1,928 motions. See which muscle works, live in the browser. Refine motions with your own AI (MCP + skills). For animation, games and learning. Not medical or training advice, most muscle values are calculated. Read DISCLAIMER.md. |
| [**saadkamal/opensky**](https://github.com/saadkamal/opensky) | ✅ 是 | The best open-source alternative to OpenAI Skydive for macOS, Windows and Linux. Control your desktop by voice or text with ChatGPT or Gemini Live, or run offline with Ollama and Whisper. |
| [**DeusData/codebase-memory-mcp**](https://github.com/DeusData/codebase-memory-mcp) | ✅ 是 | Local code intelligence for developers and AI agents. Connect code, docs and infrastructure in a persistent graph, with CBM Lens, MCP tools, agent integrations and change-aware test selection. |
| [**trailhq/Trail-Code**](https://github.com/trailhq/Trail-Code) | ✅ 是 | Run 10x more Claude Code/Codex sessions without losing track. Answer them all from one place. Share a live session with a teammate when you need help. Team memory saves past decisions, so agents don't ask twice. |
| [**OpenMontageInc/OpenMontage**](https://github.com/OpenMontageInc/OpenMontage) | ✅ 是 | Create and edit videos with AI agents. OpenMontage is an open-source video production system that turns plain-language prompts into complete videos, from scripting and animation to voiceovers, editing and final rendering. |
| [**msitarzewski/agency-agents**](https://github.com/msitarzewski/agency-agents) | ✅ 是 | A complete AI agency at your fingertips - From frontend wizards to Reddit community ninjas, from whimsy injectors to reality checkers. Each agent is a specialized expert with personality, processes, and proven deliverables. |
| [**lexmount/moli**](https://github.com/lexmount/moli) | ✅ 是 | Best headless browser for AI agents. Lite, Fast, High-Compatibility. Built in Rust |
| [**browser-use/jev-ultrafast**](https://github.com/browser-use/jev-ultrafast) | ✅ 是 | Fastest and cheapest web agent |
| [**thom-heinrich/piratecontextprotocol**](https://github.com/thom-heinrich/piratecontextprotocol) | ✅ 是 | New Release: Freebotter - give your free Chatbot features other pay for: Terminal, Screenshare, inf. Uploads, Memory and much more. Based on PCP: A link is all you need to connect your LLM to anything you control. That's the premise behind PCP (Pirate Context Protocol). Created by Thom Heinrich. |
| [**h4ckf0r0day/obscura**](https://github.com/h4ckf0r0day/obscura) | ✅ 是 | The headless browser for AI agents and web scraping |
| [**citrolabs/ego-lite**](https://github.com/citrolabs/ego-lite) | ✅ 是 | The fastest browser for AI agents to run browser automation, built for sharing your logged-in browser state with your AI agents, like Codex or Claude Code, without disturbing you. Zero cost, zero config. |
| [**deepseek-ai/deepseek-harness**](https://github.com/deepseek-ai/deepseek-harness) | ✅ 是 | DeepSeek Harness: Everything is a Plugin. |
| [**trycua/cua**](https://github.com/trycua/cua) | ✅ 是 | Scale computer-use 2.0 with open-source drivers, cross-OS sandboxes, and benchmarks for training, evaluation, and data generation. |
| [**thesysdev/openui**](https://github.com/thesysdev/openui) | ✅ 是 | The Open Standard for Generative UI |
| [**duozokker/bridge-anything**](https://github.com/duozokker/bridge-anything) | ❌ 否 | Your app needs data from software without an API. An agent skill that builds the bridge (REST, MCP, CLI) with REA. |
| [**zheznanohana/nekodrop**](https://github.com/zheznanohana/nekodrop) | ✅ 是 | One radio, two worlds, never offline — native AirDrop on Windows over the Wi-Fi card already inside your laptop. ｜ 一块网卡，两个世界，永不掉线 — 用笔记本自带无线网卡在 Windows 上原生收发 AirDrop，Wi-Fi 照常上网，无需外接网卡、虚拟机或 Mac。 |
| [**tt-a1i/archify**](https://github.com/tt-a1i/archify) | ✅ 是 | Turn any idea, plan, or codebase into an interactive diagram or one-page answer: 10 diagram types, Architecture Diagnosis, Story video and PR walkthroughs. An Agent Skill & MCP server for Claude Code, Codex, Cursor and more. |
| [**tangency-labs/solidcraft**](https://github.com/tangency-labs/solidcraft) | ✅ 是 | SolidCraft: an open-source parametric 3D CAD application built in pure Rust. Desktop, web, and automation through MCP. |
| [**genspark-ai/genoffice**](https://github.com/genspark-ai/genoffice) | ✅ 是 | Free, open-source AI Office suite: Docs, Sheets, Slides, PDF, Markdown and HTML editors with a built-in AI agent, plus a `genoffice` CLI and agent skill so Claude Code, Codex and Cursor can create and edit real .docx/.xlsx/.pptx files locally. Bring your own key. macOS, Windows & Linux. |
| [**VaderChen/AgenticOS**](https://github.com/VaderChen/AgenticOS) | ✅ 是 | AgenticOS is an agent operating system for x64 and ARM64, built with Rust services and a native desktop. |
| [**obsidianmd/obsidian-skills**](https://github.com/obsidianmd/obsidian-skills) | ✅ 是 | Teach your agent to use Obsidian and open formats including Markdown, Bases, JSON Canvas. |
| [**Asymptote-Labs/agent-beacon**](https://github.com/Asymptote-Labs/agent-beacon) | ✅ 是 | The cross-harness, self-improving memory layer for AI agents. Join our community: https://discord.com/invite/zdNChS2fBu |
| [**HKUDS/Game-Anything**](https://github.com/HKUDS/Game-Anything) | ✅ 是 | Game-Anything: Play Games. Learn Anything |
| [**Tongyi-MAI/OpenGCUA**](https://github.com/Tongyi-MAI/OpenGCUA) | ✅ 是 | An open-source stack for generalist computer-use agents, combining code execution, GUI interaction, and cross-device control. |
| [**DayuanJiang/next-ai-draw-io**](https://github.com/DayuanJiang/next-ai-draw-io) | ✅ 是 | Draw and edit draw.io diagrams by chatting with an AI. Web app, desktop app, and an MCP server for Claude Code, Cursor, Codex and VS Code. |
| [**milind-soni/OpenMausBot**](https://github.com/milind-soni/OpenMausBot) | ✅ 是 | Open-source Grok Bot alternative with a virtual machine that bots can use |
| [**ChromeDevTools/chrome-devtools-mcp**](https://github.com/ChromeDevTools/chrome-devtools-mcp) | ✅ 是 | Chrome DevTools for coding agents |
| [**WeftCut/WeftCut**](https://github.com/WeftCut/WeftCut) | ✅ 是 | Free, open-source AI video editor for macOS, Windows and Linux — drive the whole timeline from any MCP client. |
| [**EL4CTEO/blender-skills**](https://github.com/EL4CTEO/blender-skills) | ✅ 是 | 專為 Claude Code、Codex、Gemini CLI 與 Cursor 打造的 Blender 5.3 專業 3D 工作流 Agent Skills |
| [**wrong-nebula/sculta**](https://github.com/wrong-nebula/sculta) | ✅ 是 | A 1.2 MB pure-Rust 3D modeling engine for AI agents, an independent alternative to headless Blender: B-rep modeling, CLI, and MCP server |
| [**Derrors/iphone-control**](https://github.com/Derrors/iphone-control) | ✅ 是 | 從 Linux 透過 USB 控制實體 iPhone（免 Mac 與付費開發者帳號）並暴露為 AI 代理 MCP 工具 |
| [**openabdev/openab-computer**](https://github.com/openabdev/openab-computer) | ✅ 是 | OpenAB Computer：透過 MCP 將 Mac 或 Linux 桌面操作能力開放給 AI 代理 |
| [**ilyssa-software/jarvis**](https://github.com/ilyssa-software/jarvis) | ✅ 是 | A 100% private and local AI assistant for your desktop. Always present, able to jump into conversations. Supports unlimited MCP tools and unlimited memory with self-learning. Free WisprFlow alternative with its dictation support. Runs on macOS, Windows and Linux. |
| [**mjmirza/app-store-compliance**](https://github.com/mjmirza/app-store-compliance) | ✅ 是 | App Store 與 Google Play 送審合規檢查手冊與 AI 技能，涵蓋 128 種退件模式與隱私清單驗證 |
| [**EL4CTEO/fast-anything**](https://github.com/EL4CTEO/fast-anything) | ✅ 是 | 免整個重寫成 Rust：先剖析程式效能瓶頸，只用 AI 代理將最慢的 5% 熱點函式改寫並驗證行為一致 |
| [**INK-Q/agy-fast**](https://github.com/INK-Q/agy-fast) | ✅ 是 | Google Antigravity 無侵入式 MCP 加速外掛，大幅減少 LLM 往返輪次、Token 消耗與上傳流量 |
| [**FoundationAgents/MetaGPT**](https://github.com/FoundationAgents/MetaGPT) | ✅ 是 | MetaGPT 多代理協作框架：以標準作業流程驅動 AI 軟體團隊開發 |
| [**lobehub/lobehub**](https://github.com/lobehub/lobehub) | ✅ 是 | LobeHub 超級代理協作平台：將可自主完成任務並持續進化的 AI 代理加入團隊日常對話 |
| [**stormpanda/better-dual-screen-assistant**](https://github.com/stormpanda/better-dual-screen-assistant) | ✅ 是 | 暫無描述 |
| [**AndrianLeah/ai-remove-lightcraft**](https://github.com/AndrianLeah/ai-remove-lightcraft) | ✅ 是 | 整合於 LightCraft 與 Chrome 的本地 AI 照片修補工具，移除物件、路人與反光 |
| [**ruvnet/ruflo**](https://github.com/ruvnet/ruflo) | ✅ 是 | Ruflo 代理編排框架：部署多角色協作群集（Swarm）、協調自主工作流並原生整合 Claude Code / Codex |
| [**rtk-ai/rtk**](https://github.com/rtk-ai/rtk) | ✅ 是 | 單一執行檔 Rust CLI 代理工具，可替常見開發指令減少 60–90% 的 LLM Token 消耗 |
| [**HKUDS/nanobot**](https://github.com/HKUDS/nanobot) | ✅ 是 | 輕量級開源個人 AI 代理框架 |
| [**openbot-hub/openbot**](https://github.com/openbot-hub/openbot) | ✅ 是 | OpenBot — Run a team of AI agents on your computer. Bring Codex, Claude Code, Gemini and Grok together in one local-first desktop workspace. |
| [**WealthyV/openchatx-mcp**](https://github.com/WealthyV/openchatx-mcp) | ✅ 是 | 將 ChatGPT 變成可操作電腦、呼叫本地工具與連結外部知識庫的本地代理執行環境 |
| [**HKUDS/CLI-Anything**](https://github.com/HKUDS/CLI-Anything) | ✅ 是 | CLI-Anything：讓所有專業軟體都能變成 AI 代理原生可用的命令列工具 |
| [**TauricResearch/TradingAgents**](https://github.com/TauricResearch/TradingAgents) | ✅ 是 | TradingAgents：面向金融研究的多代理協作交易分析框架 |
| [**morluto/rea**](https://github.com/morluto/rea) | ✅ 是 | 透過 AI 代理從應用程式行為一路逆向工程至原生二進位檔 |
| [**mastercook777/Heimdall-AYN-Thor-Assistant**](https://github.com/mastercook777/Heimdall-AYN-Thor-Assistant) | ✅ 是 | 專為 AYN Thor 雙螢幕掌機打造的開源下螢幕智慧助理 |
| [**mars-tw/anti-gambling-trader-tw**](https://github.com/mars-tw/anti-gambling-trader-tw) | ✅ 是 | 免費開源的投資反詐、交易統計與自動化交易程式工具：預設 PaperBroker，提供 14 種券商／交易所選項；交易紀錄分析在本機執行。 |
| [**anthropics/claude-code**](https://github.com/anthropics/claude-code) | ✅ 是 | Anthropic 官方終端機 AI 寫程式代理工具，能理解程式碼庫並透過自然語言加速開發 |
| [**Tencent/WeKnora**](https://github.com/Tencent/WeKnora) | ✅ 是 | 騰訊開源 LLM 知識庫平台：將原始文件轉為可查詢的 RAG、知識圖譜與自主代理 |
| [**rohitg00/ai-engineering-from-scratch**](https://github.com/rohitg00/ai-engineering-from-scratch) | ✅ 是 | 從零學習、實作並部署 AI 工程的完整開源教材 |
| [**alibaba/open-code-review**](https://github.com/alibaba/open-code-review) | ✅ 是 | 阿里巴巴開源混合架構 AI 程式碼審查工具，結合確定性管線與 LLM 代理進行精準逐行審查 |
| [**stablyai/orca**](https://github.com/stablyai/orca) | ✅ 是 | 使用既有訂閱（如 Claude Code、Grok、Agy、Codex）在桌面、手機與遠端執行機器人艦隊 |
| [**dickwu/apple-design-skill**](https://github.com/dickwu/apple-design-skill) | ✅ 是 | 基於 Apple 人機介面指南（HIG）的跨平台 UI/UX 設計審查技能 |
| [**simular-ai/Agent-S**](https://github.com/simular-ai/Agent-S) | ✅ 是 | Agent S：開源的電腦桌面操作（Computer Use）代理框架 |
| [**CoplayDev/unity-mcp**](https://github.com/CoplayDev/unity-mcp) | ✅ 是 | Unity MCP 橋接器，讓 AI 助理直接在 Unity 編輯器管理資源、控制場景與編輯腳本 |
| [**gptme/gptme**](https://github.com/gptme/gptme) | ✅ 是 | 在終端機運作的本地 AI 代理，配備終端、寫程式與瀏覽網頁工具以建立持久自主代理 |
| [**xingkongliang/skills-manager**](https://github.com/xingkongliang/skills-manager) | ✅ 是 | 輕量桌面應用程式，跨 50+ AI 開發工具統一管理、同步與整理 Agent Skills |
| [**mvanhorn/cli-printing-press**](https://github.com/mvanhorn/cli-printing-press) | ✅ 是 | 專為 AI 代理設計的 CLI 生成與 API 探索工具，支援 SQLite 同步與離線搜尋 |
| [**IvanMurzak/Unity-MCP**](https://github.com/IvanMurzak/Unity-MCP) | ✅ 是 | 專為 Unity 引擎打造的 AI 技能、MCP 工具與 CLI，一行程式碼即可將 C# 方法轉為工具 |
| [**iFurySt/open-browser-use**](https://github.com/iFurySt/open-browser-use) | ✅ 是 | 平台中立的 AI 瀏覽器自動化工具，提供 CLI 與多語言 SDK 直接操作真實 Chrome 分頁 |
| [**OpenHands/OpenHands**](https://github.com/OpenHands/OpenHands) | ✅ 是 | OpenHands：AI 驅動的自動化軟體開發代理平台 |
| [**pardnchiu/Agenvoy**](https://github.com/pardnchiu/Agenvoy) | ✅ 是 | Go 語言開發的本地 24/7 AI 代理執行框架，支援自動建置工具、MCP 與 Ollama |

[⬆ 回到目錄導覽](#toc)

<a id="token-optimization-and-skills"></a>
### 📌 Token 優化、程式碼圖譜與 Skills

| 儲存庫名稱 | 提供程式碼 | 專案定位與亮點特色 |
| :--- | :---: | :--- |
| [**colbymchenry/codegraph**](https://github.com/colbymchenry/codegraph) | ✅ 是 | 預先索引程式碼知識圖譜，為 Claude Code / AntiGravity 大幅節省 Token 與工具呼叫 |
| [**headroomlabs-ai/headroom**](https://github.com/headroomlabs-ai/headroom) | ✅ 是 | 在工具輸出、日誌與 RAG 輸入前智慧壓縮內容，節省 20%~95% Token 消耗 |
| [**JuliusBrussee/caveman**](https://github.com/JuliusBrussee/caveman) | ✅ 是 | 極致精簡 Prompt Token 壓縮工具，降低 LLM 呼叫開銷 |
| [**cathrynlavery/diagram-design**](https://github.com/cathrynlavery/diagram-design) | ✅ 是 | 針對 AI 編程助理打造的高質感自包含 HTML + SVG 架構圖設計指南 |
| [**google/skills**](https://github.com/google/skills) | ✅ 是 | Google 官方產品與雲端技術之 Agent Skills 擴展庫 |
| [**emilkowalski/skills**](https://github.com/emilkowalski/skills) | ✅ 是 | 專為設計師與工程師打造的高品質前端與動效 Skills 指南 |
| [**voidful/hung-yi-lee-skill**](https://github.com/voidful/hung-yi-lee-skill) | ✅ 是 | 蒸餾李宏毅老師深度學習與 Karpathy LLM 概念之 Agent 技能模組 |
| [**htdt/godogen**](https://github.com/htdt/godogen) | ✅ 是 | 利用 Claude Code / Codex 自主進行 Godot 與 Bevy 遊戲開發的 AI 系統 |
| [**nexu-io/open-design**](https://github.com/nexu-io/open-design) | ✅ 是 | AI 程式設計代理的 UI 設計與視覺規範外掛 |
| [**xinntao/Real-ESRGAN**](https://github.com/xinntao/Real-ESRGAN) | ✅ 是 | Real-ESRGAN aims at developing Practical Algorithms for General Image/Video Restoration. |
| [**OpenBMB/VoxCPM**](https://github.com/OpenBMB/VoxCPM) | ✅ 是 | VoxCPM2: Tokenizer-Free TTS for Multilingual Speech Generation, Creative Voice Design, and True-to-Life Cloning |
| [**virgiliojr94/book-to-skill**](https://github.com/virgiliojr94/book-to-skill) | ✅ 是 | Turn books and documents into structured, on-demand Agent Skills — ready to study, reference, and apply knowledge across AI agents. |
| [**zhaoxuya520/reverse-skill**](https://github.com/zhaoxuya520/reverse-skill) | ✅ 是 | Reverse Engineering / Authorized Penetration Testing / Security Research Skill Router Pack AI-powered routing + On-demand toolchain bootstrapping + Self-evolving knowledge base  Supports Claude Code, Kiro, Cursor, Cline, and other AI coding clients 逆向/渗透/安全技能路由包 - AI 自动路由 + 按需自举工具链 + 自动进化经验库 \| 支持 Claude Code / Kiro / Cursor / Cline 等代码 AI 客户端 |
| [**ahmedkhaleel2004/gitdiagram**](https://github.com/ahmedkhaleel2004/gitdiagram) | ✅ 是 | Visualize any GitHub codebase: free interactive architecture diagrams and one-minute explainer videos. Replace 'hub' with 'diagram' in any GitHub URL. |
| [**StayLameBro/backburner**](https://github.com/StayLameBro/backburner) | ✅ 是 | 透過 USB-C 讓 iPhone 協助 Mac 跑 27B 模型，提升長提示詞讀取速度與上下文容量 |
| [**cloudflare/security-audit-skill**](https://github.com/cloudflare/security-audit-skill) | ✅ 是 | 用於多階段程式碼安全稽核的編碼代理技能，產出可獨立驗證的機器可讀結果 |
| [**multica-ai/andrej-karpathy-skills**](https://github.com/multica-ai/andrej-karpathy-skills) | ❌ 否 | 基於 Andrej Karpathy 對 LLM 寫程式常見失誤觀察所整理的 CLAUDE.md 行為準則 |
| [**typesafe-ai/skills**](https://github.com/typesafe-ai/skills) | ❌ 否 | 用於搭配 TypeSafe System One API 開發的 Agent Skills 集合 |
| [**kerpopule/hermes-jev-skills**](https://github.com/kerpopule/hermes-jev-skills) | ✅ 是 | 提供 Hermes、Claude Code 與 Codex 使用的模型路由、記憶壓縮與瀏覽器操作技能 |

[⬆ 回到目錄導覽](#toc)

<a id="edge-ai-and-local-inference"></a>
### 📌 邊緣 AI 與本地模型推論 (Edge AI & Local Inference)

| 儲存庫名稱 | 提供程式碼 | 專案定位與亮點特色 |
| :--- | :---: | :--- |
| [**leonickson1/Swiftlet**](https://github.com/leonickson1/Swiftlet) | ✅ 是 | 在 Apple 裝置上透過 SSD 串流專家權重執行 35B/80B MoE 模型的 Swift/Metal 執行階段 |
| [**jundot/omlx**](https://github.com/jundot/omlx) | ✅ 是 | 支援連續批次處理 (Continuous Batching) 的 Apple Silicon 高速 LLM 推論伺服器 |
| [**raullenchai/Rapid-MLX**](https://github.com/raullenchai/Rapid-MLX) | ✅ 是 | 專為 Apple Silicon 打造的極速本地 AI 執行引擎 |
| [**exo-explore/exo**](https://github.com/exo-explore/exo) | ✅ 是 | 在多台日常裝置（Mac/PC/手機）之間分散協同執行前沿 AI 大模型 |
| [**cactus-compute/needle**](https://github.com/cactus-compute/needle) | ❌ 否 | 專為微型裝置打造的 2-bit (8-29MB) 超輕量自動化基礎模型 |
| [**Mininglamp-AI/Mano-P**](https://github.com/Mininglamp-AI/Mano-P) | ✅ 是 | 開源邊緣裝置視覺-語言-動作 (GUI-VLA) 操控模型 |
| [**Edge0-AI/Edge0**](https://github.com/Edge0-AI/Edge0) | ✅ 是 | 邊緣端 AI 自動化與推論架構專案 |
| [**ornith-ai/Ornith-1**](https://github.com/ornith-ai/Ornith-1) | ✅ 是 | 輕量化多模態邊緣推論模型專案 |
| [**resemble-ai/chatterbox**](https://github.com/resemble-ai/chatterbox) | ✅ 是 | Resemble AI 開源的頂尖語音合成（SoTA TTS）模型 |
| [**joshhu/looped-qwen4-4spark**](https://github.com/joshhu/looped-qwen4-4spark) | ✅ 是 | 使用 4 台 DGX Spark 從原版 Qwen4-35B-A3B 訓練 Looped Transformer 的原理、腳本與完整訓練紀錄 |
| [**index-tts/index-tts**](https://github.com/index-tts/index-tts) | ✅ 是 | 工業級可控且高效率的零樣本語音合成系統 (Zero-Shot TTS) |
| [**localsend/localsend**](https://github.com/localsend/localsend) | ✅ 是 | An open-source cross-platform alternative to AirDrop |
| [**layer8labs8/beebit**](https://github.com/layer8labs8/beebit) | ✅ 是 | ~3.3MB single-file pure-Rust GGUF LLM engine (0 external crates) — Desktop App, TUI, OpenAI/Ollama API, MCP server, C DLL & BitNet 1.58-bit |
| [**EyitoCODE/vita-native**](https://github.com/EyitoCODE/vita-native) | ✅ 是 | Android library and local build workflow for supported PS Vita games. |
| [**spin311/epic-free-games-claim**](https://github.com/spin311/epic-free-games-claim) | ✅ 是 | Browser extension that automatically claims free games from the Epic Games Store, Steam, GOG, IndieGala and Prime Gaming, and free assets from Fab. Chrome, Firefox & Edge. Free and open source (GPL-3.0). |
| [**toeverything/AFFiNE**](https://github.com/toeverything/AFFiNE) | ✅ 是 | There can be more than Notion and Miro. AFFiNE(pronounced [ə‘fain]) is a next-gen knowledge base that brings planning, sorting and creating all together. Privacy first, open-source, customizable and ready to use.  |
| [**jasontitus/loopedqwen**](https://github.com/jasontitus/loopedqwen) | ✅ 是 | Looped Qwen3.8 MLX experiment, benchmark evidence, and reproduction handoff |
| [**25Dark25/Tinycorder**](https://github.com/25Dark25/Tinycorder) | ✅ 是 | Tinycorder: lightweight screen recorder for Windows and Linux. Hardware H.264 to MP4, desktop audio and mic, replay buffer, global hotkeys. Free and open source. |
| [**Hao0321/Editkin**](https://github.com/Hao0321/Editkin) | ✅ 是 | Editkin 社群開源版：本地優先的 AI 影片剪輯器，支援時間軸編輯與結構化 AI 指令 |
| [**blakeblackshear/frigate**](https://github.com/blakeblackshear/frigate) | ✅ 是 | Frigate：結合即時本地物件辨識（AI）的開源網路錄影機（NVR）系統 |
| [**btsouth/omakade**](https://github.com/btsouth/omakade) | ✅ 是 | 為 Omarchy 打造的簡潔本地優先遊戲庫介面 |
| [**hiyouga/LlamaFactory**](https://github.com/hiyouga/LlamaFactory) | ✅ 是 | 高效率微調超過 100 種大型語言模型與視覺語言模型的統一框架 |
| [**john-rocky/lama-cleaner-iOS**](https://github.com/john-rocky/lama-cleaner-iOS) | ✅ 是 | LaMa Cleaner AI 圖片修補工具的 iPhone / iPad 版本 |
| [**wudijimao/Inpaint-iOS**](https://github.com/wudijimao/Inpaint-iOS) | ✅ 是 | 支援 CoreML 的開源圖片修補 App，可在 iPhone、iPad 與 Apple Silicon Mac 離線去物件 |
| [**Arthur-Ficial/apfel**](https://github.com/Arthur-Ficial/apfel) | ✅ 是 | 直接呼叫 macOS 內建 Apple Intelligence 的免費本地 AI 工具（含 CLI、OpenAI 相容伺服器與對話模式） |
| [**jasoncheng7115/jt-ipam**](https://github.com/jasoncheng7115/jt-ipam) | ✅ 是 | 自託管 IP 位址管理系統（IPAM），深度整合 DNS、LibreNMS、OPNsense、Proxmox VE 與本地 LLM |
| [**andrew-waters/orchard**](https://github.com/andrew-waters/orchard) | ✅ 是 | 專為 Apple Containers 與 (o)MLX 沙盒打造的原生 Swift 圖形介面，作為 Docker Desktop 替代品 |
| [**cactus-compute/cactus**](https://github.com/cactus-compute/cactus) | ✅ 是 | 小於 50MB 的終端裝置代理、語音與視覺智慧引擎 |

[⬆ 回到目錄導覽](#toc)

<a id="doc-scraping-and-intelligence"></a>
### 📌 文件解析、RAG 與情資視覺化 (Doc Scraping & Intelligence)

| 儲存庫名稱 | 提供程式碼 | 專案定位與亮點特色 |
| :--- | :---: | :--- |
| [**unclecode/crawl4ai**](https://github.com/unclecode/crawl4ai) | ✅ 是 | 專為 LLM 打造的高速開源網頁爬蟲與資訊萃取框架 (Crawl4AI) |
| [**microsoft/markitdown**](https://github.com/microsoft/markitdown) | ✅ 是 | 微軟開源多格式文件 (Office/PDF) 轉換為 Markdown 工具 |
| [**docling-project/docling**](https://github.com/docling-project/docling) | ✅ 是 | IBM 開源高精準度文件解析與 GenAI 資料就緒轉換工具 |
| [**img2threejs/img2threejs**](https://github.com/img2threejs/img2threejs) | ✅ 是 | 將參考圖片轉為程序化、可動畫的 Three.js 3D 模型程式碼 |
| [**roboflow/supervision**](https://github.com/roboflow/supervision) | ✅ 是 | 現代電腦視覺工具庫，支援物件偵測、追蹤與標註視覺化 |
| [**HKUDS/DeepTutor**](https://github.com/HKUDS/DeepTutor) | ✅ 是 | 香港大學開源終身個人化 AI 家教輔導系統 |
| [**koala73/worldmonitor**](https://github.com/koala73/worldmonitor) | ✅ 是 | 即時全球地緣與情報監控儀表板 (WorldMonitor) |
| [**bilawalsidhu/gods-eye-view**](https://github.com/bilawalsidhu/gods-eye-view) | ✅ 是 | 真實開源空間情報與 3D 地球衛星軌跡即時視覺化模擬器 |
| [**KnifeLemon/Filee**](https://github.com/KnifeLemon/Filee) | ✅ 是 | Free, open-source file converter. Convert 300+ formats offline by drag & drop — images, PDF, Word, Excel, PowerPoint, HWP/HWPX, video, audio, e-books and archives. No upload, no Office needed.. |
| [**T8RIN/ImageToolbox**](https://github.com/T8RIN/ImageToolbox) | ✅ 是 | 🖼️ Image Toolbox is a powerful app for advanced image manipulation. It offers dozens of features, from basic tools like crop and draw to filters, OCR, and a wide range of image processing options |
| [**TargetZero1/paperbat**](https://github.com/TargetZero1/paperbat) | ✅ 是 | Free, offline PDF editor built in pure Rust. 7.23 MB desktop app (Tauri + Leptos WASM), 46-command CLI, and 44-tool sandboxed MCP server. |
| [**yuhuan-dev/antigravity-usage-monitor**](https://github.com/yuhuan-dev/antigravity-usage-monitor) | ✅ 是 | Google Antigravity 即時用量監控工具，追蹤 Token、上下文視窗、配額、TPS、TTFT 與子代理分析 |
| [**sherlock-project/sherlock**](https://github.com/sherlock-project/sherlock) | ✅ 是 | 透過使用者名稱跨各大社群網站搜尋帳號蹤跡的開源工具 |
| [**hiroi-sora/Umi-OCR**](https://github.com/hiroi-sora/Umi-OCR) | ✅ 是 | OCR software, free and offline. 开源、免费的离线OCR软件。支持截屏/批量导入图片，PDF文档识别，排除水印/页眉页脚，扫描/生成二维码。内置多国语言库。 |
| [**alibaba/zvec**](https://github.com/alibaba/zvec) | ✅ 是 | 阿里巴巴開源的輕量級、高速同行程向量資料庫 |
| [**exelban/stats**](https://github.com/exelban/stats) | ✅ 是 | 常駐於 macOS 選單列的開源系統資源監控工具 |
| [**awlevin/typesafe-computer-use**](https://github.com/awlevin/typesafe-computer-use) | ✅ 是 | 低成本 macOS 桌面操作代理：結合螢幕 OCR 與 TypeSafe 模型分類自動點擊操作 |

[⬆ 回到目錄導覽](#toc)

---

<a id="system-utilities-and-iot"></a>
## 🛠️ 系統優化、桌面工具與嵌入式 (System Utilities & IoT)
*涵蓋 Windows / Mac 系統瘦身調校、StreamDeck/Logitech 桌面周邊輔助、以及 ESP32 物聯網韌體。*

<a id="os-optimizer-and-debloat"></a>
### 📌 作業系統優化與瘦身 (OS Optimizer & Debloat)

| 儲存庫名稱 | 提供程式碼 | 專案定位與亮點特色 |
| :--- | :---: | :--- |
| [**itsfatduck/optimizerDuck**](https://github.com/itsfatduck/optimizerDuck) | ✅ 是 | 免費開源 Windows 深度優化、隱私強化與系統清理工具 |
| [**thedogecraft/sparkle**](https://github.com/thedogecraft/sparkle) | ✅ 是 | 精緻現代的 Windows 瘦身與系統加速應用程式 |
| [**AdventDevInc/kudu**](https://github.com/AdventDevInc/kudu) | ✅ 是 | 跨平台 (Win/Mac/Linux) 開源垃圾清理、快取掃描與安全管理工具 |
| [**builtbybel/FluentTweaker**](https://github.com/builtbybel/FluentTweaker) | ✅ 是 | 微軟風格 Fluent 介面之 Windows 深度調校輔助工具 |
| [**apple/container**](https://github.com/apple/container) | ✅ 是 | Apple 官方開源用於 macOS 上建立與執行 Linux 容器的輕量工具 |
| [**microsoft/WindowsDeveloperConfig**](https://github.com/microsoft/WindowsDeveloperConfig) | ✅ 是 | 微軟官方 Windows 開發環境自動化安裝與設定腳本工具 |
| [**tw93/Mole**](https://github.com/tw93/Mole) | ✅ 是 | 🐹 Open-source Mac and PC cleaner. Keep your machine clean, light, and running like new. Fast CLI, plus native Mac and Windows apps. |
| [**aliumutidiz/frame-rust**](https://github.com/aliumutidiz/frame-rust) | ✅ 是 | Lightweight Windows 10/11 live wallpaper engine in Rust — supports Wallpaper Engine scenes, Live2D (Cubism 3/4/5), video, web & apps with low RAM/GPU usage. |
| [**shadijhade/glint**](https://github.com/shadijhade/glint) | ✅ 是 | A fast, native file explorer for Windows: folders in milliseconds, the size of every folder, instant search on any drive, a Time Machine for folders, archives that open like folders, tabs, dual pane and a disk-usage map. Pure Rust on GPUI, with ripgrep, fd and pdu. |
| [**DayuanJiang/PecoFence**](https://github.com/DayuanJiang/PecoFence) | ✅ 是 | A free, open-source Stardock Fences alternative for Windows 11 and 10. Glass fences, live folders, tabs, Peek. Rust, a few MB of RAM at rest, 11 languages, portable. |
| [**Ray-lea/Argus**](https://github.com/Ray-lea/Argus) | ✅ 是 | 现代 Windows 任务管理器 · A modern task manager for Windows, built with Rust and GPUI Kit. |
| [**Koimsurai/Arke**](https://github.com/Koimsurai/Arke) | ✅ 是 | A fast, beautiful file explorer for Windows that never makes you wait. Built with Rust and GPUI. |
| [**biolend83/tubehaus**](https://github.com/biolend83/tubehaus) | ✅ 是 | 重視隱私的 YouTube 替代客戶端：支援 Docker 自託管網頁版與跨平台原生 App，免 Google 帳號、零追蹤 |
| [**iliyami/MacSai**](https://github.com/iliyami/MacSai) | ✅ 是 | Mac Sai：Swift 6 與 SwiftUI 打造的開源 macOS 清理、系統最佳化與惡意軟體掃描工具（CleanMyMac 免費替代品） |
| [**alchaplinsky/osoji**](https://github.com/alchaplinsky/osoji) | ✅ 是 | Osoji：Rust 開發的高速、精緻磁碟空間分析與安全清理工具 |
| [**gelenmedya/rustyfiles**](https://github.com/gelenmedya/rustyfiles) | ✅ 是 | Rust 開發的高速跨平台檔案管理器，支援分頁、雙欄、壓縮檔當資料夾與即時預覽 |
| [**builtbybel/Bloatynosy**](https://github.com/builtbybel/Bloatynosy) | ✅ 是 | Windows 系統精簡與多餘預載移除工具 |
| [**Gathin23/cleanyourtv**](https://github.com/Gathin23/cleanyourtv) | ✅ 是 | 透過 Wi-Fi 精簡 Android / Google TV 預載程式，打造類 Apple TV 簡潔首頁 |
| [**opennookorg/betterwispr**](https://github.com/opennookorg/betterwispr) | ❌ 否 | macOS 開源本地優先語音聽寫 App，支援 Whisper、Parakeet 與 Apple 語音（離線隱私替代 Wispr Flow） |
| [**awesome-selfhosted/awesome-selfhosted**](https://github.com/awesome-selfhosted/awesome-selfhosted) | ❌ 否 | 可自行架設於私有伺服器的免費開源網路服務與網頁應用大全 |

[⬆ 回到目錄導覽](#toc)

<a id="productivity-tools"></a>
### 📌 實用周邊與日常生產力工具 (Productivity Tools)

| 儲存庫名稱 | 提供程式碼 | 專案定位與亮點特色 |
| :--- | :---: | :--- |
| [**flameshot-org/flameshot**](https://github.com/flameshot-org/flameshot) | ✅ 是 | 簡潔強大的跨平台開源螢幕截圖與標註軟體 |
| [**we-promise/sure**](https://github.com/we-promise/sure) | ✅ 是 | 開源個人財務管理與資產追蹤應用（支援自託管與 MCP／API 整合） |
| [**FortoGraphy/prism-download-manager**](https://github.com/FortoGraphy/prism-download-manager) | ✅ 是 | 免費開源跨平台 IDM 替代方案（最高 32 連線、影音／MP3／BT 下載與斷點續傳） |
| [**sudo-py-dev/reclaim**](https://github.com/sudo-py-dev/reclaim) | ✅ 是 | Rust 開發的桌面檔案救援工具，支援原生磁碟偵測與過濾還原 |
| [**darrylmorley/whatcable**](https://github.com/darrylmorley/whatcable) | ✅ 是 | macOS 狀態列小工具，插上 USB-C 即時顯示該線材真實傳輸速率與充電規格 |
| [**timothycrosley/streamdeck-ui**](https://github.com/timothycrosley/streamdeck-ui) | ✅ 是 | Linux 系統相容之 Elgato Stream Deck 控制軟體 |
| [**tjsky/logi-options-plus-mini**](https://github.com/tjsky/logi-options-plus-mini) | ✅ 是 | 輕量化羅技 Logi Options+ 背景自訂按鍵對應工具 |
| [**zeuikli/line-cheater**](https://github.com/zeuikli/line-cheater) | ✅ 是 | iOS LINE 本地備份對話搜尋、匯出與安全瘦身工具 (桌面/CLI) |
| [**rejetto/hfs**](https://github.com/rejetto/hfs) | ✅ 是 | 新世代 HFS 輕量級本機網頁檔案伺服器 (HTTP File Server) |
| [**Finb/Bark**](https://github.com/Finb/Bark) | ✅ 是 | 開源 iOS 隱私即時推送通知工具 (Bark) |
| [**flxholle/QuickTiles**](https://github.com/flxholle/QuickTiles) | ✅ 是 | Android 快速設定面板 (Quick Settings Tiles) 功能擴展工具 |
| [**ImranR98/Obtainium**](https://github.com/ImranR98/Obtainium) | ✅ 是 | 直接從 GitHub / GitLab 來源直接檢查並更新 Android 開源 App |
| [**ButTaiwan/bpmfvs**](https://github.com/ButTaiwan/bpmfvs) | ✅ 是 | 台灣注音符號字型字形變體規格 (Bopomofo IVS) |
| [**bashalarmistalt/decimen-optical-transfer**](https://github.com/bashalarmistalt/decimen-optical-transfer) | ✅ 是 | 光學資料安全單向傳輸與驗證工具 |
| [**LobsterTrap/tank-os**](https://github.com/LobsterTrap/tank-os) | ✅ 是 | 輕量嵌入式作業系統概念原型 |
| [**wdzeng/shopee-coins-bot**](https://github.com/wdzeng/shopee-coins-bot) | ✅ 是 | 台灣蝦皮每日簽到與領取蝦幣自動化機器人 |
| [**subhra74/xdm**](https://github.com/subhra74/xdm) | ✅ 是 | Xtreme Download Manager：高速穩定的跨平台開源下載加速器與影音擷取工具 |
| [**grapedjuice/ytm-rs**](https://github.com/grapedjuice/aeri) | ✅ 是 | 以 Rust 開發的原生 YouTube Music 桌面播放器（無 Electron、支援同步卡拉 OK 歌詞與 30 種主題） |
| [**coollabsio/coolify**](https://github.com/coollabsio/coolify) | ✅ 是 | 可自託管的開源 PaaS 平台（替代 Vercel / Heroku / Netlify，支援一鍵部署 360+ 服務） |
| [**25Dark25/ObsLite**](https://github.com/25Dark25/Tinycorder) | ✅ 是 | 以 Rust 開發的輕量級 OBS 風格螢幕錄影工具（支援硬體 H.264 錄製 MP4、桌面／麥克風音訊與全域快捷鍵） |
| [**xevrion/hatchzip**](https://github.com/xevrion/hatchzip) | ✅ 是 | 免費開源跨平台原地解壓縮工具（ZIP / 7z / RAR / tar），無需額外暫存空間 |
| [**Reukix/Reloc**](https://github.com/Reukix/Reloc) | ✅ 是 | iOS 配件層級定位模擬器（iAP2 / MFi-v3 / NMEA） |
| [**anefzaoui/misterdownloadmanager**](https://github.com/anefzaoui/misterdownloadmanager) | ✅ 是 | 純 Rust 從零開發的跨平台開源高速下載管理員 |
| [**marmottajr/habblaud**](https://github.com/marmottajr/habblaud) | ✅ 是 | TypeScript 開發的 Habblaud 應用工具專案 |
| [**hmjz100/LinkSwift**](https://github.com/hmjz100/LinkSwift) | ✅ 是 | 基於 JavaScript 的雲端硬碟直鏈下載位址擷取工具 |
| [**vChewing/vChewing-macOS**](https://github.com/vChewing/vChewing-macOS) | ✅ 是 | 唯音輸入法 macOS 版：純 Swift 開發、同時支援注音與拼音的免費開源輸入法 |
| [**baoxin1100/TranslatorX**](https://github.com/baoxin1100/TranslatorX) | ✅ 是 | 即時視窗文字翻譯工具，可將目標視窗內容翻譯並浮動顯示於上方 |
| [**ZacharyQin/power-timeline**](https://github.com/ZacharyQin/power-timeline) | ✅ 是 | Battery record for Steam Deck. See current use in the Quick Access menu, and look back at earlier use. |
| [**p0deje/Maccy**](https://github.com/p0deje/Maccy) | ✅ 是 | Lightweight clipboard manager for macOS |
| [**mikelgmh/BunDeck**](https://github.com/mikelgmh/BunDeck) | ✅ 是 | BunDeck：以 TypeScript 開發的 Elgato Stream Deck 開源替代方案 |
| [**nexonic-technologies/nexonic-download-manager**](https://github.com/nexonic-technologies/nexonic-download-manager) | ✅ 是 | 跨平台開源下載管理器（支援 256 連線、續傳、排程、BT 與社群影音一鍵下載） |

[⬆ 回到目錄導覽](#toc)

<a id="embedded-and-iot"></a>
### 📌 嵌入式硬體與韌體工具 (Embedded & IoT)

| 儲存庫名稱 | 提供程式碼 | 專案定位與亮點特色 |
| :--- | :---: | :--- |
| [**arendst/Tasmota**](https://github.com/arendst/Tasmota) | ✅ 是 | 經典 ESP8266 與 ESP32 開源物聯網替代韌體 (支援 MQTT/Home Assistant) |
| [**espressif/esptool**](https://github.com/espressif/esptool) | ✅ 是 | 樂鑫官方 ESP8266 / ESP32 晶片序列埠燒錄與韌體管理工具 |
| [**ctsite/ChiriBridge32**](https://github.com/ctsite/ChiriBridge32) | ✅ 是 | ESP32-S3 firmware that gives Roborock robot vacuums a home page of their own: live map, room cleaning, live video and schedules, with HomeKit, Matter and MQTT |
| [**mikroverk/esp32sim**](https://github.com/mikroverk/esp32sim) | ✅ 是 | Open-source ESP32 emulator. Run real firmware locally or in your browser — no hardware, no cloud, no subscription. |
| [**ctsite/KazeBridge32**](https://github.com/ctsite/KazeBridge32) | ✅ 是 | ESP32 firmware that bridges Wi-Fi air conditioners, dehumidifiers, air purifiers and fans from Daikin, Panasonic and Hitachi (Taiwan), Mitsubishi Heavy Industries, Airzone, Dyson and others to Apple Home over HomeKit or Matter, and to MQTT with Home Assistant discovery. |
| [**ruvnet/RuView**](https://github.com/ruvnet/RuView) | ✅ 是 | π RuView turns commodity WiFi signals into real-time spatial intelligence, vital sign monitoring, and presence detection — all without a single pixel of video. |

[⬆ 回到目錄導覽](#toc)

---

<a id="automation"></a>
## ⚙️ 自動化同步機制

本儲存庫透過 `.github/workflows/update-stars.yml` 設定 GitHub Actions：
* **智慧自動歸類**：每次同步時，系統會自動分析新標記星號專案的 Topics 標籤、專案描述與名稱關鍵字，自動匹配到最適合的分類中。
* **排程定時更新**：每日午夜定時觸發執行，抓取最新 Starred 清單。
* **手動即時觸發**：支援在 GitHub Actions 頁面隨時手動點擊「Run workflow」即時同步。

[⬆ 回到目錄導覽](#toc)

---

<a id="license"></a>
## 📜 授權協議

本專案架構採用 [MIT License](LICENSE) 授權開源。