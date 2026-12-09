#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
自動抓取 GitHub 標記星號儲存庫並產生結構化分類 README.md
具備高相容性 HTML 錨點跳轉與新專案多維度加權智慧自動分類
"""

import os
import sys
import json
import urllib.request
import urllib.error
from datetime import datetime

# 確保 Windows 主控台標準輸出相容 UTF-8
if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except Exception:
        pass

USERNAME = "yangyws"
OUTPUT_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "README.md")

# 專案自訂語言對照表（針對無預設分支主要語言之儲存庫進行精準標註）
REPO_CUSTOM_LANGUAGES = {
    "yangyws/Dolphin-MMJR2-VBI-zh": "C++",
    "yangyws/azahar-zh": "C++",
    "yangyws/megingiard-zh": "Kotlin",
    "yangyws/pulse-zh": "Kotlin",
    "yangyws/Cemu-zh": "C++",
}

# 專案自訂目標分支與連結對照表（確保直接連結至個人中文化整合分支）
REPO_CUSTOM_URLS = {
    "yangyws/megingiard-zh": "https://github.com/yangyws/megingiard/tree/main-zh",
    "yangyws/megingiard": "https://github.com/yangyws/megingiard/tree/main-zh",
    "yangyws/Dolphin-MMJR2-VBI-zh": "https://github.com/yangyws/Dolphin-MMJR2-VBI-zh/tree/main-zh",
    "yangyws/azahar-zh": "https://github.com/yangyws/azahar-zh/tree/main-zh",
    "yangyws/pulse-zh": "https://github.com/yangyws/pulse-zh/tree/main-zh",
    "yangyws/Cemu-zh": "https://github.com/yangyws/Cemu-zh/tree/main-zh",
}

# 儲存庫 API 查詢別名
REPO_NAME_ALIASES = {
    "yangyws/megingiard-zh": "yangyws/megingiard",
}

# 明確已知未提供程式碼之專案（如純二進位 Release 發布庫、閉源工具、純設定指南等）
NO_CODE_REPOS = {
    "JoeCorrell/DualScreen-Launcher",
    "JoeCorrell/wemu-release",
    "retrohrai/Releases",
    "streamingdv/PSPlay-Application-Hosting",
    "FrankBarretta/LSFG-Android",
    "TexturesGuide/ALBW_4K_Setup",
    "TexturesGuide/MM3D_4K_SetupGuide",
    "TexturesGuide/SM3DL_4K_SetupGuide",
    "TexturesGuide/OoT3D_4K_SetupGuide",
    "wang1025475397/Pegasus_GameRomManager",
    "iisu-network/iiSU",
}

# 已知有提供原始碼之專案（即使 GitHub language 統計因分支尚未列出）
KNOWN_CODE_REPOS = {
    "yangyws/Dolphin-MMJR2-VBI-zh",
    "yangyws/azahar-zh",
    "yangyws/megingiard-zh",
    "yangyws/pulse-zh",
    "yangyws/Cemu-zh",
    "Geocld/PeaSyo-rs",
    "Mininglamp-AI/Mano-P",
    "ornith-ai/Ornith-1",
    "nachoverdon/Dolphin-MMJR2",
}


def check_has_code(repo_name, repo_data):
    if repo_name in NO_CODE_REPOS:
        return "❌ 否"
    if repo_name in KNOWN_CODE_REPOS:
        return "✅ 是"
    lang = repo_data.get("language")
    if lang and lang != "無":
        return "✅ 是"
    return "❌ 否"


REPO_ZH_DESCRIPTIONS = {
    'VaderChen/AppleJuice': 'Apple Silicon Mac 原生 Windows 相容層與啟動器，靜態連結 AppleJuiceKernel 執行 x86/x64 程式並將 Windows API 映射至 macOS 與 Metal',
    'VivaLaVent/ps5-bazzite-deck': '將 PS5 改造成 Steam 主機：搭載 Bazzite 與 Steam 遊戲模式並支援一鍵更新',
    'EstebanPdN/zelda-tmc-3ds': '基於 Project Picori 開發的《薩爾達傳說：縮小帽》Nintendo 3DS 原生移植版',
    'Eglantine-Community/Eglantine': '支援 Windows、Linux 與 macOS 的實驗性 Switch 2 模擬器',
    'phforner0/Xendroid-Plus': 'Xendroid 強化分支，推進 Android 平台的 Xbox 360 模擬效能、遊戲相容性與影音表現',
    'EstebanPdN/starwing-3ds': '基於 Starfox Enhanced 的 SNES《星際火狐》Nintendo 3DS 雙螢幕移植版',
    'EstebanPdN/zelda-alttp-3ds': '基於 zelda3 的《薩爾達傳說：眾神的三角神力》Nintendo 3DS 雙螢幕移植版',
    'abduzeedo/mapc-engine': 'MaPC 的開源遊戲執行核心：整合 Wine 引擎、圖形後端、商店串接與 mapc CLI',
    'nachoverdon/Dolphin-MMJR2': 'Dolphin MMJR2（GameCube / Wii 模擬器 Android 效能優化分支）',
    'Sanster/IOPaint': '由先進 AI 模型驅動的圖片修補工具，可移除照片中的多餘物件、瑕疵或路人（支援 Stable Diffusion 重繪）',
    'wesbos/3d-model-anything': '利用 iPhone LiDAR 與照片拍攝重建可編輯的 Three.js 3D 房間模型並在瀏覽器中瀏覽',
    'ValveSoftware/Proton': 'Valve 官方基於 Wine 與各組件打造的 Steam Play Windows 遊戲相容層',
    'eugeniosegala/MAKO': '基於 Vulkan 的新一代 Linux 遊戲圖形層，為 Steam Deck 與桌面 Linux 帶來補幀與畫質縮放',
    'kuscholar/iDeck': '將 Steam Big Picture 大螢幕遊戲體驗帶到 iOS 裝置',
    'fxgl/steamac': '在 Apple Silicon Mac 上透過輕量虛擬機（libkrun + Venus + MoltenVK）執行 Valve 官方 ARM64 SteamOS',
    'KytyPS5/KytyPS5': '支援 Windows、Linux 與 macOS 的 PlayStation 5 轉譯相容層',
    'tarek369/KytyPS5-Android': 'KytyPS5 Android 移植版：透過 FEXCore JIT 與 Mesa Turnip/Adreno 在 Android ARM64 執行 PS5 遊戲',
    'erickmendes22/KytyPS5Plus-Android': 'KytyPS5 Android 強化移植版：透過 FEXCore JIT 與 Mesa Turnip/Adreno 在 Android ARM64 執行 PS5 遊戲',
    'boykopovar/AnyPS5': '將 PS5 執行檔自動移植至 Linux 與 Windows 的工具',
    'playportdev/playport': '在未越獄的 iPhone 上本機執行 64 位元與 32 位元 Windows 遊戲（免串流、免雲端）',
    'HeyOkay/HaloBattery': '在 Windows 系統匣即時顯示滑鼠、鍵盤、耳機、手把與智慧裝置的電池電量',
    'distilledorion-sketch/Initial-D-Arcade-Stage-3-Reimagined': '以 Unity 重製的《頭文字D Arcade Stage 3》粉絲專案，支援原生玩法、線上對戰與排行榜重播',
    'Derrors/iphone-control': '從 Linux 透過 USB 控制實體 iPhone（免 Mac 與付費開發者帳號）並暴露為 AI 代理 MCP 工具',
    'openabdev/openab-computer': 'OpenAB Computer：透過 MCP 將 Mac 或 Linux 桌面操作能力開放給 AI 代理',
    'isair/jarvis': '100% 私密本地化的桌面 AI 助理，支援無限 MCP 工具、自我學習記憶與本地語音聽寫（跨平台免費 Wispr Flow 替代品）',
    'mjmirza/app-store-compliance': 'App Store 與 Google Play 送審合規檢查手冊與 AI 技能，涵蓋 128 種退件模式與隱私清單驗證',
    'EL4CTEO/fast-anything': '免整個重寫成 Rust：先剖析程式效能瓶頸，只用 AI 代理將最慢的 5% 熱點函式改寫並驗證行為一致',
    'INK-Q/agy-fast': 'Google Antigravity 無侵入式 MCP 加速外掛，大幅減少 LLM 往返輪次、Token 消耗與上傳流量',
    'FoundationAgents/MetaGPT': 'MetaGPT 多代理協作框架：以標準作業流程驅動 AI 軟體團隊開發',
    'lobehub/lobehub': 'LobeHub 超級代理協作平台：將可自主完成任務並持續進化的 AI 代理加入團隊日常對話',
    'AndrianLeah/ai-remove-lightcraft': '整合於 LightCraft 與 Chrome 的本地 AI 照片修補工具，移除物件、路人與反光',
    'ruvnet/ruflo': 'Ruflo 代理編排框架：部署多角色協作群集（Swarm）、協調自主工作流並原生整合 Claude Code / Codex',
    'rtk-ai/rtk': '單一執行檔 Rust CLI 代理工具，可替常見開發指令減少 60–90% 的 LLM Token 消耗',
    'HKUDS/nanobot': '輕量級開源個人 AI 代理框架',
    'nightly-labs/openbot': '本地優先的桌面 AI 隊友工作區，支援 Codex、Claude 與 Grok 搭配跨平台行動遠端控制',
    'WealthyV/openchatx-mcp': '將 ChatGPT 變成可操作電腦、呼叫本地工具與連結外部知識庫的本地代理執行環境',
    'HKUDS/CLI-Anything': 'CLI-Anything：讓所有專業軟體都能變成 AI 代理原生可用的命令列工具',
    'TauricResearch/TradingAgents': 'TradingAgents：面向金融研究的多代理協作交易分析框架',
    'morluto/rea': '透過 AI 代理從應用程式行為一路逆向工程至原生二進位檔',
    'mastercook777/Heimdall-AYN-Thor-Assistant': '專為 AYN Thor 雙螢幕掌機打造的開源下螢幕智慧助理',
    'anthropics/claude-code': 'Anthropic 官方終端機 AI 寫程式代理工具，能理解程式碼庫並透過自然語言加速開發',
    'Tencent/WeKnora': '騰訊開源 LLM 知識庫平台：將原始文件轉為可查詢的 RAG、知識圖譜與自主代理',
    'rohitg00/ai-engineering-from-scratch': '從零學習、實作並部署 AI 工程的完整開源教材',
    'alibaba/open-code-review': '阿里巴巴開源混合架構 AI 程式碼審查工具，結合確定性管線與 LLM 代理進行精準逐行審查',
    'stablyai/orca': '使用既有訂閱（如 Claude Code、Grok、Agy、Codex）在桌面、手機與遠端執行機器人艦隊',
    'dickwu/apple-design-skill': '基於 Apple 人機介面指南（HIG）的跨平台 UI/UX 設計審查技能',
    'simular-ai/Agent-S': 'Agent S：開源的電腦桌面操作（Computer Use）代理框架',
    'CoplayDev/unity-mcp': 'Unity MCP 橋接器，讓 AI 助理直接在 Unity 編輯器管理資源、控制場景與編輯腳本',
    'gptme/gptme': '在終端機運作的本地 AI 代理，配備終端、寫程式與瀏覽網頁工具以建立持久自主代理',
    'mvanhorn/cli-printing-press': '專為 AI 代理設計的 CLI 生成與 API 探索工具，支援 SQLite 同步與離線搜尋',
    'IvanMurzak/Unity-MCP': '專為 Unity 引擎打造的 AI 技能、MCP 工具與 CLI，一行程式碼即可將 C# 方法轉為工具',
    'vectorize-io/hindsight': 'Hindsight：具備自我學習能力的 AI 代理長期記憶系統',
    'iFurySt/open-browser-use': '平台中立的 AI 瀏覽器自動化工具，提供 CLI 與多語言 SDK 直接操作真實 Chrome 分頁',
    'OpenHands/OpenHands': 'OpenHands：AI 驅動的自動化軟體開發代理平台',
    'pardnchiu/Agenvoy': 'Go 語言開發的本地 24/7 AI 代理執行框架，支援自動建置工具、MCP 與 Ollama',
    'StayLameBro/backburner': '透過 USB-C 讓 iPhone 協助 Mac 跑 27B 模型，提升長提示詞讀取速度與上下文容量',
    'cloudflare/security-audit-skill': '用於多階段程式碼安全稽核的編碼代理技能，產出可獨立驗證的機器可讀結果',
    'multica-ai/andrej-karpathy-skills': '基於 Andrej Karpathy 對 LLM 寫程式常見失誤觀察所整理的 CLAUDE.md 行為準則',
    'xingkongliang/skills-manager': '輕量桌面應用程式，跨 50+ AI 開發工具統一管理、同步與整理 Agent Skills',
    'typesafe-ai/skills': '用於搭配 TypeSafe System One API 開發的 Agent Skills 集合',
    'kerpopule/hermes-jev-skills': '提供 Hermes、Claude Code 與 Codex 使用的模型路由、記憶壓縮與瀏覽器操作技能',
    'btsouth/omakade': '為 Omarchy 打造的簡潔本地優先遊戲庫介面',
    'hiyouga/LlamaFactory': '高效率微調超過 100 種大型語言模型與視覺語言模型的統一框架',
    'john-rocky/lama-cleaner-iOS': 'LaMa Cleaner AI 圖片修補工具的 iPhone / iPad 版本',
    'wudijimao/Inpaint-iOS': '支援 CoreML 的開源圖片修補 App，可在 iPhone、iPad 與 Apple Silicon Mac 離線去物件',
    'Arthur-Ficial/apfel': '直接呼叫 macOS 內建 Apple Intelligence 的免費本地 AI 工具（含 CLI、OpenAI 相容伺服器與對話模式）',
    'jasoncheng7115/jt-ipam': '自託管 IP 位址管理系統（IPAM），深度整合 DNS、LibreNMS、OPNsense、Proxmox VE 與本地 LLM',
    'andrew-waters/orchard': '專為 Apple Containers 與 (o)MLX 沙盒打造的原生 Swift 圖形介面，作為 Docker Desktop 替代品',
    'cactus-compute/cactus': '小於 50MB 的終端裝置代理、語音與視覺智慧引擎',
    'yuhuan-dev/antigravity-usage-monitor': 'Google Antigravity 即時用量監控工具，追蹤 Token、上下文視窗、配額、TPS、TTFT 與子代理分析',
    'sherlock-project/sherlock': '透過使用者名稱跨各大社群網站搜尋帳號蹤跡的開源工具',
    'alibaba/zvec': '阿里巴巴開源的輕量級、高速同行程向量資料庫',
    'exelban/stats': '常駐於 macOS 選單列的開源系統資源監控工具',
    'awlevin/typesafe-computer-use': '低成本 macOS 桌面操作代理：結合螢幕 OCR 與 TypeSafe 模型分類自動點擊操作',
    'gelenmedya/rustyfiles': 'Rust 開發的高速跨平台檔案管理器，支援分頁、雙欄、壓縮檔當資料夾與即時預覽',
    'libracoder/kiri': '支援 macOS、Windows 與 Linux 的輕量快速容器執行環境，並內建免費 Ngrok 替代方案',
    'builtbybel/Bloatynosy': 'Windows 系統精簡與多餘預載移除工具',
    'Gathin23/cleanyourtv': '透過 Wi-Fi 精簡 Android / Google TV 預載程式，打造類 Apple TV 簡潔首頁',
    'opennookorg/betterwispr': 'macOS 開源本地優先語音聽寫 App，支援 Whisper、Parakeet 與 Apple 語音（離線隱私替代 Wispr Flow）',
    'awesome-selfhosted/awesome-selfhosted': '可自行架設於私有伺服器的免費開源網路服務與網頁應用大全',
    'nexonic-technologies/nexonic-download-manager': '跨平台開源下載管理器（支援 256 連線、續傳、排程、BT 與社群影音一鍵下載）',
    'Hao0321/Editkin': 'Editkin 社群開源版：本地優先的 AI 影片剪輯器，支援時間軸編輯與結構化 AI 指令',
    'biolend83/tubehaus': '重視隱私的 YouTube 替代客戶端：支援 Docker 自託管網頁版與跨平台原生 App，免 Google 帳號、零追蹤',
    'subhra74/xdm': 'Xtreme Download Manager：高速穩定的跨平台開源下載加速器與影音擷取工具',
    'EL4CTEO/blender-skills': '專為 Claude Code、Codex、Gemini CLI 與 Cursor 打造的 Blender 5.3 專業 3D 工作流 Agent Skills',
    'wrong-nebula/forma': 'Forma：1.2 MB 純 Rust 重寫的無頭 Blender 3D B-rep 建模引擎、CLI 與 AI 代理 MCP 伺服器',
    'mikelgmh/BunDeck': 'BunDeck：以 TypeScript 開發的 Elgato Stream Deck 開源替代方案',
    'wesmar/wsa-next': 'WSA-Next：支援 Windows 11 的 Android 15 子系統（內建 Google Play、藍牙、Windows Hello 指紋與一鍵安裝）',
    'resemble-ai/chatterbox': 'Resemble AI 開源的頂尖語音合成（SoTA TTS）模型',
    'blakeblackshear/frigate': 'Frigate：結合即時本地物件辨識（AI）的開源網路錄影機（NVR）系統',
    'iliyami/MacSai': 'Mac Sai：Swift 6 與 SwiftUI 打造的開源 macOS 清理、系統最佳化與惡意軟體掃描工具（CleanMyMac 免費替代品）',
    'alchaplinsky/osoji': 'Osoji：Rust 開發的高速、精緻磁碟空間分析與安全清理工具',
}

# 分類對照、專案自訂說明與豐富關鍵字庫
CATEGORY_DEFINITIONS = [
    {
        "id": "chinese-coexistence",
        "name": "🇹🇼 掌機繁體中文化共存版 (Handheld Coexistence)",
        "desc": "專為 Android 掌機深度客製的台灣繁體中文化與獨立共存版開源專案，支援原生多語系熱切換與一鍵安裝部署。",
        "single_level": True,
        "subcategories": [
            {
                "id": "chinese-coexistence",
                "name": "掌機繁體中文化共存版 (Handheld Coexistence)",
                "keywords": [
                    "zh", "localization", "chinese", "traditional chinese", "taiwan",
                    "coexistence", "megingiard", "vbi", "azahar", "pulse"
                ],
                "repos": {
                    "yangyws/megingiard-zh": "Android 掌機雙螢幕與表格巨集板增強輔助模組（繁體中文共存版）",
                    "yangyws/Dolphin-MMJR2-VBI-zh": "Dolphin MMJR2 分支，新增 VBI 垂直同步中斷跳過與掌機獨立共存（繁體中文版）",
                    "yangyws/azahar-zh": "基於 Citra 之新世代 3DS 掌機模擬器，支援掌機獨立共存與繁體中文（繁體中文版）",
                    "yangyws/pulse-zh": "Android 掌機免 Root CPU/GPU 頻率調校工具，支援掌機獨立共存（繁體中文版）",
                    "yangyws/Cemu-zh": "Wii U 模擬器 Android 移植版，支援掌機獨立共存與 100% 繁體中文（繁體中文版）",
                    "yangyws/PPSSPP-Duo-zh": "PPSSPP 雙螢幕 PSP 模擬器，支援掌機獨立共存與繁體中文（繁體中文版）",
                    "yangyws/Heimdall-zh": "AYN Thor 雙螢幕掌機開源下螢幕助理，支援掌機獨立共存與繁體中文（繁體中文版）"
                }
            }
        ]
    },
    {
        "id": "handheld-gaming-emulators",
        "name": "🎮 掌機遊戲、模擬器與硬體調校 (Handheld Gaming & Emulators)",
        "desc": "涵蓋 Android 掌機 (AYN Thor / Odin)、SteamOS、各主機開源模擬器、雙螢幕補丁與 CPU/GPU 頻率調校工具。",
        "subcategories": [
            {
                "id": "handheld-launchers",
                "name": "掌機系統與前端啟動器 (Launchers & Frontends)",
                "keywords": [
                    "launcher", "frontend", "romm", "daijishou", "retro", "station", 
                    "es-de", "emulationstation", "pegasus", "homemenu", "homebrew", 
                    "gamehub", "handheld launcher", "game launcher", "rom manager"
                ],
                "repos": {
                    "rommapp/romm": "美觀且功能強大的自託管 ROM 遊戲庫管理與串流遊玩系統",
                    "rommapp/argosy-launcher": "RomM 原生 Android 用戶端，支援行動裝置同步、安裝與啟動遊戲",
                    "TapiocaFox/Daijishou": "Daijishō 復古遊戲啟動器，整合遊戲庫與封面刮削",
                    "JoeCorrell/DualScreen-Launcher": "雙螢幕專用 Android 啟動器 APK 發布頁（適用雙螢幕掌機）",
                    "blacksheepmvp/mjolnir": "客製化雙螢幕 Android 桌面啟動器 (Mjolnir)",
                    "iisu-network/iiSU": "視覺導向的 Android 掌機專屬啟動器",
                    "inssekt/CocoonFE": "Cocoon 前端啟動器，針對掌機與模擬器打造",
                    "misobadev/neostation-frontend": "跨平台復古模擬遊戲前端系統 (Neostation)",
                    "AverageConsumer/R-Shop": "控制器優先的 Android 復古遊戲管理器，支援串接 RomM 與本地/網路來源",
                    "armada-os/armada": "類 SteamOS 風格的 ARM 架構掌機 Linux 發行版",
                    "wang1025475397/Pegasus_GameRomManager": "Pegasus 遊戲 ROM 管理工具，支援線上抓取遊戲媒體與封面資訊",
                    "retrohrai/Releases": "RetroHR 發布庫，掌機復古遊戲相關支援套件",
                    "JoeCorrell/wemu-release": "wemu 掌機模擬與啟動器發布版本",
                    "Droid-Deck/DroidDeck": "將 SteamOS 遊戲體驗帶到 Android 掌機的遊戲前端啟動器",
                    "KansoMirai/CocoonFE": "掌機遊戲前端啟動器專案 (CocoonFE)",
                    "carcaschoi/tinfoil-json": "Switch Tinfoil JSON 索引與資源清單工具",
                    "hardwaresteam/BetterFrame": "Steam Frame 掌機／裝置功能擴充與強化工具"
                }
            },
            {
                "id": "emulators",
                "name": "開源模擬器專案 (Emulators)",
                "keywords": [
                    "emulator", "emulation", "ps4", "ps3", "ps2", "3ds", "cemu", "rpcs3", 
                    "drastic", "armsx", "citra", "yuzu", "ryujinx", "dolphin", "vita3k", 
                    "retroarch", "mame", "gameboy", "gba", "switch emulator", "nes", "snes",
                    "n64", "mupen", "mupen64"
                ],
                "repos": {
                    "shadps4-emu/shadPS4": "適用於 Windows、Linux、macOS 的 PlayStation 4 開源模擬器 (C++)",
                    "weihuoya/citra": "經典任天堂 3DS 開源模擬器 Android / PC 分支",
                    "azahar-emu/azahar": "基於 Citra 開發的新一代開源 3DS 模擬器專案",
                    "AzaharPlus/AzaharPlus": "Azahar 3DS 模擬器增強分支，提供更多進階特色功能",
                    "Medard22/Dolphin-MMJR2-VBI": "Dolphin MMJR2 分支，新增 VBI 跳過黑客修正與官方同步補丁",
                    "SapphireRhodonite/Cemu": "Wii U 模擬器 Cemu 之 Android 移植版本",
                    "SSimco/Cemu": "Wii U 模擬器 Cemu 之 Android 移植開源專案",
                    "mupen64plus-ae/mupen64plus-ae": "經典任天堂 64 (N64) 模擬器 Android 移植版本 (Mupen64Plus AE)",
                    "R-YaTian/DraStic_rev_i18n": "NDS 模擬器 DraStic 繁中與在地化逆向修正版",
                    "ARMSX2/ARMSX2": "PlayStation 2 模擬器 ARM64 Android 移植專案",
                    "ARMSX2/ARMSX3": "RPCS3 (PS3 模擬器) 之 ARM64 Android 移植專案",
                    "rfandango/XenDroid": "XenDroid 模擬器相關核心與執行環境移植",
                    "Maddex712/WiiDS": "在 AYN Thor 原生執行 Wii 與 GameCube 遊戲並支援 NDS 風格雙螢幕的模擬器專案",
                    "igawa6/eden-duo": "支援雙螢幕掌機的 Eden Nintendo Switch 模擬器分支",
                    "mkaflowski/PPSSPP-Duo": "支援雙螢幕顯示的 PPSSPP PSP 模擬器分支"
                }
            },
            {
                "id": "tweaks-and-mods",
                "name": "硬體調校、雙螢幕補丁與遊戲輔助 (Tweaks & Mods)",
                "keywords": [
                    "tweak", "mod", "patch", "dlss", "frequency", "pserver", "switch", 
                    "hekate", "atmosphere", "overclock", "thermal", "fps", "lossless-scaling", 
                    "texture", "cheats", "hd-texture", "60fps", "governor", "sysfs"
                ],
                "repos": {
                    'lonewolf0622/HelixSR': '讓舊顯示卡與 Steam Deck 透過一般 GPU Compute Shader 執行 DLSS 與 FSR 4 超解析及補幀',
                    "keiretrogaming/pulse": "Android 掌機 CPU/GPU 頻率調節工具（免 Root / PServer 調校）",
                    "stormpanda/megingiard": "Android 掌機效能與驅動增強輔助模組",
                    "magiobus/thortranslate": "AYN Thor 掌機專用螢幕即時 OCR 翻譯與解說工具",
                    "PerryKum/ImageOverlay": "Android 掌機全域邊框與螢幕遮罩覆蓋工具",
                    "samyost1/tmc-android": "AYN Thor 薩爾達傳說：不可思議的帽子 雙螢幕模組（下螢幕地圖/背包）",
                    "samyost1/zelda3-android": "薩爾達傳說：眾神的三角神力 Android 原生反編譯移植版",
                    "viik4/iisu-asset-tool": "跨平台遊戲封面與客製化啟動器資源處理工具",
                    "FrankBarretta/LSFG-Android": "Lossless Scaling 幀生成演算法之 Android 應用實驗專案",
                    "rakanki911/DLSS5-Swapper": "一鍵安裝、調節與還原遊戲中 DLSS / FSR / XeSS 檔案與 OptiScaler 支援",
                    "xXJSONDeruloXx/decky-dlss-enabler": "SteamOS / Steam Deck 之 DLSS Enabler 外掛補丁工具",
                    "TexturesGuide/ALBW_4K_Setup": "薩爾達傳說：眾神的三角神力 2 4K 高畫質材質包設定指南",
                    "TexturesGuide/MM3D_4K_SetupGuide": "薩爾達傳說：穆修拉的面具 3D 4K 材質套件設定指南",
                    "TexturesGuide/SM3DL_4K_SetupGuide": "超級瑪利歐 3D 大陸 4K 材質套件設定指南",
                    "TexturesGuide/OoT3D_4K_SetupGuide": "薩爾達傳說：時之笛 3D 4K 高解析度材質包設定指南",
                    "TwilitRealm/dusklight": "經典冒險遊戲 PC 與現代掌機移植專案",
                    "igawa6/dusklight": "Dusklight 移植專案之社群維護分支",
                    "huangqian8/SwitchScript": "任天堂 Switch 大氣層客製化引導整合包產生指令碼",
                    "easyworld/hekate": "任天堂 Switch 繁體/簡體中文圖形介面引導載入程式 (Hekate)",
                    "rushiranpise/Shizuku-Next": "功能更豐富的 Shizuku 分支版本，強化設定流程、穩定度、介面與更多啟動方式",
                    "gaho727/rockmanx-survivors": "洛克人 X 主題倖存者風格同人遊戲專案"
                }
            },
            {
                "id": "windows-compatibility",
                "name": "Windows 轉譯與相容層 (Windows on ARM & Compatibility)",
                "keywords": [
                    "winlator", "compatibility", "wine", "box64", "box86", "fex", 
                    "proton", "gamenative", "hangover", "mobox", "directx", "vulkan", "dxvk"
                ],
                "repos": {
                    "WinNative-Emu/WinNative": "Android 平台上直接執行 Windows 遊戲之原生環境工具",
                    "utkarshdalal/GameNative": "Android 上原生執行 Steam、Epic、GOG 等 PC 遊戲的啟動與相容層",
                    "brunodev85/winlator": "經典 Android 執行 Windows (x86_64) 應用程式與 PC 遊戲之轉譯容器",
                    "Producdevity/gamehub-lite": "GameHub Lite 社群維護修改版，支援掌機遊戲啟動",
                    "The412Banner/BannerHub": "GameHub ReVanced 增強版，擴展 GOG、Epic 支援與介面自訂",
                    "kksimp/Mac.apk": "在 Apple Silicon Mac 上原生執行 Android 應用程式的工具",
                    "LiberNT/LiberNT": "以 C 語言開發的自由開源 Windows 相容作業系統"
                }
            },
            {
                "id": "controllers-and-peripherals",
                "name": "控制器與遊戲輸入周邊 (Controllers & Peripherals)",
                "keywords": [
                    "controller", "gamepad", "joystick", "rp2040", "input", "remap", 
                    "dualsense", "steam controller", "arcade", "stick", "d-pad", "xinput", "hid"
                ],
                "repos": {
                    "ddeverill/SteamlessController": "讓 2026 Steam Controller 與各類手把在非 Steam 環境中完美對應支援",
                    "awalol/DS5Dongle": "將 Raspberry Pi Pico 2 W 轉為 DualSense 5 藍牙無線接收器",
                    "OpenStickCommunity/GP2040-CE": "基於 RP2040 的開源多平台低延遲搖桿/格鬥手把韌體",
                    "sezanzeb/input-remapper": "Linux / 掌機裝置按鍵映射與巨集客製化工具",
                    "SplitScreen-Me/splitscreenme-nucleus": "Nucleus Co-op 本地多人分割螢幕同樂多開管理工具"
                }
            }
        ]
    },
    {
        "id": "streaming-and-remote-control",
        "name": "📡 串流、遠端遙控與跨裝置協作 (Streaming & Remote Control)",
        "desc": "包含 Moonlight/Sunshine 高畫質低延遲串流、PlayStation/Xbox 遙控串流用戶端，以及 scrcpy、RustDesk 跨裝置遙控。",
        "subcategories": [
            {
                "id": "moonlight-and-sunshine",
                "name": "Moonlight & Sunshine 生態系",
                "keywords": ["moonlight", "sunshine", "gamestream", "nvstream", "geforce-stream"],
                "repos": {
                    "Axixi2233/Sunshine": "自託管遊戲串流伺服端 Sunshine 社群最佳化版本",
                    "Axixi2233/moonlight-qt": "Moonlight PC 端 (Windows/Mac/Linux) 增強自訂版",
                    "Axixi2233/moonlight-android": "Moonlight Android 端阿西西修改版（掌機觸控與效能優化）",
                    "moonlight-stream/moonlight-android": "Moonlight 官方 Android GameStream 串流用戶端",
                    "moonlight-stream/moonlight-qt": "Moonlight 官方 PC (Qt) GameStream 串流用戶端",
                    "moonlight-stream/moonlight-ios": "Moonlight 官方 iOS / Apple TV GameStream 串流用戶端"
                }
            },
            {
                "id": "console-and-cloud-streaming",
                "name": "PlayStation / Xbox / 雲端串流",
                "keywords": [
                    "peasyo", "xstreaming", "remote play", "remote-play", "psplay", "chiaki", 
                    "greenlight", "xbplay", "opennow", "cloud gaming", "geforce now", "alvr", "vr-stream"
                ],
                "repos": {
                    "Geocld/PeaSyo-rs": "高效能 Android PlayStation 遠端遊玩用戶端 (Rust 核心)",
                    "Geocld/PeaSyo": "次世代開源 Android PlayStation 遠端串流用戶端",
                    "Geocld/PeaSyo4Desk": "PlayStation 桌面端遠端遊玩用戶端 (PeaSyo Desktop)",
                    "Geocld/XStreaming": "開源 Xbox 遠端遊玩與雲端串流用戶端 (Android)",
                    "Geocld/XStreamingDesktop": "開源 Xbox 桌面端串流應用程式 (Electron / TypeScript)",
                    "streamingdv/PSPlay-Application-Hosting": "PXPlay / PSPlay 官方遠端串流發布庫",
                    "OpenCloudGaming/OpenNOW": "開源第三方 GeForce NOW 串流客戶端 (OpenNOW)",
                    "Steam-Headless/docker-steam-headless": "無頭 (Headless) Steam Docker 映像檔，支援 NVIDIA GPU 串流",
                    "alvr-org/ALVR": "透過 Wi-Fi 將 PC VR 遊戲無線串流至獨立 VR 頭戴顯示器 (如 Quest)"
                }
            },
            {
                "id": "remote-desktop-and-control",
                "name": "跨裝置控制與桌面協作 (Remote Desktop & Control)",
                "keywords": [
                    "remote desktop", "scrcpy", "rustdesk", "deskflow", "synergy", 
                    "barrier", "kvm", "rdp", "vnc", "anydesk", "teamviewer"
                ],
                "repos": {
                    "Genymobile/scrcpy": "透過 USB / TCP-IP 投射與控制 Android 裝置螢幕（低延遲、高解析度）",
                    "rustdesk/rustdesk": "開源全平台遠端桌面連線工具，支援自建伺服器",
                    "deskflow/deskflow": "在多台電腦之間共享一套鍵盤與滑鼠（Synergy/Barrier 開源繼承者）",
                    "tetheron/tetheron": "以 Rust 開發的跨網路 Android 連接 Linux 桌面協作工具（對標 Windows 手機連結）",
                    "Saffsanity/sill": "免伺服器開源工具：將 Mac 任一視窗即時投射到 iPhone / iPad 並支援觸控、Apple Pencil、觸控板與鍵盤",
                    "jqssun/android-airplay-server": "首款支援鏡像、影片與音訊的 Android 開源 AirPlay 接收伺服器",
                    "tailscale/tailcat": "透過 Tailscale 資料平面運作（免控制平面）的類 netcat 網路傳輸工具",
                    "net-merge/net-merge": "在 Windows、macOS、Linux 與 Android 同時整合 Wi-Fi、有線網路與行動網路的連線負載平衡工具"
                }
            }
        ]
    },
    {
        "id": "ai-agents-and-llm-devtools",
        "name": "🤖 AI 代理、邊緣運算與開發輔助 (AI Agents & LLM DevTools)",
        "desc": "涵蓋自主 AI Agent 框架、Claude Code / Codex 擴展能力、邊緣裝置小模型推論與網頁/文件爬蟲解析。",
        "subcategories": [
            {
                "id": "ai-agents-and-harness",
                "name": "AI 代理與 Harness 框架 (Agents & Harness)",
                "keywords": [
                    "agent", "agents", "harness", "assistant", "bot", "claw", "openclaw", 
                    "autogen", "crewai", "langchain", "chatbot", "claude-code", "cursor", "codex", "mcp"
                ],
                "repos": {
                    "affaan-m/ECC": "AI Agent 執行環境效能最佳化系統，賦予 Claude Code / Cursor 技能與長效記憶",
                    "NousResearch/hermes-agent": "Nous Research 開源自主 AI 代理系統 (Hermes Agent)",
                    "NousResearch/hermes-plugin-backsearch": "Hermes Agent 外掛：提供時間切片歷史新聞搜尋與擷取",
                    "AstrBotDevs/AstrBot": "多平台社群軟體 (Discord/Telegram 等) AI 代理與 LLM 外掛框架",
                    "agenvoy/Agenvoy": "單一 Go 執行檔自託管 AI 代理，具備自我修復工具與沙盒測試能力",
                    "bytedance/UI-TARS-desktop": "多模態 GUI 視覺操控 AI 代理框架 (UI-TARS)",
                    "onyx-dot-app/onyx": "企業級開源 AI 知識庫檢索與多模型對話平台 (原 Danswer)",
                    "dongsheng123132/u-claw": "OpenClaw AI 助理離線免安裝整合環境",
                    "shengyu-meng/ClawLibrary": "2D 像素遊戲風格的 AI 代理控制中心與視覺化介面",
                    "anthropics/financial-services": "Anthropic 官方金融服務相關 AI 應用與工具資源"
                }
            },
            {
                "id": "token-optimization-and-skills",
                "name": "Token 優化、程式碼圖譜與 Skills",
                "keywords": [
                    "token", "tokens", "codegraph", "prompt", "prompts", "skill", 
                    "skills", "diagram", "context", "compress", "compression"
                ],
                "repos": {
                    "colbymchenry/codegraph": "預先索引程式碼知識圖譜，為 Claude Code / AntiGravity 大幅節省 Token 與工具呼叫",
                    "headroomlabs-ai/headroom": "在工具輸出、日誌與 RAG 輸入前智慧壓縮內容，節省 20%~95% Token 消耗",
                    "JuliusBrussee/caveman": "極致精簡 Prompt Token 壓縮工具，降低 LLM 呼叫開銷",
                    "cathrynlavery/diagram-design": "針對 AI 編程助理打造的高質感自包含 HTML + SVG 架構圖設計指南",
                    "google/skills": "Google 官方產品與雲端技術之 Agent Skills 擴展庫",
                    "emilkowalski/skills": "專為設計師與工程師打造的高品質前端與動效 Skills 指南",
                    "voidful/hung-yi-lee-skill": "蒸餾李宏毅老師深度學習與 Karpathy LLM 概念之 Agent 技能模組",
                    "htdt/godogen": "利用 Claude Code / Codex 自主進行 Godot 與 Bevy 遊戲開發的 AI 系統",
                    "nexu-io/open-design": "AI 程式設計代理的 UI 設計與視覺規範外掛"
                }
            },
            {
                "id": "edge-ai-and-local-inference",
                "name": "邊緣 AI 與本地模型推論 (Edge AI & Local Inference)",
                "keywords": [
                    "mlx", "local", "edge", "tiny", "inference", "moe", "llama.cpp", 
                    "ollama", "vllm", "quantization", "gguf", "npu", "on-device", "coreml"
                ],
                "repos": {
                    "leonickson1/Swiftlet": "在 Apple 裝置上透過 SSD 串流專家權重執行 35B/80B MoE 模型的 Swift/Metal 執行階段",
                    "jundot/omlx": "支援連續批次處理 (Continuous Batching) 的 Apple Silicon 高速 LLM 推論伺服器",
                    "raullenchai/Rapid-MLX": "專為 Apple Silicon 打造的極速本地 AI 執行引擎",
                    "exo-explore/exo": "在多台日常裝置（Mac/PC/手機）之間分散協同執行前沿 AI 大模型",
                    "cactus-compute/needle": "專為微型裝置打造的 2-bit (8-29MB) 超輕量自動化基礎模型",
                    "Mininglamp-AI/Mano-P": "開源邊緣裝置視覺-語言-動作 (GUI-VLA) 操控模型",
                    "Edge0-AI/Edge0": "邊緣端 AI 自動化與推論架構專案",
                    "ornith-ai/Ornith-1": "輕量化多模態邊緣推論模型專案",
                    "resemble-ai/chatterbox": "Resemble AI 開源的頂尖語音合成（SoTA TTS）模型",
                    "joshhu/looped-qwen4-4spark": "使用 4 台 DGX Spark 從原版 Qwen4-35B-A3B 訓練 Looped Transformer 的原理、腳本與完整訓練紀錄",
                    "index-tts/index-tts": "工業級可控且高效率的零樣本語音合成系統 (Zero-Shot TTS)"
                }
            },
            {
                "id": "doc-scraping-and-intelligence",
                "name": "文件解析、RAG 與情資視覺化 (Doc Scraping & Intelligence)",
                "keywords": [
                    "scraper", "scraping", "crawler", "crawl", "document", "pdf", 
                    "ocr", "vision", "tutor", "monitor", "rag", "embedding", "vector", "osint", "3d-globe"
                ],
                "repos": {
                    "unclecode/crawl4ai": "專為 LLM 打造的高速開源網頁爬蟲與資訊萃取框架 (Crawl4AI)",
                    "microsoft/markitdown": "微軟開源多格式文件 (Office/PDF) 轉換為 Markdown 工具",
                    "docling-project/docling": "IBM 開源高精準度文件解析與 GenAI 資料就緒轉換工具",
                    "img2threejs/img2threejs": "將參考圖片轉為程序化、可動畫的 Three.js 3D 模型程式碼",
                    "roboflow/supervision": "現代電腦視覺工具庫，支援物件偵測、追蹤與標註視覺化",
                    "HKUDS/DeepTutor": "香港大學開源終身個人化 AI 家教輔導系統",
                    "koala73/worldmonitor": "即時全球地緣與情報監控儀表板 (WorldMonitor)",
                    "bilawalsidhu/gods-eye-view": "真實開源空間情報與 3D 地球衛星軌跡即時視覺化模擬器"
                }
            }
        ]
    },
    {
        "id": "system-utilities-and-iot",
        "name": "🛠️ 系統優化、桌面工具與嵌入式 (System Utilities & IoT)",
        "desc": "涵蓋 Windows / Mac 系統瘦身調校、StreamDeck/Logitech 桌面周邊輔助、以及 ESP32 物聯網韌體。",
        "subcategories": [
            {
                "id": "os-optimizer-and-debloat",
                "name": "作業系統優化與瘦身 (OS Optimizer & Debloat)",
                "keywords": [
                    "optimizer", "optimization", "debloat", "debloater", "cleaner", 
                    "cleanup", "privacy", "tweaker", "container", "sysprep", "windows-11"
                ],
                "repos": {
                    "itsfatduck/optimizerDuck": "免費開源 Windows 深度優化、隱私強化與系統清理工具",
                    "thedogecraft/sparkle": "精緻現代的 Windows 瘦身與系統加速應用程式",
                    "AdventDevInc/kudu": "跨平台 (Win/Mac/Linux) 開源垃圾清理、快取掃描與安全管理工具",
                    "builtbybel/FluentTweaker": "微軟風格 Fluent 介面之 Windows 深度調校輔助工具",
                    "apple/container": "Apple 官方開源用於 macOS 上建立與執行 Linux 容器的輕量工具",
                    "microsoft/WindowsDeveloperConfig": "微軟官方 Windows 開發環境自動化安裝與設定腳本工具"
                }
            },
            {
                "id": "productivity-tools",
                "name": "實用周邊與日常生產力工具 (Productivity Tools)",
                "keywords": [
                    "cable", "streamdeck", "stream-deck", "logi", "tiles", "line", 
                    "hfs", "shopee", "bark", "notification", "obtainium", "font", "clipboard", "widget"
                ],
                "repos": {
                    'flameshot-org/flameshot': '簡潔強大的跨平台開源螢幕截圖與標註軟體',
                    'we-promise/sure': '開源個人財務管理與資產追蹤應用（支援自託管與 MCP／API 整合）',
                    'FortoGraphy/prism-download-manager': '免費開源跨平台 IDM 替代方案（最高 32 連線、影音／MP3／BT 下載與斷點續傳）',
                    'sudo-py-dev/reclaim': 'Rust 開發的桌面檔案救援工具，支援原生磁碟偵測與過濾還原',
                    "darrylmorley/whatcable": "macOS 狀態列小工具，插上 USB-C 即時顯示該線材真實傳輸速率與充電規格",
                    "timothycrosley/streamdeck-ui": "Linux 系統相容之 Elgato Stream Deck 控制軟體",
                    "tjsky/logi-options-plus-mini": "輕量化羅技 Logi Options+ 背景自訂按鍵對應工具",
                    "zeuikli/line-cheater": "iOS LINE 本地備份對話搜尋、匯出與安全瘦身工具 (桌面/CLI)",
                    "rejetto/hfs": "新世代 HFS 輕量級本機網頁檔案伺服器 (HTTP File Server)",
                    "Finb/Bark": "開源 iOS 隱私即時推送通知工具 (Bark)",
                    "flxholle/QuickTiles": "Android 快速設定面板 (Quick Settings Tiles) 功能擴展工具",
                    "ImranR98/Obtainium": "直接從 GitHub / GitLab 來源直接檢查並更新 Android 開源 App",
                    "ButTaiwan/bpmfvs": "台灣注音符號字型字形變體規格 (Bopomofo IVS)",
                    "bashalarmistalt/decimen-optical-transfer": "光學資料安全單向傳輸與驗證工具",
                    "LobsterTrap/tank-os": "輕量嵌入式作業系統概念原型",
                    "wdzeng/shopee-coins-bot": "台灣蝦皮每日簽到與領取蝦幣自動化機器人",
                    "subhra74/xdm": "Xtreme Download Manager：高速穩定的跨平台開源下載加速器與影音擷取工具",
                    "grapedjuice/ytm-rs": "以 Rust 開發的原生 YouTube Music 桌面播放器（無 Electron、支援同步卡拉 OK 歌詞與 30 種主題）",
                    "coollabsio/coolify": "可自託管的開源 PaaS 平台（替代 Vercel / Heroku / Netlify，支援一鍵部署 360+ 服務）",
                    "25Dark25/ObsLite": "以 Rust 開發的輕量級 OBS 風格螢幕錄影工具（支援硬體 H.264 錄製 MP4、桌面／麥克風音訊與全域快捷鍵）",
                    "xevrion/hatchzip": "免費開源跨平台原地解壓縮工具（ZIP / 7z / RAR / tar），無需額外暫存空間",
                    "Reukix/Reloc": "iOS 配件層級定位模擬器（iAP2 / MFi-v3 / NMEA）",
                    "anefzaoui/misterdownloadmanager": "純 Rust 從零開發的跨平台開源高速下載管理員",
                    "marmottajr/habblaud": "TypeScript 開發的 Habblaud 應用工具專案",
                    "hmjz100/LinkSwift": "基於 JavaScript 的雲端硬碟直鏈下載位址擷取工具",
                    "vChewing/vChewing-macOS": "唯音輸入法 macOS 版：純 Swift 開發、同時支援注音與拼音的免費開源輸入法",
                    "baoxin1100/TranslatorX": "即時視窗文字翻譯工具，可將目標視窗內容翻譯並浮動顯示於上方"
                }
            },
            {
                "id": "embedded-and-iot",
                "name": "嵌入式硬體與韌體工具 (Embedded & IoT)",
                "keywords": [
                    "esp32", "esp8266", "firmware", "tasmota", "esptool", "iot", 
                    "arduino", "stm32", "raspberry", "micropython", "flasher"
                ],
                "repos": {
                    "arendst/Tasmota": "經典 ESP8266 與 ESP32 開源物聯網替代韌體 (支援 MQTT/Home Assistant)",
                    "espressif/esptool": "樂鑫官方 ESP8266 / ESP32 晶片序列埠燒錄與韌體管理工具"
                }
            }
        ]
    }
]


def fetch_starred_repos(username):
    token = os.environ.get("GITHUB_TOKEN")
    headers = {
        "User-Agent": "Awesome-Stars-Generator",
        "Accept": "application/vnd.github.v3+json"
    }
    if token:
        headers["Authorization"] = f"token {token}"

    all_repos = []
    page = 1
    while True:
        url = f"https://api.github.com/users/{username}/starred?per_page=100&page={page}"
        req = urllib.request.Request(url, headers=headers)
        try:
            with urllib.request.urlopen(req) as resp:
                data = json.loads(resp.read().decode("utf-8"))
                if not data:
                    break
                all_repos.extend(data)
                if len(data) < 100:
                    break
                page += 1
        except urllib.error.HTTPError as e:
            print(f"HTTP 錯誤: {e.code} - {e.reason}")
            break
        except Exception as e:
            print(f"抓取發生錯誤: {e}")
            break

    return all_repos


def fetch_single_repo(repo_name):
    token = os.environ.get("GITHUB_TOKEN")
    headers = {
        "User-Agent": "Awesome-Stars-Generator",
        "Accept": "application/vnd.github.v3+json"
    }
    if token:
        headers["Authorization"] = f"token {token}"
    query_name = REPO_NAME_ALIASES.get(repo_name, repo_name)
    url = f"https://api.github.com/repos/{query_name}"
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except Exception as e:
        print(f"⚠️ 無法取得 {repo_name} 資訊: {e}")
        return {
            "full_name": repo_name,
            "html_url": f"https://github.com/{repo_name}",
            "language": "無",
            "stargazers_count": 0
        }


def classify_repo_automatically(repo, category_definitions):
    """
    依據新專案的 topics, name, description 計算加權分數，自動歸類至最合適的子分類
    """
    name = repo.get("name", "").lower()
    full_name = repo.get("full_name", "").lower()
    desc = (repo.get("description") or "").lower()
    topics = [t.lower() for t in repo.get("topics", [])]
    text_corpus = f"{name} {full_name} {desc} {' '.join(topics)}"

    best_subcat = None
    best_score = 0

    for cat in category_definitions:
        for subcat in cat["subcategories"]:
            score = 0
            keywords = subcat.get("keywords", [])
            for kw in keywords:
                kw_lower = kw.lower()
                # 1. 專案標籤 (Topics) 精確命中：權重最高 (+4)
                if kw_lower in topics:
                    score += 4
                # 2. 儲存庫名稱命中 (+3)
                if kw_lower in name or kw_lower in full_name:
                    score += 3
                # 3. 專案說明命中 (+2)
                if kw_lower in desc:
                    score += 2
                elif kw_lower in text_corpus:
                    score += 1

            if score > best_score:
                best_score = score
                best_subcat = (cat["id"], subcat["id"])

    # 若加權得分大於等於 2 分，視為顯著匹配
    if best_score >= 2:
        return best_subcat
    return None


def categorize_repos(repos):
    repo_map = {r["full_name"]: r for r in repos}
    classified = set()
    category_results = []

    # 1. 初始化結構與載入已知精選專案
    for cat in CATEGORY_DEFINITIONS:
        cat_data = {
            "id": cat["id"],
            "name": cat["name"],
            "desc": cat["desc"],
            "single_level": cat.get("single_level", False),
            "subcategories": []
        }
        for subcat in cat["subcategories"]:
            subcat_data = {
                "id": subcat["id"],
                "name": subcat["name"],
                "repos": []
            }
            for repo_name, custom_desc in subcat["repos"].items():
                if repo_name in repo_map:
                    r = repo_map[repo_name]
                else:
                    r = fetch_single_repo(repo_name)
                    repo_map[repo_name] = r
                classified.add(repo_name)
                language = REPO_CUSTOM_LANGUAGES.get(repo_name) or r.get("language") or "無"
                custom_url = REPO_CUSTOM_URLS.get(repo_name) or r.get("html_url") or f"https://github.com/{repo_name}"
                subcat_data["repos"].append({
                    "full_name": repo_name,
                    "url": custom_url,
                    "language": language,
                    "stars": r.get("stargazers_count", 0),
                    "has_code": check_has_code(repo_name, r),
                    "description": custom_desc
                })
            cat_data["subcategories"].append(subcat_data)
        category_results.append(cat_data)

    # 2. 智慧自動判斷：針對未來新加入的 Starred 專案進行加權分類
    unclassified_repos = [r for r in repos if r["full_name"] not in classified]
    unresolved_repos = []

    for r in unclassified_repos:
        matched = classify_repo_automatically(r, CATEGORY_DEFINITIONS)
        if matched:
            target_cat_id, target_subcat_id = matched
            placed = False
            for cat_data in category_results:
                if cat_data["id"] == target_cat_id:
                    for subcat_data in cat_data["subcategories"]:
                        if subcat_data["id"] == target_subcat_id:
                            desc = REPO_ZH_DESCRIPTIONS.get(r["full_name"]) or r.get("description") or "暫無描述"
                            custom_url = REPO_CUSTOM_URLS.get(r["full_name"]) or r["html_url"]
                            subcat_data["repos"].append({
                                "full_name": r["full_name"],
                                "url": custom_url,
                                "language": r.get("language") or "無",
                                "stars": r.get("stargazers_count", 0),
                                "has_code": check_has_code(r["full_name"], r),
                                "description": desc
                            })
                            classified.add(r["full_name"])
                            placed = True
                            break
                    if placed:
                        break
        else:
            unresolved_repos.append(r)

    # 3. 未命中特徵之專案不額外建立「最近新增」區塊，保持版面結構純淨
    if unresolved_repos:
        print(f"ℹ️ 略過未分類專案 ({len(unresolved_repos)} 個): {[r['full_name'] for r in unresolved_repos]}")

    return category_results


def generate_readme(category_results, total_count, username):
    now_str = datetime.now().strftime("%Y-%m-%d")
    lines = [
        f"# 🌟 {username} 的 GitHub 標記星號分類庫 (Awesome Stars)",
        "",
        f"[![Stars Count](https://img.shields.io/badge/Total%20Stars-{total_count}-blue?style=for-the-badge&logo=github)](https://github.com/{username}?tab=stars)",
        f"[![Last Updated](https://img.shields.io/badge/Last%20Updated-{now_str}-green?style=for-the-badge)](https://github.com/{username})",
        "[![License: MIT](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)](LICENSE)",
        "",
        f"> 本儲存庫為 **@{username}** 在 GitHub 上已標記星號（Starred）的優質開源專案全方位分類索引。",
        "> 內建多維度特徵演算法，新加星號自動智慧識別分類，並透過 GitHub Actions 定期自動排程更新。",
        "",
        "---",
        "",
        '<a id="toc"></a>',
        "## 📑 目錄導覽 (點擊可直接跳轉)",
        ""
    ]

    # 目錄摘要 (使用精準 HTML 錨點超連結)
    for cat in category_results:
        cat_total = sum(len(sub["repos"]) for sub in cat["subcategories"])
        lines.append(f"### 📂 [{cat['name']}](#{cat['id']}) ({cat_total})")
        if not cat.get("single_level"):
            for sub in cat["subcategories"]:
                lines.append(f"- [{sub['name']}](#{sub['id']}) `({len(sub['repos'])})`")
        lines.append("")

    lines.extend([
        "---",
        ""
    ])

    # 詳細清單
    for cat in category_results:
        lines.append(f'<a id="{cat["id"]}"></a>')
        lines.append(f"## {cat['name']}")
        lines.append(f"*{cat['desc']}*")
        lines.append("")

        is_single = cat.get("single_level", False)

        for sub in cat["subcategories"]:
            if not is_single:
                lines.append(f'<a id="{sub["id"]}"></a>')
                lines.append(f"### 📌 {sub['name']}")
                lines.append("")
            lines.append("| 儲存庫名稱 | 提供程式碼 | 專案定位與亮點特色 |")
            lines.append("| :--- | :---: | :--- |")

            for r in sub["repos"]:
                desc_cleaned = r['description'].replace("|", "\\|").replace("\n", " ").replace("\r", "")
                has_code = r.get("has_code", "✅ 是")
                lines.append(f"| [**{r['full_name']}**]({r['url']}) | {has_code} | {desc_cleaned} |")

            lines.append("")
            lines.append("[⬆ 回到目錄導覽](#toc)")
            lines.append("")

        lines.append("---")
        lines.append("")

    lines.extend([
        '<a id="automation"></a>',
        "## ⚙️ 自動化同步機制",
        "",
        "本儲存庫透過 `.github/workflows/update-stars.yml` 設定 GitHub Actions：",
        "* **智慧自動歸類**：每次同步時，系統會自動分析新標記星號專案的 Topics 標籤、專案描述與名稱關鍵字，自動匹配到最適合的分類中。",
        "* **排程定時更新**：每日午夜定時觸發執行，抓取最新 Starred 清單。",
        "* **手動即時觸發**：支援在 GitHub Actions 頁面隨時手動點擊「Run workflow」即時同步。",
        "",
        "[⬆ 回到目錄導覽](#toc)",
        "",
        "---",
        "",
        '<a id="license"></a>',
        "## 📜 授權協議",
        "",
        "本專案架構採用 [MIT License](LICENSE) 授權開源。"
    ])

    return "\n".join(lines)


def main():
    print(f"🔍 正在抓取 @{USERNAME} 的星號儲存庫...")
    repos = fetch_starred_repos(USERNAME)
    if not repos:
        print("⚠️ 未能抓取到專案資料，請檢查網路連線或 API Rate Limit。")
        return

    print(f"✅ 成功抓取 {len(repos)} 個標記星號專案！正在進行結構化分類...")
    categorized = categorize_repos(repos)
    readme_content = generate_readme(categorized, len(repos), USERNAME)

    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(readme_content)

    print(f"🎉 README.md 產生成功！路徑: {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
