W,R,L='王经理','小阮','李明'
scenes=[
("Sếp hỏi sổ sách","Sếp muốn có báo cáo tài chính. Bạn báo tiến độ và hẹn giờ gửi.",[
(W,"小阮，早！这个月的账都做好了吗？","Xiǎo Ruǎn, zǎo! Zhège yuè de zhàng dōu zuò hǎo le ma?","Tiểu Nguyễn, chào em! Sổ sách tháng này làm xong hết chưa?"),
(R,"王经理早！还差一点儿，今天下午就能做完。","Wáng jīnglǐ zǎo! Hái chà yìdiǎnr, jīntiān xiàwǔ jiù néng zuò wán.","Chào giám đốc Vương! Còn thiếu một chút, chiều nay là làm xong ạ."),
(W,"好。财务报表什么时候可以给我？","Hǎo. Cáiwù bàobiǎo shénme shíhou kěyǐ gěi wǒ?","Được. Khi nào đưa báo cáo tài chính cho tôi được?"),
(R,"明天上午十点以前，我发到您的邮箱。","Míngtiān shàngwǔ shí diǎn yǐqián, wǒ fā dào nín de yóuxiāng.","Trước 10 giờ sáng mai em gửi vào email của anh ạ."),
(W,"没问题。记得先跟银行对账。","Méi wèntí. Jìde xiān gēn yínháng duìzhàng.","Không vấn đề gì. Nhớ đối chiếu với ngân hàng trước nhé."),
(R,"好的，银行的对账单我已经打印出来了。","Hǎo de, yínháng de duìzhàngdān wǒ yǐjīng dǎyìn chūlai le.","Vâng, sao kê ngân hàng em đã in ra rồi ạ."),
]),
("Báo lệch 5 triệu","Số trên sổ không khớp ngân hàng. Bạn báo vấn đề, nêu nguyên nhân, đưa cách xử lý.",[
(R,"经理，我发现一个问题：账上的钱和银行的不一样。","Jīnglǐ, wǒ fāxiàn yí ge wèntí: zhàng shang de qián hé yínháng de bù yíyàng.","Anh ơi, em phát hiện một vấn đề: tiền trên sổ và ngân hàng không khớp."),
(W,"差多少？","Chà duōshao?","Lệch bao nhiêu?"),
(R,"差五百万越南盾。","Chà wǔbǎi wàn Yuènándùn.","Lệch 5 triệu đồng ạ."),
(W,"是什么原因？","Shì shénme yuányīn?","Nguyên nhân là gì?"),
(R,"有一个客户已经付款了，但是我们还没有入账。","Yǒu yí ge kèhù yǐjīng fùkuǎn le, dànshì wǒmen hái méiyǒu rùzhàng.","Có một khách hàng đã thanh toán, nhưng bên mình chưa ghi sổ."),
(W,"那你赶快改一下，再检查一遍。","Nà nǐ gǎnkuài gǎi yíxià, zài jiǎnchá yí biàn.","Vậy em sửa nhanh đi, rồi kiểm tra lại một lượt."),
(R,"好，我马上改，改完再给您看。","Hǎo, wǒ mǎshàng gǎi, gǎi wán zài gěi nín kàn.","Vâng, em sửa ngay, sửa xong em đưa anh xem lại ạ."),
]),
("Hoàn công tác phí","Lý Minh thiếu hóa đơn taxi. Bạn từ chối khéo và chỉ cách giải quyết.",[
(L,"小阮，我上周去胡志明市出差，想报销。","Xiǎo Ruǎn, wǒ shàng zhōu qù Húzhìmíng Shì chūchāi, xiǎng bàoxiāo.","Tiểu Nguyễn, tuần trước anh đi công tác TP. Hồ Chí Minh, muốn hoàn phí."),
(R,"可以。你带发票了吗？","Kěyǐ. Nǐ dài fāpiào le ma?","Được ạ. Anh có mang hóa đơn không?"),
(L,"机票和酒店的都有，打车的发票丢了。","Jīpiào hé jiǔdiàn de dōu yǒu, dǎchē de fāpiào diū le.","Vé máy bay với khách sạn thì có đủ, hóa đơn taxi mất rồi."),
(R,"不好意思，没有发票就不能报销。","Bù hǎoyìsi, méiyǒu fāpiào jiù bù néng bàoxiāo.","Ngại quá, không có hóa đơn thì không hoàn phí được ạ."),
(L,"那怎么办？","Nà zěnme bàn?","Thế phải làm sao?"),
(R,"你可以请出租车公司补开一张。","Nǐ kěyǐ qǐng chūzūchē gōngsī bǔ kāi yì zhāng.","Anh có thể nhờ hãng taxi xuất bù một tờ."),
(L,"好的。钱什么时候能到？","Hǎo de. Qián shénme shíhou néng dào?","Được. Khi nào tiền về?"),
(R,"经理签字以后，三天之内打到你的银行卡上。","Jīnglǐ qiānzì yǐhòu, sān tiān zhīnèi dǎ dào nǐ de yínhángkǎ shang.","Sau khi giám đốc ký, trong vòng 3 ngày sẽ chuyển vào thẻ của anh."),
]),
("Nộp báo cáo tháng","Bạn trình bày thu, chi, thuế GTGT với sếp trong một phút.",[
(R,"经理，这是这个月的财务报表，请您看一下。","Jīnglǐ, zhè shì zhège yuè de cáiwù bàobiǎo, qǐng nín kàn yíxià.","Anh ơi, đây là báo cáo tài chính tháng này, mời anh xem qua ạ."),
(W,"收入比上个月多了，不错！支出呢？","Shōurù bǐ shàng ge yuè duō le, búcuò! Zhīchū ne?","Doanh thu nhiều hơn tháng trước, tốt lắm! Còn chi phí?"),
(R,"支出也增加了一些，主要是因为工资和房租。","Zhīchū yě zēngjiā le yìxiē, zhǔyào shì yīnwèi gōngzī hé fángzū.","Chi phí cũng tăng một ít, chủ yếu do tiền lương và tiền thuê nhà ạ."),
(W,"增值税报了吗？","Zēngzhíshuì bào le ma?","Thuế GTGT kê khai chưa?"),
(R,"还没有。我打算这个星期五报税，不会晚的。","Hái méiyǒu. Wǒ dǎsuàn zhège xīngqīwǔ bàoshuì, bú huì wǎn de.","Chưa ạ. Em định thứ Sáu này kê khai thuế, không trễ đâu ạ."),
(W,"太好了！你做事又快又认真，辛苦了。","Tài hǎo le! Nǐ zuòshì yòu kuài yòu rènzhēn, xīnkǔ le.","Tốt quá! Em làm việc vừa nhanh vừa cẩn thận, vất vả rồi."),
(R,"谢谢经理，这是我应该做的。","Xièxie jīnglǐ, zhè shì wǒ yīnggāi zuò de.","Cảm ơn anh, đây là việc em nên làm ạ."),
])]
# word,pinyin,âm Hán Việt,nghĩa
vocab=[("会计","kuàijì","cối kế","kế toán"),("账","zhàng","trướng","sổ sách, tài khoản"),("财务报表","cáiwù bàobiǎo","tài vụ báo biểu","báo cáo tài chính"),("对账","duìzhàng","đối trướng","đối chiếu sổ sách"),("对账单","duìzhàngdān","đối trướng đơn","bảng sao kê, đối chiếu"),("入账","rùzhàng","nhập trướng","ghi sổ"),("付款","fùkuǎn","phó khoản","thanh toán"),("发票","fāpiào","phát phiếu","hóa đơn"),("开发票","kāi fāpiào","khai phát phiếu","xuất hóa đơn"),("报销","bàoxiāo","báo tiêu","hoàn công tác phí"),("签字","qiānzì","thiêm tự","ký tên"),("工资","gōngzī","công tư","tiền lương"),("收入","shōurù","thu nhập","doanh thu, thu nhập"),("支出","zhīchū","chi xuất","chi phí, khoản chi"),("增值税","zēngzhíshuì","tăng trị thuế","thuế GTGT (VAT)"),("报税","bàoshuì","báo thuế","kê khai thuế"),("客户","kèhù","khách hộ","khách hàng"),("越南盾","Yuènándùn","Việt Nam thuẫn","đồng Việt Nam")]
patterns=[
("什么时候可以给我？","Khi nào đưa … cho tôi được?",[("发票什么时候可以给我？","Fāpiào shénme shíhou kěyǐ gěi wǒ?","Khi nào đưa hóa đơn cho tôi được?"),("对账单什么时候可以给我？","Duìzhàngdān shénme shíhou kěyǐ gěi wǒ?","Khi nào đưa bảng sao kê cho tôi được?")]),
("没有……就不能……","Không có … thì không thể …",[("没有签字就不能付款。","Méiyǒu qiānzì jiù bù néng fùkuǎn.","Không có chữ ký thì không thanh toán được."),("没有发票就不能入账。","Méiyǒu fāpiào jiù bù néng rùzhàng.","Không có hóa đơn thì không ghi sổ được.")]),
("……比上个月……","… so với tháng trước …",[("支出比上个月少了。","Zhīchū bǐ shàng ge yuè shǎo le.","Chi phí ít hơn tháng trước."),("这个月的客户比上个月多。","Zhège yuè de kèhù bǐ shàng ge yuè duō.","Khách hàng tháng này nhiều hơn tháng trước.")]),
("我打算……","Tôi định …",[("我打算明天报税。","Wǒ dǎsuàn míngtiān bàoshuì.","Tôi định ngày mai kê khai thuế."),("我打算下午跟银行对账。","Wǒ dǎsuàn xiàwǔ gēn yínháng duìzhàng.","Tôi định chiều nay đối chiếu với ngân hàng.")]),
]
