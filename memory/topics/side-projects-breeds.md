# Side projects — giống chó và mèo

Chi tiết cho `side-projects.md`. Mở khi sửa web/database chó mèo hoặc quyết giữ/gỡ số liệu bản mới.

## Bản v2 live (27/11/2026)

458 giống (364 chó + 94 mèo), live https://htvgitmod.github.io/museofme/source/giong-cho-meo/giong-cho-meo.html — 458 thẻ, 0 ảnh vỡ.

Video, quy tắc 29/11: embed, không tải về làm của mình, ghi nhận nguồn (YouTube được phép nếu đúng giống, nhúng được, ghi kênh); 439/458 giống có video YouTube embed, 19 không video (ghi ở footer); repo không còn file video local.

5 giống 0 ảnh: ảnh thật York Chocolate đã tìm được, chờ HTV duyệt (28/11); 4 giống còn lại không thấy ảnh Commons.

Song ngữ xong 29/11: database thêm object `en` cho đủ 458 giống (26 trường/giống); web không đổi — `en` chỉ trong database.

Chưa kiểm chứng: `luu_y_viet_nam` cả 458 giống là suy luận gián tiếp; số phút vận động/bệnh thường gặp để trống ở nhiều giống hiếm; đề xuất sửa số liệu v1 chưa áp dụng (trừ British Shorthair); cờ đỏ Highlander chưa sửa.

## Số liệu thiếu cho bản web mới (chiều 26/12/2026 qua [Claude])

HTV đang làm lại bản mới, Claude viết phần chữ. File `source/giong-cho-meo/data/so-lieu-thieu.json` trên GitHub htvgitmod/museofme commit c6103900d1912e2c216cafa66d5458e427913d6b; không sửa web/breeds.json.

226 giống đúng thứ tự giao việc, điền 185/372 ô (kg 76/133, cm 29/32, nam 80/207) từ chuẩn hội quốc gia/FCI/AKC/CFA/TICA/GCCF/bài thú y, mỗi ô kèm link nguồn, không suy từ giống gần giống, không có nguồn được phép thì trống. 89 giống trống hoàn toàn chủ yếu vì chuẩn hội không ghi cân nặng/tuổi thọ. Tuyệt chủng chỉ mèo Mexican Hairless.

Giới hạn đã báo [Claude] chờ quyết giữ/gỡ: 15 ô DogZone (bài bác sĩ thú y viết, ngoài danh sách ví dụ); vài ô số từ snippet chính trang AKC/PetMD/TICA vì mở trang bị cắt/429; vài số mèo từ trang nhóm GCCF. Giới hạn một đầu và tuổi thọ trung bình registry để trống thay vì ghi thành khoảng. Chưa quyết đào vòng 2 (dkk.dk load JS, Wag không hiện vet review).
