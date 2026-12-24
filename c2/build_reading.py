#!/usr/bin/env python3
"""Sinh lại phần câu hỏi Đọc (52 câu) trong questions.js. Phần Nghe giữ nguyên."""
import json, sys

Q = []
def q(sec, ability, prompt, options, explain, raw_prompt=None):
    Q.append(dict(sec=sec, ability=ability, prompt=prompt, raw=raw_prompt, options=options, explain=explain))

# ---------------- ĐỌC A ----------------
A = "docA"
q(A, "Đọc lấy ý chính", "Nhan đề nào phù hợp nhất với toàn bài?",
  ["Gốc rễ của văn chương và cái khó của nghề văn", "Ba loại văn chương: tả cảnh, tự sự và tự tình", "Văn chương khác với lời nói thường ở chỗ nào", "Người viết văn cũng như một người họa công"],
  "Bài bàn văn chương từ đâu mà có (đoạn 1–11) rồi vì sao cần tài, học và là “khoa tối cao” (đoạn 12–16). Ba nhan đề còn lại chỉ ứng với một phần của bài.")
q(A, "Đọc tìm thông tin", "Điều nào KHÔNG được nêu ở đoạn (2) như một “mầm văn chương”?",
  ["Lời quan lại đọc chiếu chỉ giữa sân đình", "Cha mẹ giảng giải điều hơn lẽ thiệt cho con", "Người đàn bà lỡ bước thở dài than vắn", "Tiếng cười, tiếng khóc của đứa trẻ thơ"],
  "Đoạn (2) kể: cha mẹ dạy con, hai người tự tình biệt ly, người đàn bà lỡ bước, đứa mục đồng, tiếng cười tiếng khóc trẻ thơ. Không có chuyện đọc chiếu chỉ.")
q(A, "Đọc hiểu chi tiết", "Theo đoạn (13), đòi hỏi nào chỉ văn chương mới cần, còn lời nói thường thì không?",
  ["Ý tứ đầu đuôi phải quán xuyến với nhau", "Nói sao cho người ta hiểu được ý mình", "Nói sao cho xuôi lời, không vấp váp gì", "Gặp chuyện gì thì nói ngay chuyện ấy"],
  "Lời nói thường chỉ cần “xuôi nhời, cho người ta hiểu được ý mình”; “gặp đâu nói đấy” là đặc điểm của lời nói thường. Văn chương còn phải có ý nhị, văn hoa, óng chuốt, ý tứ quán xuyến.")
q(A, "Suy luận", "Dựa vào đoạn (5) và (12), một người đủ tính tình, tư tưởng, ngôn ngữ nhưng KHÔNG có tài thì sao?",
  ["Có sẵn mầm văn chương nhưng không tả ra được", "Viết ra được, nhưng văn chương sẽ không được hay", "Thiếu hẳn căn nguyên của văn chương", "Chẳng khác gì loài súc vật không có lời"],
  "Đoạn (12): “phi có tài cũng không tả ra được”. Trường hợp “viết được nhưng không hay” là của người có tài mà không học. Người ấy vẫn đủ ba căn nguyên nên không giống súc vật.")
q(A, "Nhận diện ý chính", "Câu nào tóm tắt đúng nhất toàn bộ lập luận?",
  ["Văn sinh từ tình, ý, lời gặp ngoại cảnh; trời phú nhưng cần tài, học", "Văn sinh từ tình, ý, lời nên ai ai cũng có thể viết được văn thật hay", "Văn chỉ có ba loại, nắm được ba loại ấy là thành người viết", "Văn cần có tài là chính, còn tình và ý thì không quan trọng mấy"],
  "Chỉ phương án này giữ đủ hai vế của bài: nguồn gốc (căn nguyên + quan cảm bề ngoài) và điều kiện để văn hay (tài + học).")
