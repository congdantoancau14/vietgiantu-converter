import os

html_v4_1 = r"""<!DOCTYPE html>
<html lang="vi">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>CQN ⇔ VGT Âm Vị Converter (v4.1 - Restored v3.1 Filter)</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <style>
        .tone-char { color: #94a3b8; font-weight: 700; }
        .ignored-token {
            color: #0284c7;
            background-color: #f0f9ff;
            border-radius: 3px;
            padding: 0 2px;
        }
        .ambig-token {
            background-color: #fef3c7;
            color: #92400e;
            border-bottom: 1.5px dashed #d97706;
            border-radius: 3px;
            padding: 0 2px;
        }
        .restored-token {
            background-color: #ecfdf5;
            color: #065f46;
            border-bottom: 1.5px solid #10b981;
            border-radius: 3px;
            padding: 0 2px;
        }
        .word-span { cursor: pointer; transition: background-color 0.12s ease; }
        .word-span:hover { background-color: #e2e8f0; border-radius: 3px; }
        .vgt-font { font-family: 'JetBrains Mono', 'Fira Code', 'Courier New', monospace; }
        textarea::-webkit-scrollbar, .output-box::-webkit-scrollbar { width: 8px; }
        textarea::-webkit-scrollbar-thumb, .output-box::-webkit-scrollbar-thumb { background: #cbd5e1; border-radius: 4px; }
        #wordPopover { position: fixed; z-index: 50; display: none; }
        .tab-btn.active { border-bottom: 2px solid #2563eb; color: #1d4ed8; font-weight: 600; }
    </style>
</head>
<body class="bg-slate-50 text-slate-800 min-h-screen p-4 md:p-8">
    <div class="max-w-6xl mx-auto">
        <header class="mb-5 flex flex-col md:flex-row md:items-end md:justify-between gap-4 border-b border-slate-200 pb-4">
            <div>
                <h1 class="text-2xl md:text-3xl font-bold text-slate-900">
                    Công Cụ Chuyển Đổi <span class="text-blue-600">CQN ⇔ VGT</span>
                    <span class="text-xs font-semibold bg-emerald-100 text-emerald-700 px-2 py-0.5 rounded align-middle ml-1">v4.1</span>
                </h1>
                <p class="text-sm text-slate-500 mt-1">
                    Khôi phục bộ lọc ngoại ngữ v3.1 • Tách dấu câu sạch • Cảnh báo từ mơ hồ • Hover xem gốc • Click hồi phục
                </p>
            </div>
            <div class="flex flex-wrap items-center gap-2">
                <label class="inline-flex items-center cursor-pointer select-none bg-white border border-slate-200 px-3 py-1.5 rounded-lg shadow-sm text-xs font-medium">
                    <input type="checkbox" id="toggleToneColor" checked class="mr-2 accent-slate-500">
                    <span>Tô <span class="text-slate-400 font-bold">màu xám</span> dấu thanh</span>
                </label>
                <label class="inline-flex items-center cursor-pointer select-none bg-white border border-slate-200 px-3 py-1.5 rounded-lg shadow-sm text-xs font-medium">
                    <input type="checkbox" id="toggleIgnoreHighlight" checked class="mr-2 accent-sky-500">
                    <span>Từ <span class="text-sky-600 font-semibold">giữ nguyên</span></span>
                </label>
                <label class="inline-flex items-center cursor-pointer select-none bg-white border border-slate-200 px-3 py-1.5 rounded-lg shadow-sm text-xs font-medium">
                    <input type="checkbox" id="toggleAmbigHighlight" checked class="mr-2 accent-amber-500">
                    <span>Cảnh báo <span class="text-amber-700 font-semibold">từ mơ hồ</span></span>
                </label>
            </div>
        </header>

        <div class="bg-white border border-slate-200 rounded-xl p-3 mb-4 shadow-sm flex flex-wrap items-center justify-between gap-3">
            <div class="flex items-center gap-2">
                <span id="srcLabel" class="font-semibold text-sm px-3 py-1 rounded-md bg-emerald-50 text-emerald-700 border border-emerald-200">Chữ Quốc Ngữ (CQN)</span>
                <button id="swapBtn" title="Đảo chiều chuyển đổi" class="flex items-center gap-1.5 px-3 py-1.5 rounded-lg bg-slate-100 hover:bg-slate-200 text-slate-700 text-sm font-medium transition">
                    <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8 7h12m0 0l-4-4m4 4l-4 4m0 6H4m0 0l4 4m-4-4l4-4"></path></svg>
                    Đảo chiều
                </button>
                <span id="dstLabel" class="font-semibold text-sm px-3 py-1 rounded-md bg-blue-50 text-blue-700 border border-blue-200">Việt Giản Tự (VGT)</span>
            </div>
            <div class="flex items-center gap-2">
                <button id="sampleBtn" class="px-3 py-1.5 rounded-lg bg-amber-50 hover:bg-amber-100 text-amber-800 border border-amber-200 text-sm font-medium transition">Nạp mẫu XAML / Compose</button>
                <button id="clearBtn" class="px-3 py-1.5 rounded-lg bg-slate-100 hover:bg-red-50 hover:text-red-600 text-slate-600 text-sm font-medium transition">Xóa</button>
                <button id="copyBtn" class="px-3 py-1.5 rounded-lg bg-blue-600 hover:bg-blue-700 text-white text-sm font-medium transition">Sao chép kết quả</button>
            </div>
        </div>

        <div class="grid grid-cols-1 lg:grid-cols-2 gap-4 mb-6">
            <div class="flex flex-col">
                <textarea id="inputText" rows="12" placeholder="Nhập hoặc dán văn bản tiếng Việt / VGT tại đây..." class="w-full h-72 p-4 rounded-xl border border-slate-300 focus:border-blue-500 focus:ring-2 focus:ring-blue-100 outline-none resize-none text-sm leading-relaxed bg-white shadow-sm"></textarea>
                <div class="text-xs text-slate-500 mt-1.5 flex justify-between px-1">
                    <span id="charCount">0 ký tự</span>
                    <span>Giữ nguyên @Composable, C#, .xaml, CamelCase &amp; từ Anh</span>
                </div>
            </div>
            <div class="flex flex-col">
                <div id="outputBox" class="output-box w-full h-72 p-4 rounded-xl border border-slate-300 bg-white shadow-sm overflow-y-auto text-sm leading-relaxed whitespace-pre-wrap break-words vgt-font"></div>
                <div class="text-xs text-slate-500 mt-1.5 flex justify-between px-1">
                    <span id="statsText">Chưa có dữ liệu</span>
                    <span class="text-slate-400">Hover xem ánh xạ • Click hồi phục từ gốc</span>
                </div>
            </div>
        </div>

        <section class="bg-white border border-slate-200 rounded-xl p-5 shadow-sm mb-6">
            <div class="flex flex-wrap items-center justify-between gap-2 border-b border-slate-200 pb-3 mb-4">
                <h2 class="text-lg font-bold text-slate-800">Bảng Quy Tắc Chuyển Đổi VGT Âm Vị</h2>
                <div class="flex gap-2 text-sm">
                    <button class="tab-btn active px-3 py-1" data-tab="tab-core">Quy tắc cốt lõi (v1)</button>
                    <button class="tab-btn px-3 py-1 text-slate-600" data-tab="tab-extra">Quy tắc khác cần lưu ý</button>
                </div>
            </div>
            <div id="tab-core" class="grid grid-cols-1 md:grid-cols-2 gap-4 text-sm">
                <div class="p-3 rounded-lg border border-slate-200 bg-slate-50">
                    <div class="font-semibold text-slate-800 mb-2">Nguyên âm đơn &amp; đôi</div>
                    <div class="grid grid-cols-2 gap-1 font-mono text-xs">
                        <div>a/ă/â → a/ae/e</div><div>o/ô/ơ → o/ou/ea</div>
                        <div>e/ê/i/y → ee/ei/i/i</div><div>u/ư → u/ii</div>
                        <div>iê/ia → ie</div><div>uô/ua → uo • ươ/ưa → ia</div>
                    </div>
                </div>
                <div class="p-3 rounded-lg border border-slate-200 bg-slate-50">
                    <div class="font-semibold text-slate-800 mb-2">Phụ âm đầu</div>
                    <div class="font-mono text-xs leading-relaxed">
                        c/k→k, ch→c, d→z, đ→d, gi→j, gh→g, kh→x, ng/ngh→w, nh→y, p→pp, ph→f, qu→ku, th→q, tr→p, x→ch
                    </div>
                </div>
                <div class="p-3 rounded-lg border border-slate-200 bg-slate-50">
                    <div class="font-semibold text-slate-800 mb-2">Bán nguyên âm đầu</div>
                    <div class="font-mono text-xs leading-relaxed">
                        oa→ua, oă→uae, oe→uee, uâ→ue, uê→uei, uơ→uea, uy→wi, uyê→wie
                    </div>
                </div>
                <div class="p-3 rounded-lg border border-slate-200 bg-slate-50">
                    <div class="font-semibold text-slate-800 mb-2">Thanh điệu &amp; Nhập thanh</div>
                    <div class="text-xs space-y-1">
                        <div>Kết thúc nguyên âm: <span class="tone-char">h s r x v</span></div>
                        <div>Kết thúc phụ âm vang: <span class="tone-char">e a i o u</span></div>
                        <div>Nhập thanh (c/ch/p/t): Dương → <span class="font-mono">c/k/p/t</span>, Âm → <span class="font-mono">g/j/b/d</span></div>
                    </div>
                </div>
            </div>
            <div id="tab-extra" class="hidden text-sm text-slate-600 space-y-2">
                <p>• <strong>Khôi phục bộ lọc v3.1:</strong> Kết hợp từ điển thuật ngữ, hậu tố tiếng Anh và kiểm tra cấu trúc âm tiết tiếng Việt trước khi dịch CQN → VGT.</p>
                <p>• <strong>Dịch ngược VGT → CQN:</strong> Mang tính ước lượng do mất thông tin (c/k/q, i/y, âm đầu trùng); nên dùng cảnh báo từ mơ hồ + click hồi phục.</p>
                <p>• <strong>Cụm ngoại lệ:</strong> <code>tuyệt ↔ twied</code>, <code>công năng ↔ koung naeng</code>, <code>Menu</code> giữ nguyên.</p>
            </div>
        </section>

        <details class="bg-white border border-slate-200 rounded-xl p-4 shadow-sm text-xs text-slate-600">
            <summary class="cursor-pointer font-semibold text-slate-700 select-none">Debug &amp; Nhật ký xử lý (thu gọn)</summary>
            <div class="mt-3 space-y-2">
                <div id="debugSummary" class="font-mono bg-slate-50 border border-slate-200 rounded p-2">Chưa có log.</div>
                <pre id="debugLog" class="font-mono bg-slate-900 text-slate-100 rounded p-3 overflow-x-auto max-h-48"></pre>
            </div>
        </details>
    </div>

    <div id="wordPopover" class="bg-white border border-slate-200 rounded-lg shadow-lg p-3 text-xs w-60">
        <div class="font-semibold text-slate-700 mb-1">Chi tiết ánh xạ</div>
        <div id="popoverMapping" class="font-mono bg-slate-50 border border-slate-200 rounded px-2 py-1 mb-2 text-slate-800 break-all"></div>
        <div class="flex gap-2">
            <button id="popoverToggleBtn" class="flex-1 px-2 py-1.5 rounded bg-blue-600 hover:bg-blue-700 text-white font-medium transition">Hồi phục từ gốc</button>
            <button id="popoverCloseBtn" class="px-2 py-1.5 rounded bg-slate-100 hover:bg-slate-200 text-slate-600 font-medium transition">Đóng</button>
        </div>
    </div>

    <script>
        const TONE_MARKS = { '\u0300': 1, '\u0301': 2, '\u0309': 3, '\u0303': 4, '\u0323': 5 };
        const TONE_VOWEL_OPEN = ['', 'h', 's', 'r', 'x', 'v'];
        const TONE_CONSONANT  = ['', 'e', 'a', 'i', 'o', 'u'];

        const INITIAL_CQN_TO_VGT = {
            'ngh': 'w', 'ng': 'w', 'nh': 'y', 'ch': 'c', 'kh': 'x',
            'ph': 'f', 'th': 'q', 'tr': 'p', 'gi': 'j', 'gh': 'g',
            'qu': 'ku', 'c': 'k', 'k': 'k', 'd': 'z', 'đ': 'd',
            'p': 'pp', 'x': 'ch',
            'b': 'b', 'g': 'g', 'h': 'h', 'l': 'l', 'm': 'm',
            'n': 'n', 'r': 'r', 's': 's', 't': 't', 'v': 'v'
        };

        const VOWEL_MAP_CQN_TO_VGT = {
            'iêu': 'ieu', 'yêu': 'ieu', 'ươu': 'iau', 'ươi': 'iai', 'uôi': 'uoi',
            'uya': 'wia', 'uyê': 'wie',
            'iê': 'ie', 'ia': 'ie', 'yê': 'ie',
            'uô': 'uo', 'ua': 'uo',
            'ươ': 'ia', 'ưa': 'ia',
            'oă': 'uae', 'oa': 'ua', 'oe': 'uee',
            'uâ': 'ue', 'uê': 'uei', 'uơ': 'uea', 'uy': 'wi',
            'a': 'a', 'ă': 'ae', 'â': 'e',
            'e': 'ee', 'ê': 'ei', 'i': 'i', 'y': 'i',
            'o': 'o', 'ô': 'ou', 'ơ': 'ea',
            'u': 'u', 'ư': 'ii'
        };

        const CQN_PHRASE_TO_VGT = { 'công năng': 'koung naeng', 'tuyệt': 'twied' };
        const VGT_PHRASE_TO_CQN = { 'koung naeng': 'công năng', 'twied': 'tuyệt', 'wied': 'tuyệt', 'menu': 'Menu' };

        const VIET_CHARS_REGEX = /[àáạảãâầấậẩẫăằắặẳẵèéẹẻẽêềếệểễìíịỉĩòóọỏõôồốộổỗơờớợởỡùúụủũưừứựửữỳýỵỷỹđÀÁẠẢÃÂẦẤẬẨẪĂẰẮẶẲẴÈÉẸẺẼÊỀẾỆỂỄÌÍỊỈĨÒÓỌỎÕÔỒỐỘỔỖƠỜỚỢỞỠÙÚỤỦŨƯỪỨỰỬỮỲÝỴỶỸĐ]/;

        // Khôi phục đầy đủ từ điển thuật ngữ & tiếng Anh của v3.1
        const ENGLISH_STRICT_SET = new Set([
            'if', 'else', 'for', 'while', 'return', 'var', 'let', 'const', 'class', 'struct',
            'code', 'node', 'data', 'state', 'view', 'views', 'tool', 'tools', 'file', 'files',
            'markup', 'logic', 'binding', 'command', 'converter', 'trigger', 'string', 'holder',
            'compose', 'apple', 'android', 'kotlin', 'swift', 'framework', 'refactor', 'reactive',
            'boilerplate', 'type', 'safe', 'composable', 'source', 'generator', 'designer',
            'component', 'target', 'registry', 'script', 'batch', 'shortcut', 'taskbar', 'windows',
            'app', 'apps', 'icon', 'gui', 'xml', 'xaml', 'ui', 'api', 'id', 'html', 'css', 'json',
            'menu', 'exe', 'bat', 'cmd'
        ]);

        const AMBIGUOUS_VGT_WORDS = new Set([
            'menu', 'time', 'name', 'game', 'line', 'note', 'done', 'date', 'more', 'role',
            'base', 'case', 'page', 'size', 'mode', 'save', 'home', 'make', 'take',
            'give', 'live', 'love', 'have', 'move', 'same', 'some', 'come', 'one',
            'two', 'ten', 'man', 'men', 'pan', 'pin', 'ban', 'can', 'tin', 'tan',
            'con', 'son', 'lon', 'bin', 'bit', 'hit', 'sit', 'lit', 'log', 'tag',
            'bug', 'run', 'sum', 'min', 'max', 'top', 'bot', 'hot', 'lot', 'not',
            'node', 'data', 'code'
        ]);

        const VGT_TO_CQN_EXCEPTIONS = {
            'pong': 'trong', 'pang': 'trang', 'xoung': 'không', 'twih': 'tùy',
            'twied': 'tuyệt', 'wied': 'tuyệt', 'koung': 'công', 'naeng': 'năng',
            'yiing': 'nhưng', 'qeer': 'thẻ', 'qoung': 'thông', 'pung': 'trung',
            'twis': 'túy', 'deir': 'đẩy', 'ieus': 'yếu', 'iei': 'yếu',
            'kei': 'cây', 'zei': 'dây', 'qai': 'thay', 'ngai': 'ngay', 'wai': 'ngay',
            'menu': 'Menu'
        };

        function escapeHtml(text) {
            return text.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
        }

        function applyCase(str, isCap) {
            if (!isCap || !str) return str;
            return str[0].toUpperCase() + str.slice(1);
        }

        function extractTone(str) {
            const nfd = str.normalize('NFD');
            let tone = 0, base = '';
            for (const ch of nfd) {
                if (TONE_MARKS[ch] !== undefined) tone = TONE_MARKS[ch];
                else base += ch;
            }
            return { base: base.normalize('NFC'), tone };
        }

        function applyToneToCQN(vowelPart, tone) {
            if (!tone) return vowelPart;
            const toneMarkChar = Object.keys(TONE_MARKS).find(k => TONE_MARKS[k] === tone);
            if (!toneMarkChar) return vowelPart;
            const vLower = vowelPart.toLowerCase();
            const priority = ['ê', 'ơ', 'â', 'ô', 'ă', 'ư'];
            let targetIdx = -1;
            for (const p of priority) {
                const idx = vLower.indexOf(p);
                if (idx !== -1) { targetIdx = idx; break; }
            }
            if (targetIdx === -1) {
                const vowels = [...vowelPart].map((c, i) => 'aeiouy'.includes(c.toLowerCase()) ? i : -1).filter(i => i !== -1);
                if (vowels.length === 0) return vowelPart;
                targetIdx = vowels.length === 1 ? vowels[0] : (/^(oa|oe|uy)$/i.test(vLower) ? vowels[1] : vowels[0]);
            }
            const chars = [...vowelPart];
            chars[targetIdx] = (chars[targetIdx] + toneMarkChar).normalize('NFC');
            return chars.join('');
        }

        function shouldIgnoreCQN(word) {
            if (!word) return true;
            const lower = word.toLowerCase();
            if (/[\d._\\:@#$%^&*=+<>]/.test(word)) return true;
            if (VIET_CHARS_REGEX.test(word)) return false;
            if (ENGLISH_STRICT_SET.has(lower)) return true;
            if (word.length > 1 && word === word.toUpperCase()) return true;
            if (/[a-z][A-Z]/.test(word)) return true;
            if (/[fjwz]/i.test(lower)) return true;
            if (/^(br|bl|cr|cl|dr|fr|fl|gr|gl|pr|pl|sc|sk|sl|sm|sn|sp|st|sw|tw|wr|sh|wh)/i.test(lower)) return true;
            if (/(ck|ct|ft|lt|mp|nd|nt|pt|rd|rk|rn|rp|rt|sk|sp|st|xt|bb|cc|dd|ff|gg|ll|mm|nn|pp|rr|ss|tt|zz|tch|ing|tion|ment|ness|able|ible|ize|ise|ate|ous|ive|ful|less)$/i.test(lower)) return true;

            const match = lower.match(/^(ngh|ng|nh|ch|kh|ph|th|tr|gi|gh|qu|[bcdfghklmnpqrstvx])?([aeiouy]+)(ng|nh|ch|[cmnpt])?$/);
            if (!match) return true;
            const vowel = match[2];
            const coda = match[3] || '';
            if (coda === '' && !/[aeiouy]$/.test(lower)) return true;
            if (/^(oo|ee|ea|ou|ow|ew|aw)$/.test(vowel)) return true;
            if (lower.length > 7) return true;
            return false;
        }

        function convertWordCQNtoVGT(rawWord) {
            if (shouldIgnoreCQN(rawWord)) {
                return { text: rawWord, body: rawWord, toneChar: '', ignored: true, ambiguous: AMBIGUOUS_VGT_WORDS.has(rawWord.toLowerCase()) };
            }
            const isCap = rawWord[0] === rawWord[0].toUpperCase() && rawWord[0] !== rawWord[0].toLowerCase();
            const lower = rawWord.toLowerCase();
            if (lower === 'tuyệt') {
                const body = applyCase('twie', isCap);
                return { text: body + 'd', body, toneChar: 'd', ignored: false, ambiguous: false };
            }
            const { base, tone } = extractTone(lower);

            let onset = '', rest = base;
            for (const k of Object.keys(INITIAL_CQN_TO_VGT).sort((a, b) => b.length - a.length)) {
                if (base.startsWith(k)) { onset = k; rest = base.slice(k.length); break; }
            }
            if (onset === 'gi' && (rest === '' || !/^[aăâeêioôơuưy]/.test(rest))) rest = 'i' + rest;

            let coda = '';
            for (const c of ['ng', 'nh', 'ch', 'c', 'm', 'n', 'p', 't']) {
                if (rest.endsWith(c)) { coda = c; rest = rest.slice(0, rest.length - c.length); break; }
            }

            const vgtOnset = onset ? INITIAL_CQN_TO_VGT[onset] : '';
            let vgtVowel = rest;
            const vKeys = Object.keys(VOWEL_MAP_CQN_TO_VGT).sort((a, b) => b.length - a.length);
            let mapped = false;
            for (const vk of vKeys) {
                if (vgtVowel === vk) { vgtVowel = VOWEL_MAP_CQN_TO_VGT[vk]; mapped = true; break; }
            }
            if (!mapped) {
                const semi = vgtVowel.match(/^(.*?)([iouy])$/);
                if (semi && VOWEL_MAP_CQN_TO_VGT[semi[1]]) {
                    vgtVowel = VOWEL_MAP_CQN_TO_VGT[semi[1]] + (semi[2] === 'y' ? 'i' : semi[2]);
                } else {
                    vgtVowel = [...vgtVowel].map(ch => VOWEL_MAP_CQN_TO_VGT[ch] || ch).join('');
                }
            }

            let vgtCoda = coda, toneChar = '';
            if (['c', 'ch', 'p', 't'].includes(coda)) {
                const isHeavy = tone === 5;
                if (coda === 'ch') vgtCoda = isHeavy ? 'j' : 'k';
                else if (coda === 'c') vgtCoda = isHeavy ? 'g' : 'c';
                else if (coda === 'p') vgtCoda = isHeavy ? 'b' : 'p';
                else if (coda === 't') vgtCoda = isHeavy ? 'd' : 't';
            } else if (coda) {
                toneChar = TONE_CONSONANT[tone] || '';
            } else {
                toneChar = TONE_VOWEL_OPEN[tone] || '';
            }

            const body = applyCase(vgtOnset + vgtVowel + vgtCoda, isCap);
            const fullText = body + toneChar;
            return { text: fullText, body, toneChar, ignored: false, ambiguous: AMBIGUOUS_VGT_WORDS.has(fullText.toLowerCase()) };
        }

        const VGT_ONSETS = ['pp', 'ch', 'k', 'c', 'z', 'd', 'j', 'x', 'w', 'y', 'f', 'q', 'p', 'b', 'g', 'h', 'l', 'm', 'n', 'r', 's', 't', 'v'];
        const VGT_VOWELS_MAP = {
            'iau': 'ươu', 'iai': 'ươi', 'uoi': 'uôi', 'ieu': 'iêu',
            'wie': 'uyê', 'wia': 'uya', 'uae': 'oă', 'uee': 'oe', 'uei': 'uê', 'uea': 'uơ',
            'ae': 'ă', 'ee': 'e', 'ei': 'ê', 'ou': 'ô', 'ea': 'ơ', 'ii': 'ư',
            'ie': 'iê', 'uo': 'uô', 'ia': 'ươ', 'ua': 'oa', 'ue': 'uâ', 'wi': 'uy',
            'a': 'a', 'e': 'â', 'i': 'i', 'o': 'o', 'u': 'u'
        };
        const VGT_TO_CQN_ONSET = {
            'pp': 'p', 'ch': 'x', 'k': 'c', 'c': 'ch', 'z': 'd', 'd': 'đ',
            'j': 'gi', 'x': 'kh', 'w': 'ng', 'y': 'nh', 'f': 'ph', 'q': 'th', 'p': 'tr',
            'b': 'b', 'g': 'g', 'h': 'h', 'l': 'l', 'm': 'm', 'n': 'n', 'r': 'r', 's': 's', 't': 't', 'v': 'v'
        };

        function shouldIgnoreVGT(word) {
            if (!word) return true;
            const lower = word.toLowerCase();
            if (/[\d._\\:@#$%^&*=+<>]/.test(word)) return true;
            if (ENGLISH_STRICT_SET.has(lower)) return true;
            if (word.length > 1 && word === word.toUpperCase()) return true;
            if (/[a-z][A-Z]/.test(word)) return true;
            if (/^(br|bl|cr|cl|dr|fr|fl|gr|gl|pr|pl|sc|sk|sl|sm|sn|sp|st|sw|tw|wr|sh|wh)/i.test(lower)) return true;
            if (/(ck|ct|ft|lt|mp|nd|nt|pt|rd|rk|rn|rp|rt|sk|sp|st|xt|tch|ing|tion|ment|ness|able|ible|ee[rt]|stri)$/i.test(lower)) return true;
            if (lower.length > 8) return true;
            return false;
        }

        function convertWordVGTtoCQN(rawWord) {
            const lower = rawWord.toLowerCase();
            if (lower === 'menu') return { text: 'Menu', body: 'Menu', toneChar: '', ignored: true, ambiguous: true };
            if (shouldIgnoreVGT(rawWord)) {
                return { text: rawWord, body: rawWord, toneChar: '', ignored: true, ambiguous: AMBIGUOUS_VGT_WORDS.has(lower) };
            }
            const isCap = rawWord[0] === rawWord[0].toUpperCase() && rawWord[0] !== rawWord[0].toLowerCase();
            if (VGT_TO_CQN_EXCEPTIONS[lower]) {
                const res = applyCase(VGT_TO_CQN_EXCEPTIONS[lower], isCap);
                return { text: res, body: res, toneChar: '', ignored: false, ambiguous: AMBIGUOUS_VGT_WORDS.has(lower) };
            }

            let onset = '', rest = lower;
            for (const o of VGT_ONSETS) {
                if (lower.startsWith(o)) { onset = o; rest = lower.slice(o.length); break; }
            }
            if (!rest || !/[aeiou]/.test(rest)) {
                return { text: rawWord, body: rawWord, toneChar: '', ignored: true, ambiguous: false };
            }

            let tone = 0, coda = '', vowelPart = rest;
            const consToneMatch = rest.match(/^(.*?)(ng|nh|m|n)([eaiou])$/);
            const stopMatch = rest.match(/^(.*?)([kjcgpbtd])$/);
            const consPlainMatch = rest.match(/^(.*?)(ng|nh|m|n)$/);
            const openToneMatch = rest.match(/^(.*?)([hsrxv])$/);

            if (consToneMatch && consToneMatch[1].length > 0) {
                vowelPart = consToneMatch[1]; coda = consToneMatch[2]; tone = TONE_CONSONANT.indexOf(consToneMatch[3]);
            } else if (stopMatch && stopMatch[1].length > 0) {
                vowelPart = stopMatch[1];
                const sc = stopMatch[2];
                if (sc === 'k') { coda = 'ch'; tone = 2; }
                else if (sc === 'j') { coda = 'ch'; tone = 5; }
                else if (sc === 'c') { coda = 'c'; tone = 2; }
                else if (sc === 'g') { coda = 'c'; tone = 5; }
                else if (sc === 'p') { coda = 'p'; tone = 2; }
                else if (sc === 'b') { coda = 'p'; tone = 5; }
                else if (sc === 't') { coda = 't'; tone = 2; }
                else if (sc === 'd') { coda = 't'; tone = 5; }
            } else if (consPlainMatch && consPlainMatch[1].length > 0) {
                vowelPart = consPlainMatch[1]; coda = consPlainMatch[2]; tone = 0;
            } else if (openToneMatch && openToneMatch[1].length > 0) {
                vowelPart = openToneMatch[1]; coda = ''; tone = TONE_VOWEL_OPEN.indexOf(openToneMatch[2]);
            }

            let cqnOnset = onset ? (VGT_TO_CQN_ONSET[onset] || onset) : '';
            let isQu = false;
            if (onset === 'k' && vowelPart.startsWith('u') && vowelPart.length > 1) {
                const afterU = vowelPart.slice(1);
                if (!(afterU === 'o' && coda === '') && /^[aeiou]/.test(afterU)) {
                    cqnOnset = 'qu'; vowelPart = afterU; isQu = true;
                }
            }

            let cqnVowel = VGT_VOWELS_MAP[vowelPart] || '';
            if (!cqnVowel) {
                const semi = vowelPart.match(/^(.*?)([iu])$/);
                if (semi && VGT_VOWELS_MAP[semi[1]]) cqnVowel = VGT_VOWELS_MAP[semi[1]] + semi[2];
                else {
                    let i = 0;
                    const keys = Object.keys(VGT_VOWELS_MAP).sort((a, b) => b.length - a.length);
                    while (i < vowelPart.length) {
                        const hit = keys.find(k => vowelPart.startsWith(k, i));
                        if (!hit) return { text: rawWord, body: rawWord, toneChar: '', ignored: true, ambiguous: false };
                        cqnVowel += VGT_VOWELS_MAP[hit]; i += hit.length;
                    }
                }
            }

            if (coda === '') {
                if (cqnVowel === 'iê') cqnVowel = 'ia';
                if (cqnVowel === 'uô') cqnVowel = 'ua';
                if (cqnVowel === 'ươ') cqnVowel = 'ưa';
            }

            const startsWithEEI = /^[eêi]/.test(cqnVowel);
            if (!isQu) {
                if (cqnOnset === 'g' && startsWithEEI) cqnOnset = 'gh';
                if (cqnOnset === 'ng' && startsWithEEI) cqnOnset = 'ngh';
                if (cqnOnset === 'c' && startsWithEEI) cqnOnset = 'k';
            }

            cqnVowel = applyToneToCQN(cqnVowel, tone);
            const plain = applyCase(cqnOnset + cqnVowel + coda, isCap);
            return { text: plain, body: plain, toneChar: '', ignored: false, ambiguous: AMBIGUOUS_VGT_WORDS.has(lower) };
        }

        let isCQNtoVGT = true;
        let restoredIndices = new Set();
        let currentTokensData = [];
        let activePopoverIdx = -1;

        const inputText = document.getElementById('inputText');
        const outputBox = document.getElementById('outputBox');
        const swapBtn = document.getElementById('swapBtn');
        const sampleBtn = document.getElementById('sampleBtn');
        const clearBtn = document.getElementById('clearBtn');
        const copyBtn = document.getElementById('copyBtn');
        const toggleToneColor = document.getElementById('toggleToneColor');
        const toggleIgnoreHighlight = document.getElementById('toggleIgnoreHighlight');
        const toggleAmbigHighlight = document.getElementById('toggleAmbigHighlight');
        const srcLabel = document.getElementById('srcLabel');
        const dstLabel = document.getElementById('dstLabel');
        const charCount = document.getElementById('charCount');
        const statsText = document.getElementById('statsText');
        const debugSummary = document.getElementById('debugSummary');
        const debugLog = document.getElementById('debugLog');
        const wordPopover = document.getElementById('wordPopover');
        const popoverMapping = document.getElementById('popoverMapping');
        const popoverToggleBtn = document.getElementById('popoverToggleBtn');
        const popoverCloseBtn = document.getElementById('popoverCloseBtn');

        function getPlainOutput() { return currentTokensData.map(t => t.display).join(''); }

        function processText(resetRestored = false) {
            if (resetRestored) restoredIndices.clear();
            const raw = inputText.value;
            charCount.textContent = `${raw.length} ký tự`;
            wordPopover.style.display = 'none';

            if (!raw.trim()) {
                outputBox.innerHTML = '<span class="text-slate-400 italic">Kết quả sẽ hiển thị tại đây...</span>';
                statsText.textContent = 'Chưa có dữ liệu';
                currentTokensData = [];
                return;
            }

            const highlightTone = toggleToneColor.checked;
            const highlightIgnored = toggleIgnoreHighlight.checked;
            const highlightAmbig = toggleAmbigHighlight.checked;

            const tokenRegex = /([\p{L}\p{M}\d_]+|\/|[.,!?;:…()"“”'‘’\-–—]+|\s+|[^\p{L}\p{M}\d_\/.,!?;:…()"“”'‘’\-–—\s]+)/gu;
            const tokens = raw.match(tokenRegex) || [];

            currentTokensData = [];
            let htmlParts = [];
            let logs = [];
            let convertedCount = 0, ignoredCount = 0, ambigCount = 0;
            const phraseMap = isCQNtoVGT ? CQN_PHRASE_TO_VGT : VGT_PHRASE_TO_CQN;

            let i = 0;
            while (i < tokens.length) {
                const tok = tokens[i];
                if (/^[\p{L}\p{M}\d_]+$/u.test(tok)) {
                    if (i + 2 < tokens.length && /^\s+$/.test(tokens[i + 1]) && /^[\p{L}\p{M}\d_]+$/u.test(tokens[i + 2])) {
                        const pairKey = `${tok} ${tokens[i + 2]}`.toLowerCase();
                        if (phraseMap[pairKey]) {
                            const rawPhrase = `${tok}${tokens[i + 1]}${tokens[i + 2]}`;
                            const outPhrase = phraseMap[pairKey];
                            const idx = currentTokensData.length;
                            const isRestored = restoredIndices.has(idx);
                            const display = isRestored ? rawPhrase : outPhrase;
                            currentTokensData.push({ idx, original: rawPhrase, converted: outPhrase, display, ignored: false, ambiguous: false });
                            convertedCount++;
                            const cls = isRestored ? 'word-span restored-token' : 'word-span';
                            htmlParts.push(`<span class="${cls}" data-idx="${idx}" title="${escapeHtml(rawPhrase)} → ${escapeHtml(outPhrase)}">${escapeHtml(display)}</span>`);
                            logs.push(`[PHRASE] ${rawPhrase} -> ${display}`);
                            i += 3;
                            continue;
                        }
                    }

                    const res = isCQNtoVGT ? convertWordCQNtoVGT(tok) : convertWordVGTtoCQN(tok);
                    const idx = currentTokensData.length;
                    const isRestored = restoredIndices.has(idx);
                    const display = isRestored ? tok : res.text;
                    currentTokensData.push({ idx, original: tok, converted: res.text, display, ignored: res.ignored, ambiguous: res.ambiguous });

                    if (res.ignored) ignoredCount++; else convertedCount++;
                    if (res.ambiguous && !isRestored) ambigCount++;

                    let cls = 'word-span';
                    let innerHtml = '';
                    if (isRestored) {
                        cls += ' restored-token';
                        innerHtml = escapeHtml(tok);
                    } else if (res.ignored) {
                        if (highlightIgnored) cls += ' ignored-token';
                        innerHtml = escapeHtml(res.text);
                    } else {
                        if (res.ambiguous && highlightAmbig) cls += ' ambig-token';
                        innerHtml = escapeHtml(res.body) + (res.toneChar ? (highlightTone ? `<span class="tone-char">${res.toneChar}</span>` : res.toneChar) : '');
                    }

                    const title = `"${tok}" → "${res.text}"${res.ambiguous ? ' [Từ mơ hồ]' : ''}`;
                    htmlParts.push(`<span class="${cls}" data-idx="${idx}" title="${escapeHtml(title)}">${innerHtml}</span>`);
                    logs.push(`[${res.ignored ? 'SKIP' : 'OK'}] ${tok} -> ${display}`);
                } else {
                    const idx = currentTokensData.length;
                    currentTokensData.push({ idx, original: tok, converted: tok, display: tok, ignored: true, ambiguous: false });
                    htmlParts.push(escapeHtml(tok));
                }
                i++;
            }

            outputBox.innerHTML = htmlParts.join('');
            statsText.textContent = `Đã chuyển: ${convertedCount} • Giữ nguyên: ${ignoredCount} • Mơ hồ: ${ambigCount}`;
            debugSummary.textContent = `Mode: ${isCQNtoVGT ? 'CQN -> VGT' : 'VGT -> CQN'} | Converted: ${convertedCount} | Ignored: ${ignoredCount} | Ambiguous: ${ambigCount}`;
            debugLog.textContent = logs.slice(0, 80).join('\n');
        }

        outputBox.addEventListener('click', (e) => {
            const span = e.target.closest('.word-span');
            if (!span) { wordPopover.style.display = 'none'; return; }
            const idx = Number(span.dataset.idx);
            const data = currentTokensData[idx];
            if (!data || data.original === data.converted) return;
            activePopoverIdx = idx;
            const isRestored = restoredIndices.has(idx);
            popoverMapping.textContent = `${data.original} → ${data.converted}`;
            popoverToggleBtn.textContent = isRestored ? 'Dịch lại' : 'Hồi phục từ gốc';
            const rect = span.getBoundingClientRect();
            wordPopover.style.display = 'block';
            wordPopover.style.left = `${Math.max(8, Math.min(rect.left, window.innerWidth - 252))}px`;
            wordPopover.style.top = `${rect.bottom + 6}px`;
        });

        popoverToggleBtn.addEventListener('click', () => {
            if (activePopoverIdx < 0) return;
            if (restoredIndices.has(activePopoverIdx)) restoredIndices.delete(activePopoverIdx);
            else restoredIndices.add(activePopoverIdx);
            processText(false);
        });

        popoverCloseBtn.addEventListener('click', () => { wordPopover.style.display = 'none'; });
        document.addEventListener('click', (e) => {
            if (!e.target.closest('#wordPopover') && !e.target.closest('.word-span')) wordPopover.style.display = 'none';
        });

        document.querySelectorAll('.tab-btn').forEach(btn => {
            btn.addEventListener('click', () => {
                document.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active', 'text-blue-700'));
                btn.classList.add('active');
                document.getElementById('tab-core').classList.toggle('hidden', btn.dataset.tab !== 'tab-core');
                document.getElementById('tab-extra').classList.toggle('hidden', btn.dataset.tab !== 'tab-extra');
            });
        });

        swapBtn.addEventListener('click', () => {
            const plain = getPlainOutput();
            isCQNtoVGT = !isCQNtoVGT;
            srcLabel.textContent = isCQNtoVGT ? 'Chữ Quốc Ngữ (CQN)' : 'Việt Giản Tự (VGT)';
            dstLabel.textContent = isCQNtoVGT ? 'Việt Giản Tự (VGT)' : 'Chữ Quốc Ngữ (CQN)';
            outputBox.classList.toggle('vgt-font', isCQNtoVGT);
            if (plain) inputText.value = plain;
            processText(true);
        });

        sampleBtn.addEventListener('click', () => {
            isCQNtoVGT = true;
            srcLabel.textContent = 'Chữ Quốc Ngữ (CQN)';
            dstLabel.textContent = 'Việt Giản Tự (VGT)';
            outputBox.classList.add('vgt-font');
            inputText.value = 'Jetpack Compose, Apple, Data, node, source, code, boilerplate, else, reactive, type, @Composable, công năng tuyệt vời, Menu.';
            processText(true);
        });

        clearBtn.addEventListener('click', () => { inputText.value = ''; processText(true); });
        copyBtn.addEventListener('click', () => {
            navigator.clipboard.writeText(getPlainOutput()).then(() => {
                const old = copyBtn.textContent;
                copyBtn.textContent = 'Đã sao chép!';
                setTimeout(() => copyBtn.textContent = old, 1500);
            });
        });

        inputText.addEventListener('input', () => processText(true));
        toggleToneColor.addEventListener('change', () => processText(false));
        toggleIgnoreHighlight.addEventListener('change', () => processText(false));
        toggleAmbigHighlight.addEventListener('change', () => processText(false));

        processText(true);
    </script>
</body>
</html>
"""

with open("vgt_converter_v4_1.html", "w", encoding="utf-8") as f:
    f.write(html_v4_1)

print("Saved:", os.path.abspath("vgt_converter_v4_1.html"))
