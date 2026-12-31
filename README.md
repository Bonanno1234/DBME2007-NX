# Dragon Ball Z Mugen Edition 2007 - Nintendo Switch Port (Enhanced Edition)

<img width="1280" height="720" alt="2026123017165000" src="https://github.com/user-attachments/assets/9305c4da-b18d-4565-9912-e598bd643194" />

![Platform](https://img.shields.io/badge/Platform-Nintendo%20Switch-E60012?style=flat-square)
![Version](https://img.shields.io/badge/Release-v1.5.3-blue?style=flat-square)
![Status](https://img.shields.io/badge/Status-Playable-brightgreen?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-lightgrey?style=flat-square)

> **Language / Ngôn ngữ:** [English](#english) | [Tiếng Việt](#tiếng-việt)

---

<a name="english"></a>
## English

An unofficial **Native Nintendo Switch Port (Enhanced Edition)** of **Dragon Ball Z M.U.G.E.N Edition 2007**, built via **static x86-to-C++17 recompilation** paired with a custom Win32 / Allegro 4.0 / zlib / OGG+MP3 HLE runtime on **SDL2 + libnx** (no emulator, no Ikemen GO).

> **Disclaimer:** This repository and its releases contain only the native Switch port executable, runtime source code, and copyright-free patcher scripts. **No copyrighted game assets or original binaries are included.** You must provide your own copy of the original PC `Dragon Ball M.U.G.E.N Edition 2007` files (`DBME2007.exe`, `chars/`, `data/`, `font/`, `sound/`, `stages/`) to play.

### Screenshots / Gameplay

<!-- Replace with actual screenshots captured directly from Nintendo Switch hardware -->
| Loading / Main Menu | In-Game Match |
| :---: | :---: |
| <img width="1280" height="720" alt="2026123017170500" src="https://github.com/user-attachments/assets/625ea3be-b782-43ee-b39e-ba8ffc4da377" />| <img width="1280" height="720" alt="2026123017173600" src="https://github.com/user-attachments/assets/93bade6f-6827-46b8-814a-0f542cf1830c" /> |

### Features

<img width="1280" height="720" alt="2026123017171100" src="https://github.com/user-attachments/assets/6e18273a-76ac-4182-b2a1-2799997197f5" />

- **Native ARM64 Static Recompilation**: Runs the original 2007 engine logic natively on Nintendo Switch hardware at 60 FPS with dynamic guest RAM allocation up to **1024 MB** (in Title Override / Full RAM mode).
- **720p Switch In-Game Overlay (`R3`)**:
  - **2-Column Live Move Command (`P1 | P2`)** covering all characters with 8-directional arrow glyphs, compact `2X(↓↘→)` notation, and automatic `(ZR+...)` / `(ZL+...)` Easy Skill hints.
  - **4 Display Modes**: `16:9 Full`, `16:9 Smart Zoom`, `4:3 Ambient Fill`, and `4:3 Classic` + `Crisp Nearest / Smooth Linear` pixel filter + optional `CRT Scanlines`.
  - **BGM Volume**, **Easy Skill Toggle**, **Fast Boot Intro Skip**, and **Exit to Choose Character or Main Menu** saved persistently to `dbme2007_nx.ini`.
- **Easy Skill System (`ZR` / `ZL`) + Joy-Con D-Pad Diagonal Assist**:
  - One-press Special, 2xQCF Super/Ultimate, and simultaneous 2/3-button combo shortcuts tailored for Joy-Con / Pro Controller (toggle ON/OFF in `R3 -> Settings`).
  - Automatic 2-frame diagonal injection (`↘` / `↙`) when rolling discrete Joy-Con D-Pad buttons.
- **Audio Engine Overhaul**: Float-accumulated SDL2 mixer with Allegro `[0, 255]` volume/pan clamping, linear interpolation, and transparent `tanh` soft-limiter to eliminate clipping during Super/Beam attacks; native `stb_vorbis` (OGG) and `dr_mp3` (MP3) BGM playback.
- **Full 59-Character Roster & Copyright-Free Character Bug Patcher (`tools/apply_charfix.py`)**: Fixes original 2007 MUGEN character script bugs (stuck charge-ball Explods when hit-canceled and Training Mode control freezes) directly on your own legal `chars/` folder.
- **Custom 720p Loading Screen & Switch Icon**: Centered Dragon Ball Z loading screen artwork embedded in RomFS + custom 256×256 icon.
- **Local 2-Player Support**: Second Joy-Con pair / Pro Controller auto-mapped for VS Mode.

### Requirements & Installation

- **Requirements:** Modded Nintendo Switch running custom firmware (**Atmosphere** / **HOS [e.g., 19.0.1+]**) and original PC files from **Dragon Ball M.U.G.E.N Edition 2007**.
- **Installation Steps:**
  1. Download `DBME2007-NX_v1.5.3_GitHub_Release.zip` from the [Releases](../../releases) page.
  2. Extract the archive to the root of your SD card:
     ```text
     sdmc:/switch/DBME2007-NX/
     |-- DBME2007-NX.nro
     |-- DBME2007.exe   <-- Copy from your original PC game
     |-- chars/         <-- Copy from your original PC game
     |-- data/          <-- Copy from your original PC game
     |-- font/          <-- Copy from your original PC game
     |-- sound/         <-- Copy from your original PC game
     `-- stages/        <-- Copy from your original PC game
     ```
  3. *(Recommended)* Run the included copyright-free patcher on your PC copy of `chars/` before copying to SD to fix original 2007 character script bugs (Training Mode freeze & stuck beam Explods):
     ```bash
     python3 tools/apply_charfix.py /path/to/DBME2007/chars
     ```
  4. Launch **Dragon Ball Z Mugen Edition 2007** via **Homebrew Menu** using **Title Override / Full RAM mode** (hold `R` while launching any installed game on the Home Menu).

### Controls

<img width="1280" height="720" alt="2026123017173900" src="https://github.com/user-attachments/assets/e8428ab6-85df-4bd4-87c2-c7d1fb2e8558" />

| Action | Switch Input |
| :--- | :--- |
| Move / Jump / Crouch | D-Pad / Left Stick |
| Light / Medium / Heavy Punch (`X / Y / Z`) | `Y` / `X` / `R` |
| Light / Medium / Heavy Kick (`A / B / C`) | `B` / `A` / `L` |
| Start / Taunt / Transform | `+` (Plus) |
| Back / Cancel / Return to Menu (`ESC`) | `-` (Minus) |
| In-Game Port Menu (Move Command, Controls, Settings) | `R3` (or `L3` on Single Joy-Con L) |
| Switch Menu Tabs (inside Overlay) | `ZR` (or `Y` on Single Joy-Con) |

#### Easy Skill Shortcuts *(Toggle ON/OFF in `R3 -> Settings`)*

| Shortcut | Output Command | Typical Move |
| :--- | :--- | :--- |
| `ZR + Y / X / B / A` | `↓ ↘ → + Y / X / B / A` | Forward Special / Ki Beam |
| `ZR + L / R` | `↓ ↘ → ↓ ↘ → + L / R` | Super / Ultimate |
| `ZL + Y / X / B` | `↓ ↙ ← + Y / X / B` | Back Special |
| `ZL + A` | `[Y] + [X]` | Fly / Transform / Rush |
| `ZL + R` | `[X] + [R]` | Teleport / Burst |
| `ZL + L` | `[Y] + [X] + [R]` | 3-Button Super / Charge |

*(Direction automatically follows your last Left/Right input; hold Left/Right to override.)*

### Selecting Hidden Characters

The Character Select grid includes hidden rows below the bottom visible row (`Goku San → Random`). Move down past the bottom visible row (or press `↑` from the top row to wrap around):
- **Hidden Row 1 (`↓` once):** `SSJ4VegetaSVC`, `Goku`, `Cell1`, `Shin Buu`, `JssGohan`, `Goku SSJ5`, `Mystic Gohan`
- **Hidden Row 2 (`↓` twice):** `kwhale`, `Kraken` *(+ 6 extra hidden slots if you add the remaining unlisted `chars/` folders in `data/select.def`: `ssj3`, `GotenGT`, `Ultimate-gohan`, `ICell`, `Goku SSJ2`, and `son-goku` with `rows = 10` in `data/system.def`)*

### Testing Status

Tested on real Nintendo Switch hardware in **Title Override (Full RAM mode, 1024 MB guest heap)** for **v1.5.6**:

| Component | Status | Notes |
| :--- | :---: | :--- |
| Boot & Main Menus | Verified | Full 77 MB intro and Fast Skip mode both work cleanly |
| Arcade Mode & Character Cutscenes | Verified | Post-cutscene heap overrun crash fixed (Krillin, Gohan2 tien, etc.) |
| Training Mode & Core Gameplay | Verified | Controls, `R3` overlay, Easy Skill (`ZR`/`ZL`), and 59-char Training Mode fix verified |
| Performance (Handheld / Docked) | Verified | Smooth 60 FPS gameplay |
| Audio & Music (OGG / MP3 / SFX) | Verified | Super/Beam clipping fixed via volume clamping + soft-limiter |
| Options Load / Save & Settings | Verified | `dbme2007_nx.ini` and MUGEN Options Load/Save verified without crash |
| All 59 Characters & 38 Stages | Verified / Partial | All 59 chars & 38 stages audited; community feedback welcome for rare edge cases |
| Local 2-Player VS Mode | Partial | Controller 2 auto-mapped; needs broader community testing across Joy-Con/Pro combos |

### Known Issues

- **[Limitation]** Applet Mode (launching via Album) may run out of RAM during the 77 MB boot intro — always launch via **Title Override** (hold `R` on a game).
- **[Minor]** Full 77 MB `intro.sff` takes a few seconds on cold boot; enable `BOOT INTRO: FAST SKIP` in `R3 -> Settings` for 2–3s boot.
- **[Original Game Quirk]** When **SuperPiccolo** (`chars/SuperNamek`) is in a match (including as Training Mode P2), a row of `0000000000` digits appears near the bottom — this is SuperPiccolo's built-in Battle Experience counter from the original 2007 character, not a port bug.

### How to Report a Bug

Open a [GitHub Issue](../../issues/new/choose) using the **Bug Report** template with your port version, HOS/Atmosphere version, launch mode, characters/stage, reproduction steps, `sdmc:/switch/DBME2007-NX/dbme2007_nx.log`, and `sdmc:/atmosphere/crash_reports/` (if crashed).

### Changelog

#### v1.5.6 - 2026-12-31 (Latest)
- **In-Game Recovery Tools (`R3 -> Settings`):**
  - **`FIX FREEZE (RESET ROUND & UNSTUCK FIGHTERS)`:** Clears stuck keys/macros and pulses WinMUGEN native `F4` Round Reset to immediately unstuck frozen fighters or broken animations.
  - **`FIX MOVE CMD (RE-DETECT P1 & P2 FROM RAM)`:** Reads active P1/P2 fighter names directly from WinMUGEN guest RAM (`0x4B5B4C -> +0xB754 / +0xB758`) with persistent fallback cache, and permanently removes the `vs.ogg` Move Command wipe in `bgm_player.cpp` + auto-recovers whenever opening `R3`.

#### v1.5.5 - 2026-12-31 
- **In-Game Recovery Tools (`R3 -> Settings`):**
  - **`FIX FREEZE (RESET ROUND & UNSTUCK FIGHTERS)`:** Clears stuck keys/macros and pulses WinMUGEN native `F4` Round Reset to immediately unstuck frozen fighters or broken animations.
  - **`FIX MOVE CMD (RE-DETECT P1 & P2 FROM RAM)`:** Reads active P1/P2 fighter names directly from WinMUGEN guest RAM (`0x4B5B4C -> +0xB754 / +0xB758`) with persistent fallback cache, and permanently removes the `vs.ogg` Move Command wipe in `bgm_player.cpp` + auto-recovers whenever opening `R3`.

#### v1.5.4 - 2026-12-31
- **In-Game Recovery Tools (`R3 -> Settings`):**
  - **`FIX FREEZE (RESET ROUND & UNSTUCK FIGHTERS)`:** Clears stuck keys/macros and pulses WinMUGEN native `F4` Round Reset to immediately unstuck frozen fighters or broken animations.
  - **`FIX MOVE CMD (RE-DETECT P1 & P2 FROM RAM)`:** Reads active P1/P2 fighter names directly from WinMUGEN guest RAM (`0x4B5B4C -> +0xB754 / +0xB758`) with persistent fallback cache, and permanently removes the `vs.ogg` Move Command wipe in `bgm_player.cpp` + auto-recovers whenever opening `R3`.

#### v1.5.3 - 2026-12-31
- **Full 2-Joy-Con & 2-Player Input Overhaul:**
  - Fixed duplicate `SDL_CONTROLLERDEVICEADDED` registration and added `SDL_CONTROLLERDEVICEREMOVED` hot-swap cleanup so switching live between Handheld, 2 Single Horizontal Joy-Cons, and 2 Full Controllers (Dual Joy-Con / Pro Controller) works seamlessly without restarting.
  - Added full **Left Stick movement**, **Easy Skill (`ZR`/`ZL`)**, and **D-Pad Diagonal Assist** for **Player 2** (previously P2 analog stick and Easy Skill were unmapped, blocking movement on a Single Horizontal Joy-Con).
  - Added native **Single Horizontal Joy-Con** support for both P1 and P2: `SL`/`SR` map cleanly to Heavy Kick / Heavy Punch (`c`/`z`), P1 Stick Click (`L3`/`R3`) opens the Port Menu, Left Stick + `Y` navigate/switch tabs inside the Port Menu, `[SL+SR]+[-]` / `[SL+SR]+[+]` provide P1 Start/ESC, and both `+` and `-` work as P2 Start/Taunt.

#### v1.5.2c - 2026-12-30
- **Full 59-Character Bug-Fix Patcher (`tools/apply_charfix.py`):** Added a copyright-free patcher covering all 59 original 2007 characters:
  - Fixed stuck charge-ball / beam `Explod`s when hit-canceled on **Super Gogeta** (State 2600 `ID = 193` + `[State -2, CleanStuckBall2600]`) and 55 stuck-prone `removetime = -1, bindtime = -1` Explods across 11 additional characters.
  - Fixed Training Mode control freeze on **Mistic Gohan** and **GOKUSSJ3** (invalid `192`/`193` intro jump targets) plus universal `[State 0, FixTrainingCtrl]` across all 59 characters and `Fallback191` for 7 random-only `[Statedef 190]` dispatchers.

#### v1.5.2 - 2026-12-30
- **Arcade Cutscene Heap Fix:** Added a 32-byte tail guard (`kTailGuard = 32u`) to every block in `guest_alloc` / `guest_realloc` (with `HeapSize` updated to `used_sz - 48u`), eliminating post-cutscene `Assert failure in array.h line 110` / `array.c line 154` / `BG error` crashes caused by WinMUGEN PCX RLE tail overruns during character `intro.sff` playback (e.g., Krillin, Gohan2 tien).
- **Win32 `VirtualAlloc` Compliance:** Preserved already-committed pages on `VirtualAlloc(MEM_COMMIT)` and moved page zeroing to `VirtualFree(MEM_DECOMMIT)`.

#### v1.5.1 - 2026-12-30
- Added custom 720p Dragon Ball Z loading screen (`romfs/loading_bg.bmp`) with mathematically centered text and custom 256×256 icon.
- Added **Easy Skill System** (`ZR`/`ZL` Special, 2xQCF Super, simultaneous 2/3-button combos) + Joy-Con D-Pad Diagonal Assist + live `(ZR+...)`/`(ZL+...)` hints in Move Command.
- Remapped **Port Menu** to `R3` and **Start / Taunt** to `+`; added `EXIT TO CHOOSE CHARACTER OR MAIN MENU`.
- Fixed **Options Load/Save Data Abort crash** (`ecx` underflow in `rep_stos`/`rep_movs` and 32-bit bounds-check wraparound in `cpu.h`).
- Fixed **stage sprite heap corruption (`stages/namek.def`)** via Win32-compliant 64 KB-aligned `VirtualAlloc`, safe `VirtualFree` (`MEM_DECOMMIT` vs `MEM_RELEASE`), `guest_realloc` UAF fix + in-place expansion, `HeapSize` fix, and 1024 MB guest RAM.
- Fixed Super/Beam audio clipping (`[0, 255]` clamping + float mixer + `tanh` soft-limiter) and wired Allegro `GFX_VTABLE` `clear_to_color` / `putpixel` for Super/Transform cut-ins.

### Building from Source & Credits

Requires [devkitPro](https://devkitpro.org/) (`switch-dev`, `switch-sdl2`): `make -f Makefile.switch -j$(nproc)`

- **Original Game:** Dragon Ball M.U.G.E.N Edition 2007 community creators & Elecbyte (M.U.G.E.N)
- **Port Author:** Bonano
- **Libraries:** devkitPro, libnx, SDL2, `stb_vorbis`, `dr_mp3`, zlib

---

<a name="tiếng-việt"></a>
## Tiếng Việt

Bản **Native Nintendo Switch Port (Enhanced Edition)** không chính thức của **Dragon Ball Z M.U.G.E.N Edition 2007**, được xây dựng bằng phương pháp **biên dịch tĩnh (Static Recompilation) từ x86 sang C++17** kết hợp lớp HLE runtime Win32 / Allegro 4.0 / zlib / OGG+MP3 chạy thuần trên **SDL2 + libnx** (không giả lập, không dùng Ikemen GO).

> **Lưu ý bản quyền:** Kho mã nguồn và gói phát hành này chỉ chứa file thực thi bản port, mã nguồn runtime và công cụ vá lỗi tự động. **Không bao gồm bất kỳ tài nguyên hay file game gốc có bản quyền nào.** Bạn cần tự chuẩn bị bộ file gốc bản PC (`DBME2007.exe`, `chars/`, `data/`, `font/`, `sound/`, `stages/`) để chơi.

### Tính năng nổi bật

- **Chạy thuần ARM64 ở 60 FPS**: Giữ nguyên 100% logic game và gameplay bản PC 2007, tự động cấp phát RAM khách lên tới **1024 MB** khi chạy ở chế độ Full RAM (Title Override).
- **Menu Overlay 720p tối ưu cho Switch (`R3`)**:
  - **Bảng Move Command 2 cột (`P1 | P2`)** tự nhận diện nhân vật trong trận, hiển thị mũi tên 8 hướng rõ nét và tự động gắn phím tắt Easy Skill `(ZR+...)` / `(ZL+...)` ngay sau tuyệt chiêu.
  - **4 chế độ màn hình**: `16:9 Full`, `16:9 Smart Zoom`, `4:3 Ambient Fill`, `4:3 Classic`, kèm bộ lọc nét/mịn, CRT Scanlines, chỉnh âm lượng BGM, bỏ qua Intro 77 MB nhanh trong 2–3 giây và nút **Thoát về màn chọn nhân vật / Menu chính** (lưu tự động vào `dbme2007_nx.ini`).
- **Hệ thống Easy Skill (`ZR` / `ZL`) & Hỗ trợ góc chéo D-Pad Joy-Con**:
  - Ra chiêu đặc biệt, tuyệt chiêu 2 vòng và tổ hợp 2–3 nút chỉ bằng 1 thao tác giữ `ZR`/`ZL` + nút đánh (có công tắc Bật/Tắt trong `R3 → Settings`).
  - Tự chèn 2 frame góc chéo (`↘`/`↙`) khi bấm D-Pad rời trên Joy-Con giúp xoay chiêu tay mượt hơn.
- **Vá triệt để lỗi Arcade & 59 nhân vật (v1.5.3)**:
  - Sửa lỗi crash `Assert failure in array.h line 110` sau cutscene Arcade (Krillin, Gohan2 tien...).
  - Kèm script vá lỗi không chứa file bản quyền `tools/apply_charfix.py` sửa dứt điểm lỗi dính quả cầu chưởng khi bị đánh cancel (Super Gogeta + 11 nhân vật khác) và lỗi đứng im không điều khiển được trong Training Mode (Mistic Gohan, GOKUSSJ3 + toàn bộ 59 nhân vật).
- **Nâng cấp âm thanh & màn hình loading**: Bộ trộn âm thanh float + giới hạn mềm `tanh` loại bỏ hoàn toàn tiếng rè khi tung chưởng; màn hình loading 720p nền Dragon Ball Z căn chữ chuẩn tâm kèm icon 256×256.
- **Hỗ trợ 2 người chơi (VS Mode)**: Tự động nhận tay cầm thứ 2.

### Hướng dẫn cài đặt

1. Tải `DBME2007-NX_v1.5.3_GitHub_Release.zip` ở trang [Releases](../../releases) và giải nén vào gốc thẻ nhớ SD:
   ```text
   sdmc:/switch/DBME2007-NX/
   |-- DBME2007-NX.nro
   |-- DBME2007.exe   <-- Chép từ bản PC gốc
   |-- chars/         <-- Chép từ bản PC gốc
   |-- data/          <-- Chép từ bản PC gốc
   |-- font/          <-- Chép từ bản PC gốc
   |-- sound/         <-- Chép từ bản PC gốc
   `-- stages/        <-- Chép từ bản PC gốc
   ```
2. *(Khuyên dùng)* Chạy script vá lỗi 59 nhân vật trên thư mục `chars/` bản PC gốc của bạn trước khi chép vào thẻ nhớ:
   ```bash
   python3 tools/apply_charfix.py /duong/dan/toi/DBME2007/chars
   ```
3. Mở game qua **Homebrew Menu ở chế độ Title Override / Full RAM** (giữ nút `R` khi mở một game bất kỳ trên Home Menu — không chạy bằng Applet Mode từ Album để tránh thiếu RAM).

### Bảng nút điều khiển

| Chức năng | Phím trên Switch |
| :--- | :--- |
| Di chuyển / Nhảy / Ngồi | D-Pad / Cần trái |
| Đấm Nhẹ / Vừa / Mạnh (`X / Y / Z`) | `Y` / `X` / `R` |
| Đá Nhẹ / Vừa / Mạnh (`A / B / C`) | `B` / `A` / `L` |
| Start / Taunt / Biến hình | `+` (Plus) |
| Quay lại / Hủy (`ESC`) | `-` (Minus) |
| Mở / Đóng Menu Port (Move Command, Controls, Settings) | `R3` (hoặc `L3` trên 1 Joy-Con trái) |
| Chuyển tab trong Menu Port | `ZR` (hoặc `Y` trên 1 Joy-Con đơn) |

#### Phím tắt Easy Skill *(Bật/Tắt trong `R3 → Settings`)*

| Tổ hợp phím | Lệnh phát ra | Nhóm chiêu |
| :--- | :--- | :--- |
| `ZR + Y / X / B / A` | `↓ ↘ → + Y / X / B / A` | Chưởng / Chiêu vòng tiến |
| `ZR + L / R` | `↓ ↘ → ↓ ↘ → + L / R` | Tuyệt chiêu Super / Ultimate |
| `ZL + Y / X / B` | `↓ ↙ ← + Y / X / B` | Chiêu vòng lùi |
| `ZL + A` | `[Y] + [X]` | Bay / Biến hình / Lao tới |
| `ZL + R` | `[X] + [R]` | Dịch chuyển / Bùng nổ |
| `ZL + L` | `[Y] + [X] + [R]` | Tổ hợp 3 nút / Gồng / Super |

### Cách chọn nhân vật ẩn

Ở màn hình **Character Select**, di chuyển xuống dưới hàng cuối cùng thấy được (`Goku San → Random`) rồi bấm **`↓` (Xuống)** (hoặc từ hàng trên cùng bấm **`↑`** để vòng ngược xuống):
- **Hàng ẩn 1 (`↓` 1 lần):** `SSJ4VegetaSVC`, `Goku`, `Cell1`, `Shin Buu`, `JssGohan`, **`Goku SSJ5`**, **`Mystic Gohan`**
- **Hàng ẩn 2 (`↓` 2 lần):** **`kwhale`**, **`Kraken`** *(và tối đa thêm 6 nhân vật có sẵn trong `chars/` gồm `ssj3`, `GotenGT`, `Ultimate-gohan`, `ICell`, `Goku SSJ2`, `son-goku` nếu bạn mở khóa thêm trong `data/select.def` và đặt `rows = 10` trong `data/system.def`)*

### Báo lỗi & Tác giả

- Nếu gặp lỗi, hãy mở [GitHub Issue](../../issues/new/choose) và đính kèm `sdmc:/switch/DBME2007-NX/dbme2007_nx.log` (cùng log trong `sdmc:/atmosphere/crash_reports/` nếu bị crash).
- **Tác giả bản Port:** Bonano