q(A, "Nhận diện mục đích", "Vì sao tác giả đặt đoạn (2) (các ví dụ đời thường) trước đoạn (3) (phần lý giải)?",
  ["Đi từ chuyện đời thường cụ thể rồi mới khái quát thành lý", "Nêu định nghĩa trước rồi mới minh họa bằng những ví dụ cụ thể", "Bác bỏ quan niệm cũ cho rằng văn chương là thứ xa vời", "Phân loại văn chương trước khi bàn về nguồn gốc của nó"],
  "Đoạn (2) toàn ví dụ cụ thể; đoạn (3) mới khái quát: có tính tình, tư tưởng, ngôn ngữ thì “tự nhiên phải có văn chương”. Đây là lối quy nạp, đi từ cụ thể đến chung.")
q(A, "Nhận diện thái độ", "Tác giả NGẦM phản đối quan niệm nào?",
  ["Văn chương ai muốn cũng làm hay được, chẳng cần học", "Văn chương có gốc rễ sâu xa từ những chuyện đời thường", "Văn chương khác hẳn với lời nói thường ngày", "Văn chương cần có ngôn ngữ văn tự mới thành"],
  "Đoạn (12) và (16) cho thấy văn hay cần tài và học, “tài văn-chương là tài hiếm có”. Ba quan niệm còn lại đều là điều tác giả đồng tình.")
q(A, "Hiểu từ trong ngữ cảnh", "“Quán xuyến” trong “ý tứ đầu đuôi phải quán xuyến với nhau” (đoạn 13) nghĩa là gì?",
  ["Liền mạch, xuyên suốt từ đầu đến cuối", "Trông nom, lo liệu mọi việc trong nhà", "Hiểu biết tường tận mọi chuyện", "Kiểm soát chặt chẽ từng chi tiết nhỏ"],
  "“Quán” (貫) là xâu suốt, “xuyến” là xuyên qua: ý trước ý sau nối liền. Nghĩa “trông nom việc nhà” là nghĩa thông dụng ngày nay, không hợp ngữ cảnh.")
q(A, "Hiểu diễn đạt tương đương", "“Tính-tình người ta cảm xúc với ngoại vật” (đoạn 3) nghĩa là gì?",
  ["Tình cảm con người được khơi lên khi gặp sự vật bên ngoài", "Con người dễ nảy sinh tình cảm với đồ vật quanh mình", "Tính tình mỗi người do hoàn cảnh bên ngoài quyết định", "Con người dễ xúc động trước đồ vật hơn là trước con người"],
  "“Ngoại vật” là mọi sự vật, cảnh việc bên ngoài, không riêng đồ vật. Câu văn nói về sự gợi cảm, không nói ngoại vật quyết định tính tình.")
q(A, "Nhận diện quan hệ logic", "“Căn nguyên” (đoạn 6) và “quan cảm bề ngoài” (đoạn 7) quan hệ với nhau thế nào?",
  ["Căn nguyên có sẵn; quan cảm tác động để văn thành hình", "Quan cảm là gốc sâu xa, còn căn nguyên chỉ là biểu hiện", "Đó là hai cách gọi khác nhau cho cùng một thứ", "Hai thứ đối lập, có cái này thì không có cái kia"],
  "Đoạn (6): “Có ba cái căn-nguyên ấy, rồi những sự quan-cảm ở bề ngoài đưa đến mới thành ra văn-chương.” Căn nguyên là điều kiện bên trong, quan cảm là chất xúc tác bên ngoài.")
q(A, "Hiểu cấu trúc văn bản", "Bài viết đi theo trình tự nào?",
  ["Định nghĩa, ví dụ, căn nguyên, ngoại cảm, tài học, so sánh, kết luận", "Ví dụ, định nghĩa, so sánh, căn nguyên, kết luận, rồi mới đến tài học", "Kết luận trước, sau đó lần lượt chứng minh bằng các ví dụ đời thường", "Phân loại văn chương trước, rồi mới định nghĩa và đi đến kết luận"],
  "Đoạn (1) định nghĩa; (2) ví dụ; (3)–(6) căn nguyên; (7)–(11) quan cảm bề ngoài và phân loại; (12)–(13) tài, học và khác lời nói thường; (14)–(15) so sánh; (16) kết luận.")
