// W4GZ — Bạn giỏi tiếng Việt đến đâu?
// Sửa câu hỏi, lựa chọn, giải thích và các mức kết quả ngay trong file này.
// "answer" là chỉ số (bắt đầu từ 0) của lựa chọn đúng trong "options".
// Nguồn chuẩn: Từ điển tiếng Việt (Hoàng Phê chủ biên, Viện Ngôn ngữ học).

const QUIZ = {
  title: "Bạn giỏi tiếng Việt đến đâu?",
  subtitle: "20 câu về chính tả, từ Hán Việt và nghĩa của từ — dựa trên Từ điển tiếng Việt (Hoàng Phê chủ biên).",
  shuffleOptions: true,

  questions: [
    // ---------- Phần 1: Chính tả ----------
    { part: "Chính tả", prompt: "Cách viết nào đúng?", options: ["sáp nhập", "sát nhập", "xáp nhập"], answer: 0,
      explain: "“Sáp nhập” (插入) là gộp vào làm một. “Sát” nghĩa là gần kề hoặc giết, không hợp nghĩa." },
    { part: "Chính tả", prompt: "Cách viết nào đúng?", options: ["xảy ra", "sảy ra", "sẩy ra"], answer: 0,
      explain: "“Xảy ra” là sự việc bất ngờ diễn ra. “Sảy” là từ khác: sảy thóc, sảy chân, sơ sảy." },
    { part: "Chính tả", prompt: "Cách viết nào đúng?", options: ["sát sao", "sát xao", "xát sao"], answer: 0,
      explain: "“Sát sao” là theo dõi gần gũi, chặt chẽ. Cả hai tiếng đều viết bằng “s”." },
    { part: "Chính tả", prompt: "Cách viết nào đúng?", options: ["cọ xát", "cọ sát", "cọ xác"], answer: 0,
      explain: "“Cọ xát” là chà vào nhau (như ma sát). “Xát” viết bằng “x”: xát muối, cọ xát." },
    { part: "Chính tả", prompt: "Cách viết nào đúng?", options: ["chín muồi", "chín mùi", "chính muồi"], answer: 0,
      explain: "“Chín muồi” là chín hẳn, đến độ thích hợp nhất. “Mùi” là hương vị, không liên quan." },
    { part: "Chính tả", prompt: "Cách viết nào đúng?", options: ["chỉn chu", "chỉnh chu", "chỉnh tru"], answer: 0,
      explain: "Từ điển ghi “chỉn chu” (cẩn thận, chu đáo). “Chỉnh chu” là lỗi do liên tưởng tới “chỉnh sửa”." },
    { part: "Chính tả", prompt: "Cách viết nào đúng?", options: ["trau dồi", "trau giồi", "trao dồi"], answer: 0,
      explain: "“Trau dồi” là rèn luyện cho tốt hơn: trau dồi kiến thức, trau dồi vốn từ." },
    { part: "Chính tả", prompt: "Cách viết nào đúng?", options: ["chia sẻ", "chia xẻ", "chia sẽ"], answer: 0,
      explain: "“Chia sẻ” — “sẻ” dấu hỏi, âm đầu “s”. “Xẻ” là bổ dọc (xẻ gỗ)." },
    { part: "Chính tả", prompt: "Cách viết nào đúng?", options: ["trân trọng", "chân trọng", "trân chọng"], answer: 0,
      explain: "“Trân” (珍) là quý. “Trân trọng” là quý trọng, coi trọng." },
    { part: "Chính tả", prompt: "Cách viết nào đúng?", options: ["bắt chước", "bắt trước", "bắt chiếc"], answer: 0,
      explain: "“Bắt chước” là làm theo người khác. Không liên quan tới “trước/sau”." },
    { part: "Chính tả", prompt: "Cách viết nào đúng?", options: ["lãng mạn", "lãng mạng", "lảng mạn"], answer: 0,
      explain: "“Lãng mạn” (浪漫) kết thúc bằng “n”. “Mạng” (mạng sống, mạng lưới) là từ khác." },
    { part: "Chính tả", prompt: "Người đọc sách báo gọi là gì?", options: ["độc giả", "đọc giả", "độc dả"], answer: 0,
      explain: "“Độc” (讀) trong Hán Việt nghĩa là đọc; “giả” (者) là người. Nên viết “độc giả”." },

    // ---------- Phần 2: Từ Hán Việt dễ nhầm ----------
    { part: "Từ Hán Việt", prompt: "“Tương lai ___” — cách viết nào đúng?", options: ["xán lạn", "sáng lạn", "sán lạn"], answer: 0,
      explain: "“Xán lạn” (燦爛) là rực rỡ. “Sáng lạn” không có trong từ điển, do liên tưởng tới “sáng”." },
    { part: "Từ Hán Việt", prompt: "Từ nào nghĩa là “tóm lại, nói chung”?", options: ["tựu trung", "tựu chung", "tựu chúng"], answer: 0,
      explain: "“Tựu trung” (就中): “trung” là ở trong. “Tựu chung” là viết sai vì nhầm với “chung”." },
    { part: "Từ Hán Việt", prompt: "Cách viết nào đúng?", options: ["vô hình trung", "vô hình chung", "vô hình chúng"], answer: 0,
      explain: "“Vô hình trung” (無形中) là không thấy rõ mà vẫn thành ra như thế. “Trung” = ở trong." },
    { part: "Từ Hán Việt", prompt: "Thành ngữ “lấy hòa khí làm quý” viết thế nào?", options: ["dĩ hòa vi quý", "dĩ hòa di quý", "dĩ hòa vì quý"], answer: 0,
      explain: "“Dĩ hòa vi quý” (以和為貴): dĩ = lấy, vi = làm. “Di” là cách nghe nhầm." },

    // ---------- Phần 3: Nghĩa của từ ----------
    { part: "Nghĩa của từ", prompt: "“Yếu điểm” nghĩa là gì?", options: ["Điểm quan trọng", "Điểm yếu, chỗ kém", "Điểm số thấp"], answer: 0,
      explain: "“Yếu” ở đây là 要 (quan trọng). Muốn nói chỗ kém thì dùng “điểm yếu”." },
    { part: "Nghĩa của từ", prompt: "Thái độ thờ ơ, đứng ngoài cuộc là:", options: ["bàng quan", "bàng quang", "bàn quan"], answer: 0,
      explain: "“Bàng quan” (傍觀) là đứng bên mà nhìn. “Bàng quang” là cơ quan chứa nước tiểu." },
    { part: "Nghĩa của từ", prompt: "“Đội tuyển đã ___ chiến thắng.”", options: ["giành", "dành", "rành"], answer: 0,
      explain: "“Giành” là tranh lấy về mình (giành giải). “Dành” là để riêng ra (dành tiền, dành thời gian)." },
    { part: "Nghĩa của từ", prompt: "Từ nào nghĩa là “cổ động, ủng hộ (một tư tưởng)”?", options: ["cổ xúy", "cổ súy", "cỗ xúy"], answer: 0,
      explain: "Từ điển ghi “cổ xúy” (鼓吹): vốn là đánh trống thổi kèn, nghĩa bóng là cổ động." },
  ],

  // Các mức kết quả theo số câu đúng (min..max, tính cả hai đầu).
  results: [
    { min: 0,  max: 7,  title: "Tập sự chữ nghĩa", text: "Tiếng Việt còn nhiều bất ngờ dành cho bạn. Đọc lại phần giải thích — lần sau bạn sẽ viết chắc tay hơn." },
    { min: 8,  max: 14, title: "Người giữ chữ", text: "Bạn nắm khá vững, chỉ vấp vài cặp từ “bẫy”. Đó cũng là những cặp làm khó cả người viết lâu năm." },
    { min: 15, max: 19, title: "Thợ chữ lành nghề", text: "Rất ít từ qua mặt được bạn. Viết tiếp đi — tiếng Việt đang ở trong tay tốt." },
    { min: 20, max: 20, title: "Từ điển sống", text: "Tuyệt đối! Bạn chính là người mà cả nhóm hỏi mỗi khi phân vân “s hay x”." },
  ],
};
