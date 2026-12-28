# CQN ⇔ VGT Âm Vị Converter (v4.6)

Công cụ chuyển đổi hai chiều giữa **Chữ Quốc Ngữ (CQN)** và **Việt Giản Tự (VGT)** hoạt động trực tiếp trên trình duyệt (single-file HTML, không cần backend hay cài đặt thêm).

---

## Tính năng chính

* **Chuyển đổi hai chiều (`CQN ⇔ VGT`):** Hỗ trợ nút **Đảo chiều** để lấy ngay kết quả hiện tại làm đầu vào cho chiều ngược lại.
* **Bộ lọc giữ nguyên ngoại ngữ & mã nguồn (khôi phục từ v3.1):** Tự động bỏ qua thuật ngữ tiếng Anh/lập trình (`Compose`, `Apple`, `Data`, `node`, `source`, `code`, `boilerplate`, `else`, `reactive`, `type`, `@Composable`, `CamelCase`, từ viết tắt IN HOA, đường dẫn/extension `.xaml`, `.bat`, `cmd.exe`...) và tách sạch dấu câu khỏi token trước khi tô màu.
* **Cảnh báo từ mơ hồ (Highlight vàng):** Đánh dấu các từ có thể trùng dạng hoặc mất thông tin thuận nghịch (ví dụ: `Menu ↔ mận`, vần `ây/ê`, từ đồng dạng Anh–VGT).
* **Hover & Click hồi phục:**
  * **Hover** vào từng từ để xem ánh xạ gốc → đích và trạng thái (`[LOCK]`, `[Từ mơ hồ]`).
  * **Click** vào từ để mở popover **Hồi phục từ gốc / Dịch lại** từng vị trí cụ thể.
* **Tô màu xám dấu thanh điệu:** Giúp đọc nhanh cấu trúc âm tiết VGT (có thể bật/tắt linh hoạt).
* **Đồng bộ cuộn hai chiều:** Cuộn chuột ở khung nhập hoặc khung kết quả sẽ tự động cuộn khung còn lại theo đúng tỉ lệ chiều cao.
* **Dữ liệu mẫu tổng hợp (v1.0 → v4.6):** Một nút bấm nạp toàn bộ các bộ câu kiểm thử từ phiên bản đầu đến bản mới nhất.
* **Debug thu gọn:** Thống kê nhanh số lượng từ *Đã chuyển / Khóa cứng / Giữ nguyên / Mơ hồ* và nhật ký xử lý từng token.

---

## Cách sử dụng

1. Mở trực tiếp file `vgt_converter_v4_6.html` bằng trình duyệt hiện đại (Chrome, Edge, Firefox...).
2. Nhập hoặc dán văn bản vào khung bên trái, hoặc bấm **Nạp tất cả mẫu (v1.0 → v4.6)**.
3. Bật/tắt các tùy chọn hiển thị ở góc trên bên phải:
   * **Tô màu xám dấu thanh**
   * **Từ giữ nguyên** (xanh dương nhạt)
   * **Cảnh báo từ mơ hồ** (vàng)
4. Bấm **Đảo chiều** để kiểm tra chiều ngược lại (`VGT → CQN`), hoặc **Sao chép kết quả** để lấy văn bản thuần.

---

## Bảng quy tắc chuyển đổi cốt lõi

### 1. Nguyên âm đơn & đôi

| CQN | VGT | CQN | VGT |
| :--- | :--- | :--- | :--- |
| `a / ă / â` | `a / ae / e` | `o / ô / ơ` | `o / ou / ea` |
| `e / ê / i / y` | `ee / ei / i / i` | `u / ư` | `u / ii` |
| `iê / ia` | `ie` | `uô / ua` | `uo` |
| `ươ / ưa` | `ia` | `iêu / yêu` | `ieu` |
| `ươu / ươi / uôi` | `iau / iai / uoi` |  |  |

### 2. Phụ âm đầu

| CQN | VGT | CQN | VGT |
| :--- | :--- | :--- | :--- |
| `c / k` | `k` | `ng / ngh` | `w` |
| `ch` | `c` | `nh` | `y` |
| `d` | `z` | `p` | `pp` |
| `đ` | `d` | `ph` | `f` |
| `gi` | `j` | `qu` | `ku` |
| `gh` | `g` | `th` | `q` |
| `kh` | `x` | `tr` | `p` |
| `x` | `ch` |  |  |

### 3. Bán nguyên âm đầu

`oa → ua`, `oă → uae`, `oe → uee`, `uâ → ue`, `uê → uei`, `uơ → uea`, `uy → wi`, `uyê → wie`.

### 4. Thanh điệu & Nhập thanh