q(A, "Xác định đối tượng quy chiếu", "“Cái phú-bẩm ấy” (đoạn 12) chỉ điều gì?",
  ["Khả năng tự nhiên có văn chương vì có tình, ý, lời", "Cái tài riêng mà chỉ một số rất ít người may mắn có được", "Công học hành, rèn luyện qua nhiều năm tháng", "Cảnh ngộ sướng khổ riêng của mỗi con người"],
  "Câu trước nói văn chương là “lẽ tự nhiên phải có của trời phú-bẩm cho người ta”, tức ai có tính tình, tư tưởng, ngôn ngữ đều có. Tài và học được nêu ngay sau như hai điều kiện khác.")
q(A, "Phân biệt dữ kiện và quan điểm", "Trong đoạn (2), phần nào là QUAN SÁT chứ không phải NHẬN ĐỊNH của tác giả?",
  ["“Đứa mục đồng… nghêu ngao giữa đồng”", "“đó toàn là cái mầm của văn-chương cả”", "“cũng là cái gốc của văn-chương”", "“Nói cho cùng thì… cũng là cái gốc”"],
  "Cảnh đứa mục đồng hát giữa đồng là điều ai cũng thấy được. Việc gọi đó là “mầm” hay “gốc” văn chương là cách tác giả diễn giải.")
q(A, "Tổng hợp thông tin", "Theo toàn bài, cần đủ những gì để có một áng văn chương hay?",
  ["Tình, ý, lời, ngoại cảm, cùng với tài và học", "Chỉ cần ba căn nguyên tình, ý, lời là đủ", "Căn nguyên và tài, không cần đến công học", "Tài và học là đủ, không cần đến cảm xúc thật"],
  "Gộp đoạn (6) (ba căn nguyên + quan cảm bên ngoài) với đoạn (12) (phi tài không tả được, phi học không hay được).")

# ---------------- ĐỌC B ----------------
B = "docB"
q(B, "Độ rộng vốn từ", "“Lối nói ___, chẳng có căn cứ gì của hắn đã khiến dư luận hoang mang.”",
  ["hàm hồ", "mơ hồ", "hàm súc", "hàm ơn"],
  "Hàm hồ: nói năng thiếu căn cứ, bừa bãi. “Mơ hồ” chỉ là không rõ ràng; “hàm súc” là ngắn mà nhiều ý; “hàm ơn” là mang ơn.")
q(B, "Độ sâu vốn từ", "Câu nào có “chạy” mang nghĩa “trốn tránh, bỏ cuộc để khỏi chịu thiệt”?",
  ["Thấy thua to, hắn chạy làng, chẳng trả tiền ai.", "Anh ấy chạy ngược chạy xuôi lo giấy tờ cho mẹ già.", "Chiếc đồng hồ cũ ấy chạy chậm mất năm phút.", "Mạch văn của chương này chạy rất mượt mà."],
  "“Chạy làng”: bỏ cuộc giữa chừng, trốn trách nhiệm khi thấy bất lợi. Các câu còn lại là xoay xở, (máy) hoạt động, (mạch văn) trôi chảy.")
q(B, "Từ đồng nghĩa", "Từ nào gần nghĩa “bền bỉ” nhất nhưng thiên về SỨC CHỊU ĐỰNG CỦA THỂ CHẤT?",
  ["dẻo dai", "kiên trì", "nhẫn nại", "bền chí"],
  "“Dẻo dai” nói sức lực, thể chất chịu được lâu. “Kiên trì”, “bền chí” nghiêng về ý chí; “nhẫn nại” nghiêng về tính nết chịu đựng.")
q(B, "Từ trái nghĩa", "Từ nào trái nghĩa với “vị tha”, xét về động cơ hành động?",
  ["vị kỷ", "hẹp hòi", "bạc bẽo", "hà khắc"],
  "Vị tha (vì người khác) ↔ vị kỷ (vì mình). “Hẹp hòi”, “bạc bẽo”, “hà khắc” lần lượt trái nghĩa với độ lượng, ân nghĩa, khoan dung.")