* **Âm tiết mở (kết thúc bằng nguyên âm):** Huyền `h`, Sắc `s`, Hỏi `r`, Ngã `x`, Nặng `v`.
* **Âm tiết vang (kết thúc bằng `m, n, ng, nh`):** Huyền `e`, Sắc `a`, Hỏi `i`, Ngã `o`, Nặng `u`.
* **Nhập thanh (kết thúc bằng `c, ch, p, t`):**
  * Dương (sắc): `c`, `k` (`ch`), `p`, `t`.
  * Âm (nặng): `g` (`c`), `j` (`ch`), `b` (`p`), `d` (`t`).

---

## Các quy tắc xử lý đặc biệt & lưu ý (v4.x)

* **Ưu tiên `qu-` khi dịch ngược (`ku-`):**
  * Mặc định chuyển `ku-` về `qu-` (`quý`, `que`, `quê`, `quen`, `quên`, `quản`, `ắc quy`).
  * Chỉ giữ nhánh `cu-` cho `cua` (mở, thanh ngang) và `cuô + âm cuối` (`kuoc → cuốc`, `kuois → cuối`, `kuona → cuốn`).
  * Trường hợp ngoại lệ đặc biệt: **`quốc ↔ kwec`**.
* **Vần `ương` không thanh điệu:** Ở chiều ngược, bộ tách ưu tiên khớp phụ âm vang không dấu (`consPlainMatch`) trước phụ âm tắc (`stopMatch`), tránh cắt nhầm chữ `g` cuối của `ng` (`fiang → phương`, `tiang → tương`, `fiange → phường`, `tiangu → tượng`).
* **Chuyển đổi `i/iê → y/yê` khi khuyết phụ âm đầu:**
  * Nếu có phụ âm cuối (`coda !== ''`): **ưu tiên giữ `i`** (`it → ít`, `in → in`).
  * Nếu là âm tiết mở hoặc vần `iê`: chuyển về `y/yê` (`is → ý`, `ien → yên`, `ieu → yêu`).
* **Vần `ây / ê` và quy tắc `aei → ay`:**
  * Do `ây` và `ê` cùng gộp về `ei` ở VGT, công cụ luôn bật **cảnh báo từ mơ hồ** cho nhóm từ này.
  * Ánh xạ ngược `aei → ay`.
* **Đặt dấu thanh tiếng Việt:**
  * Tổ hợp 3 nguyên âm có âm đệm (`oai`, `oay`): đặt dấu lên nguyên âm giữa (`ngoài`, `ngoại`).
  * Nguyên âm đôi `ui`: đặt dấu lên `u` (`cúi`, `túi`).
* **Khóa cứng nhóm âm khó & cụm mẫu (`VGT_LOCKED_MAP`):** Ưu tiên xử lý trước mọi bộ lọc và phân tách âm tiết cho các từ như `twied → tuyệt`, `twis → túy`, `twih → tùy`, `twiet → tuyết`, `yiing → nhưng`, `qeer → thẻ`, `qeet → thét`, `reai → rơi`, `qanga → tháng`, `waih → ngày`, `peaih → trời`, `pee → tre`, `kuani → quản`, `aec → ắc`, `chung → xung`, `koung naeng → công năng`, `menu → mận` (có cảnh báo mơ hồ để click hồi phục về `Menu`).

---

## Lịch sử phiên bản

* **v4.6:** Bổ sung quy tắc ưu tiên `i` khi theo sau có phụ âm cuối ở chiều ngược (`it → ít`, `in → in`); gỡ khóa cứng `'i': 'y'`; cập nhật mẫu kiểm thử.
* **v4.5:** Thêm luật `i/iê → y/yê` cho âm tiết khuyết phụ âm đầu (`ien → yên`, `ieu → yêu`, `i → y`) và đồng bộ cuộn chuột hai chiều theo tỉ lệ chiều cao.
* **v4.4:** Thống nhất ưu tiên `qu-` khi dịch ngược từ `ku-`, tách riêng `VGT_LOCKED_MAP` có đếm `[LOCK]` trong Debug, sửa đặt dấu `ui`, gọn lại mô tả tiêu đề trang.
* **v4.3:** Cảnh báo mơ hồ vần `ây/ê`, thêm quy tắc `aei → ay`, khóa cứng cặp `quốc ↔ kwec` và nhóm `twied/twis/yiing/qeer/twih`.
* **v4.2:** Sửa đặt dấu `oai` (`ngoài`, `ngoại`), sửa thứ tự ưu tiên `consPlainMatch` cho vần `ương` không thanh, đưa `Menu` về `mận` kèm cảnh báo mơ hồ, gộp toàn bộ mẫu kiểm thử.
* **v4.1:** Khôi phục đầy đủ `ENGLISH_STRICT_SET` và bộ lọc cấu trúc âm tiết từ v3.1 bị lược bỏ ở v4.0.