q(B, "Từ gần nghĩa", "Câu nào dùng “yếu điểm” theo nghĩa gốc Hán Việt “điểm hệ trọng”?",
  ["Cửa ải này là yếu điểm quân sự, mất nó là mất cả vùng.", "Thiếu kinh nghiệm là yếu điểm lớn của các ứng viên trẻ tuổi.", "Hàng thủ chậm chạp là yếu điểm chí mạng của cả đội.", "Anh ấy biết rất rõ những yếu điểm của đối thủ."],
  "“Yếu” (要) là trọng yếu. Ba câu còn lại dùng theo nghĩa “điểm yếu”, cách dùng phổ biến nhưng lệch nghĩa gốc.")
q(B, "Từ đồng âm", "Câu nào KHÔNG chứa từ đồng âm?",
  ["Mặt trăng tròn như mặt người.", "Con kiến bò lên đĩa thịt bò của mẹ.", "Ruồi đậu mâm xôi đậu.", "Bác bác trứng, tôi tôi vôi."],
  "“Mặt trăng – mặt người” là một từ nhiều nghĩa. Các câu còn lại có cặp đồng âm: bò (bò đi/con bò), đậu (đáp xuống/hạt đậu), bác (người bác/bác trứng), tôi (ngôi thứ nhất/tôi vôi).")
q(B, "Từ đa nghĩa", "“Chân” trong cụm nào là từ đồng âm khác gốc, không phải nghĩa chuyển của “chân” (bộ phận cơ thể)?",
  ["chân lý", "chân núi", "chân tường", "có chân trong đội tuyển"],
  "“Chân” trong “chân lý” là yếu tố Hán Việt 真 (thật). Chân núi, chân tường (phần dưới), có chân (một vị trí) đều là nghĩa chuyển.")
q(B, "Nghĩa đen và nghĩa bóng", "Một nhà nghiên cứu trẻ viết: “Công trình này chỉ là đứng trên vai người khổng lồ.” Câu này chủ yếu nhằm điều gì?",
  ["Ghi nhận nền tảng người đi trước và khiêm tốn về mình", "Tự nhận rằng mình đã vượt xa thế hệ đi trước", "Phê phán thế hệ trước là cồng kềnh và chậm chạp", "Ám chỉ rằng công trình do thầy hướng dẫn làm hộ phần lớn"],
  "Thành ngữ (gắn với Newton) nghĩa bóng: thành quả của mình dựa trên nền móng người trước; chữ “chỉ là” thêm sắc thái khiêm tốn.")
q(B, "Sắc thái biểu cảm", "Câu nào nói về cái chết với sắc thái coi khinh, hả hê?",
  ["Tên bạo chúa cuối cùng cũng đi đời nhà ma.", "Ông cụ đã yên nghỉ sau một đời vất vả nuôi con.", "Bà đã khuất núi từ mấy chục năm trước.", "Anh ấy đã hy sinh nơi biên giới."],
  "“Đi đời nhà ma” là khẩu ngữ, mang ý coi thường. “Yên nghỉ”, “khuất núi” là nói giảm, trang trọng; “hy sinh” mang ý tôn vinh.")
q(B, "Sắc thái trang trọng", "Mời một vị khách lớn tuổi, cách nào lịch sự và đúng mực nhất?",
  ["“Kính mời bác dùng bữa cùng gia đình cháu.”", "“Mời bác chén với nhà cháu một bữa cho vui.”", "“Mời bác thụ hưởng bữa cơm của gia đình cháu.”", "“Bác ăn cùng nhà cháu luôn nhé, đói rồi.”"],
  "“Dùng bữa” trang trọng, đúng mực. “Chén” là khẩu ngữ suồng sã; “thụ hưởng” sai phong cách (từ hành chính); câu cuối quá tùy tiện.")
q(B, "Khả năng kết hợp từ", "Cụm nào kết hợp từ KHÔNG chuẩn?",
  ["đặt ra quyết định", "đưa ra quyết định", "đặt ra vấn đề", "bật đèn xanh"],
  "“Quyết định” đi với “đưa ra”; “đặt ra” đi với “vấn đề, câu hỏi, yêu cầu”.")
q(B, "Thành ngữ", "Mỗi lần nghe ai góp ý, cô lại sửa kịch bản theo người đó; hai năm rồi kịch bản vẫn chưa xong. Thành ngữ nào đúng nhất?",
  ["Đẽo cày giữa đường", "Đầu voi đuôi chuột", "Được voi đòi tiên", "Nước chảy đá mòn"],
  "“Đẽo cày giữa đường”: không có chủ kiến, ai bảo gì cũng nghe nên chẳng làm xong việc. “Đầu voi đuôi chuột” là khởi đầu lớn mà kết thúc nhỏ.")
q(B, "Từ chuyên ngành", "So với khái niệm “sinh viên”, khái niệm “sinh viên ngành Ngôn ngữ học” thì thế nào?",
  ["Nội hàm rộng hơn, ngoại diên hẹp hơn", "Nội hàm hẹp hơn, ngoại diên rộng hơn", "Cả nội hàm lẫn ngoại diên đều rộng hơn", "Cả nội hàm lẫn ngoại diên đều hẹp hơn"],
  "Thêm thuộc tính “ngành Ngôn ngữ học” làm nội hàm (tập thuộc tính) tăng, nên ngoại diên (tập đối tượng) thu hẹp. Nội hàm và ngoại diên tỉ lệ nghịch.")
q(B, "Từ cổ", "Trong bài đọc, “nhời” và “nhớn” là gì?",
  ["Cách viết cũ của “lời” và “lớn”", "Từ địa phương của vùng Nam Bộ", "Lỗi chính tả do tác giả viết vội", "Hai từ Hán Việt cổ ít người dùng"],
  "Đầu thế kỷ 20, nhiều văn bản miền Bắc ghi “nhời”, “nhớn” cho “lời”, “lớn”. Đó là dạng cũ, không phải lỗi hay từ Nam Bộ.")
q(B, "Từ địa phương", "Ở Nam Bộ, “trái thơm”, “bắp”, “mè” lần lượt là gì?",
  ["dứa – ngô – vừng", "dứa – khoai – lạc", "ổi – ngô – vừng", "dứa – ngô – lạc"],
  "Trái thơm = quả dứa, bắp = ngô, mè = vừng. (Lạc ở Nam Bộ gọi là đậu phộng.)")

# ---------------- ĐỌC C ----------------
C = "docC"
q(C, "Cấu trúc câu", "Câu nào là câu ghép?",
  ["Anh ấy không đến nên tôi về sớm.", "Tôi biết anh ấy sẽ không đến.", "Việc anh ấy không đến khiến tôi buồn.", "Người mà anh ấy hẹn đã không đến."],
  "Câu đầu có hai cụm chủ – vị ngang hàng nối bằng “nên”. Ba câu còn lại là câu đơn có cụm chủ – vị làm thành phần (bổ ngữ, chủ ngữ, định ngữ).")
q(C, "Trật tự từ", "Câu nào ngụ ý “tôi đã ăn món khác, riêng cơm thì chưa”?",
  ["Cơm thì tôi chưa ăn.", "Tôi chưa ăn cơm.", "Tôi vẫn chưa ăn cơm.", "Tôi chưa ăn cơm đâu."],
  "Đưa “cơm” lên đầu làm đề ngữ, kèm “thì”, tạo nghĩa đối chiếu: riêng cơm thì chưa, ngầm hiểu món khác đã ăn.")
q(C, "Hư từ", "Câu nào có “mà” biểu thị sự trái ngược bất ngờ?",
  ["Học suốt đêm mà vẫn trượt.", "Đây là cuốn sách mà tôi thích nhất.", "Cố mà học cho giỏi vào.", "Đã bảo rồi mà!"],
  "“Mà” ở câu đầu nối hai vế trái ngược với dự đoán. Các câu còn lại: “mà” nối định ngữ, “mà” thúc giục, “mà” tình thái nhấn mạnh.")
q(C, "Quan hệ từ", "“___ anh ấy giỏi, ___ còn rất khiêm tốn.”",
  ["Không những… mà", "Tuy rằng… nhưng mà", "Vì… nên", "Nếu… thì"],
  "Chữ “còn” ở vế sau đòi cặp tăng tiến “không những… mà còn”.")
q(C, "Phủ định", "“Chẳng ai là không từng một lần thất bại.” nghĩa là gì?",
  ["Ai cũng từng thất bại ít nhất một lần", "Không có ai từng thất bại cả", "Chỉ một vài người hiếm hoi từng thất bại", "Thất bại là chuyện hiếm khi xảy ra"],
  "Hai lần phủ định (“chẳng ai… không”) thành khẳng định toàn bộ: ai cũng vậy.")
q(C, "Phạm vi nghĩa", "“Đến cả anh ấy cũng không giải được bài này.” ngụ ý điều gì?",
  ["Anh ấy vốn được xem là giỏi, nên bài rất khó", "Anh ấy vốn là người học kém nhất trong cả lớp", "Bài này thật ra rất dễ", "Chỉ riêng anh ấy là không giải được bài này"],
  "“Đến cả… cũng” đặt người ấy ở mức cao nhất của kỳ vọng. Người giỏi nhất còn không giải được thì bài rất khó.")
q(C, "Tỉnh lược", "Trong “Người bảo đi, người ở, chẳng ai chịu ai”, phần nào bị lược?",
  ["Động từ “bảo” ở vế thứ hai", "Chủ ngữ ở vế thứ ba", "Quan hệ từ “thì” ở vế đầu", "Không có thành phần nào bị lược"],
  "Đầy đủ là “người bảo đi, người (bảo) ở”. Không có “bảo” thì vế hai thành “người ở”, nghĩa khác hẳn.")
q(C, "Tính mơ hồ", "Câu nào có thể hiểu theo hai cách?",
  ["Tôi đã gặp vợ của người bạn mà tôi quý nhất.", "Tôi đã gặp lại người bạn thân nhất của mình hôm qua.", "Vợ anh ấy là người tôi quý nhất.", "Tôi quý nhất người bạn ấy."],
  "“Mà tôi quý nhất” có thể bổ nghĩa cho “vợ” hoặc cho “người bạn”.")
q(C, "Liên kết câu", "“Nam học rất giỏi. Tuy vậy, cậu ít khi khoe khoang.” Câu sau liên kết với câu trước bằng phép nào?",
  ["Phép nối và phép thế", "Chỉ có phép lặp", "Phép lặp và phép nối", "Chỉ có phép liên tưởng"],
  "“Tuy vậy” là phép nối; “cậu” thay cho “Nam” là phép thế. Không có từ nào được lặp lại.")
q(C, "Dấu câu", "Câu nào cho biết người vừa đến chính là Lan?",
  ["Lan, bạn tôi, đến rồi.", "Lan, bạn tôi đến rồi.", "Lan ơi, bạn tôi đến rồi.", "Lan à, bạn tôi đến rồi đấy."],
  "Cặp dấu phẩy biến “bạn tôi” thành phần chú thích cho Lan. Ở ba câu kia, “Lan” là lời gọi, còn người đến là “bạn tôi”.")

# ---------------- ĐỌC D ----------------
D = "docD"
q(D, "Complete the Words", "Điền chữ còn thiếu (Phan Kế Bính, Việt Nam phong tục): “Ăn trầu có mùi thơm, trừ được mùi xú u__ trong mồm.”",
  ["uế", "uể", "huế", "uệ"],
  "“Xú uế” (臭穢): mùi hôi thối, dơ bẩn. Dấu sắc, không có phụ âm đầu.")
q(D, "Read in Daily Life", None,
  ["Đã nhận trầu của nhau thì khó nói lời nặng nề", "Ăn trầu nhiều sẽ khiến người ta khó nói", "Trầu là vị thuốc chữa chứng câm thời xưa", "Người buôn bán không được ăn trầu trong lúc mặc cả"],
  "Câu đứng ngay sau ý “đã ăn miếng trầu của nhau rồi, thì phải nể nhau”: miếng trầu như liều thuốc khiến người ta “câm”, không nỡ nói nặng.",
  raw_prompt='TEXT_TRAU + "\\n\\nCâu “miếng trầu là đầu thuốc câm” nghĩa là gì?"')
q(D, "Read an Academic Passage", None,
  ["Dần dần: bỏ điều quá tệ trước, giữ cái hay là quốc túy", "Bỏ ngay mọi tục cũ để theo trọn văn minh mới từ bên ngoài", "Giữ nguyên tục cũ vì tổ tiên không hề vụng dại", "Chỉ giữ những tục nào có từ đời thượng cổ"],
  "Tác giả viết: “Muốn đổi thì phải lựa dần dần, trước hết phải xét điều gì quá tệ mà bỏ bớt đi… Còn tục gì hay mà là quốc-túy của ta thì cứ giữ lấy.”",
  raw_prompt='TEXT_TUA + "\\n\\nTheo tác giả, nên đổi tục cũ như thế nào?"')

# ---------------- ĐỌC E ----------------
E = "docE"
q(E, "Hàm ý hội thoại", "Khách ngồi đã lâu, chủ nhà liếc đồng hồ: “Ôi, đã mười giờ rồi cơ à!” Ý chủ nhà là gì?",
  ["Khéo báo đã muộn, mong khách ra về", "Ngạc nhiên vì vui quá nên thời gian trôi nhanh", "Hỏi khách xem bây giờ là mấy giờ", "Mời khách ở lại ngủ qua đêm cho tiện"],
  "Cử chỉ liếc đồng hồ cùng chữ “cơ à” cho thấy đây là lời nhắc giờ khéo léo, không phải câu hỏi giờ thật.")
q(E, "Tiền giả định", "“Đến tận bây giờ, chị ấy vẫn chưa tha thứ cho anh.” ngầm cho biết điều gì?",
  ["Trước đó anh đã làm chị phật lòng", "Chị ấy chưa bao giờ giận anh cả", "Chị ấy sắp sửa tha thứ cho anh rồi", "Anh ấy chưa hề nói lời xin lỗi chị"],
  "Muốn “tha thứ” thì phải có lỗi trước đó. Việc anh đã xin lỗi hay chưa thì câu không cho biết.")
q(E, "Nói giảm nói tránh", "“Công ty sẽ tái cấu trúc nhân sự trong quý tới.” Thực chất là gì?",
  ["Cắt giảm nhân viên", "Tuyển thêm nhân viên mới", "Đào tạo lại toàn bộ nhân viên", "Tăng lương cho nhân viên"],
  "“Tái cấu trúc nhân sự” là cách nói giảm thường gặp cho việc cho nghỉ việc, cắt giảm người.")
q(E, "Mỉa mai", "Đồng nghiệp lần thứ năm hứa “mai em gửi”, chị trưởng phòng đáp: “Ừ, chị tin em mà.” Ý chị là gì?",
  ["Mỉa mai, ngầm cho thấy không còn tin", "Thật lòng tin tưởng đồng nghiệp", "Động viên đồng nghiệp cố gắng hơn nữa", "Không quan tâm đến chuyện gửi bài"],
  "Bối cảnh “lần thứ năm” làm câu “chị tin em mà” mang nghĩa ngược lại.")
q(E, "Lịch sự", "Một người lớn tuổi chen lên trước bạn khi xếp hàng. Cách nhắc nào vừa lịch sự vừa rõ ràng?",
  ["“Dạ, hình như bác chưa thấy, hàng mình xếp từ phía sau ạ.”", "“Bác ơi, chen hàng như thế là không được đâu ạ, bác ra sau đi!”", "“Người lớn tuổi rồi mà cũng chen hàng à bác?”", "Im lặng, để người đó chen cho êm chuyện"],
  "Câu đầu giữ thể diện cho người kia (“hình như bác chưa thấy”) mà vẫn nói rõ yêu cầu. Câu thứ hai rõ nhưng gay gắt; câu thứ ba mỉa mai; im lặng thì không nhắc gì.")
q(E, "Xưng hô", "Giữa cuộc cãi vã, người chồng đổi từ “anh – em” sang “tôi – cô”. Điều đó cho thấy gì?",
  ["Quan hệ đang trở nên xa cách, căng thẳng", "Hai người đang trở nên thân mật hơn", "Người chồng muốn tỏ ra tôn trọng vợ mình hơn", "Cách xưng hô ấy không mang ý nghĩa gì"],
  "Trong tiếng Việt, chuyển sang “tôi – cô” giữa vợ chồng là dấu hiệu tạo khoảng cách, thường đi kèm giận dữ.")
q(E, "Hành động ngôn từ", "“Tôi mà biết ai làm thì người đó đừng có trách.” Đây là hành động gì?",
  ["Đe dọa, cảnh báo", "Hứa sẽ thưởng cho người làm", "Hỏi xem ai là người đã làm", "Xin lỗi trước vì sắp trách ai"],
  "Cấu trúc “mà biết… thì… đừng có trách” báo trước hậu quả xấu, đó là lời đe dọa.")
q(E, "Tiểu từ tình thái", "Trong “Anh đi họp chứ?”, chữ “chứ” cho thấy người hỏi thế nào?",
  ["Đã nghĩ là anh sẽ đi, chỉ hỏi để xác nhận", "Hoàn toàn không biết anh có đi họp hay không", "Ngạc nhiên vì không ngờ anh lại đi họp", "Ra lệnh cho anh bắt buộc phải đi họp"],
  "“Chứ” ở cuối câu hỏi biểu thị người hỏi đã nghiêng về câu trả lời “có”, chỉ cần xác nhận.")
q(E, "Văn phong", "Câu nào đúng văn phong hành chính – công vụ?",
  ["Đề nghị các đơn vị gửi báo cáo trước ngày 15/12.", "Các đơn vị nhớ gửi báo cáo sớm sớm giúp nhé!", "Hỡi các đơn vị, hãy khẩn trương lên vì tương lai!", "Báo cáo ư? Hạn chót là 15/12 đấy các bạn!"],
  "Văn bản hành chính dùng câu khuôn mẫu, trung tính, có thời hạn rõ (“Đề nghị…”). Các câu còn lại thuộc khẩu ngữ, chính luận cổ động, hoặc đùa.")
q(E, "Bối cảnh văn hóa", "Được tặng quà, người lớn tuổi nói: “Bày vẽ làm gì cho tốn kém!” Câu này thường là gì?",
  ["Cách nhận quà khiêm nhường, xã giao", "Lời trách thật lòng vì tốn kém", "Lời từ chối, thật sự không muốn nhận quà", "Lời chê món quà không hợp ý"],
  "Đây là câu xã giao quen thuộc khi nhận quà: tỏ khiêm nhường, không phải trách hay từ chối.")

assert len(Q) == 52, len(Q)

def js_str(s): return json.dumps(s, ensure_ascii=False)
def render(x):
    prompt = x["raw"] if x["raw"] else js_str(x["prompt"])
    opts = ", ".join(js_str(o) for o in x["options"])
    return (f'    {{ sec: "{x["sec"]}", ability: {js_str(x["ability"])}, prompt: {prompt},\n'
            f'      options: [{opts}],\n      explain: {js_str(x["explain"])} }},\n')

p = sys.argv[1]
s = open(p).read()
a = s.index("  questions: [\n") + len("  questions: [\n")
b = s.index("    // ================= NGHE =================")
heads = {"docA": "ĐỌC A — Đọc hiểu (văn bản gốc)", "docB": "ĐỌC B — Từ vựng", "docC": "ĐỌC C — Ngữ pháp",
         "docD": "ĐỌC D — Dạng bài đọc (trích văn bản gốc)", "docE": "ĐỌC E — Ngữ dụng"}
out, last = "", None
for x in Q:
    if x["sec"] != last:
        out += f'    // ================= {heads[x["sec"]]} =================\n'; last = x["sec"]
    out += render(x)
s = s[:a] + out + "\n" + s[b:]
open(p, "w").write(s)
print("ok", len(Q))
