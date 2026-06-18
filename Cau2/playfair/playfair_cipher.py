class PlayfairCipher:
    def __init__(self):
        pass

    def _prepare_matrix(self, key):
        # Chuyển thành chữ in hoa và thay J bằng I
        key = key.upper().replace("J", "I")
        alphabet = "ABCDEFGHIKLMNOPQRSTUVWXYZ" # Bảng chữ cái không có chữ J
        matrix_chars = []
        
        # Lọc các ký tự chữ cái trong key và loại bỏ trùng lặp
        for char in key:
            if char.isalpha() and char not in matrix_chars:
                matrix_chars.append(char)
                
        # Điền các ký tự còn lại của bảng chữ cái vào ma trận
        for char in alphabet:
            if char not in matrix_chars:
                matrix_chars.append(char)
                
        # Cắt chuỗi thành ma trận 2 chiều cỡ 5x5
        return [matrix_chars[i:i+5] for i in range(0, 25, 5)]

    def _find_position(self, matrix, char):
        for row in range(5):
            for col in range(5):
                if matrix[row][col] == char:
                    return row, col
        return 0, 0

    def _format_plaintext(self, text):
        text = text.upper().replace("J", "I")
        pure_text = [c for c in text if c.isalpha()]
        
        formatted = []
        i = 0
        while i < len(pure_text):
            char1 = pure_text[i]
            # Nếu là ký tự cuối cùng bị lẻ, bắt cặp với ký tự đệm 'X'
            if i + 1 == len(pure_text):
                formatted.append(char1)
                formatted.append('X')
                i += 1
            else:
                char2 = pure_text[i+1]
                # Nếu 2 ký tự trùng nhau đứng cạnh nhau, chèn thêm chữ 'X' vào giữa
                if char1 == char2:
                    formatted.append(char1)
                    formatted.append('X')
                    i += 1  # Chỉ tiến 1 bước để ký tự trùng sau bắt cặp với chữ kế tiếp
                else:
                    formatted.append(char1)
                    formatted.append(char2)
                    i += 2
        return formatted

    def encrypt(self, plaintext, key):
        if not key:
            return "Error: Missing Key"
        
        matrix = self._prepare_matrix(key)
        text_chars = self._format_plaintext(plaintext)
        ciphertext = []
        
        for i in range(0, len(text_chars), 2):
            r1, c1 = self._find_position(matrix, text_chars[i])
            r2, c2 = self._find_position(matrix, text_chars[i+1])
            
            if r1 == r2:  # Quy tắc 1: Cùng một hàng -> Dịch phải cuộn vòng
                ciphertext.append(matrix[r1][(c1 + 1) % 5])
                ciphertext.append(matrix[r2][(c2 + 1) % 5])
            elif c1 == c2:  # Quy tắc 2: Cùng một cột -> Dịch xuống cuộn vòng
                ciphertext.append(matrix[(r1 + 1) % 5][c1])
                ciphertext.append(matrix[(r2 + 1) % 5][c2])
            else:  # Quy tắc 3: Khác hàng và cột (Hình chữ nhật) -> Lấy chuẩn tọa độ đối góc
                ciphertext.append(matrix[r1][c2])
                ciphertext.append(matrix[r2][c1])
                
        return "".join(ciphertext)

    def decrypt(self, ciphertext, key):
        if not key:
            return "Error: Missing Key"
            
        matrix = self._prepare_matrix(key)
        ciphertext = ciphertext.upper().replace("J", "I")
        pure_text = [c for c in ciphertext if c.isalpha()]
        plaintext = []
        
        for i in range(0, len(pure_text), 2):
            r1, c1 = self._find_position(matrix, pure_text[i])
            r2, c2 = self._find_position(matrix, pure_text[i+1])
            
            if r1 == r2:  # Quy tắc ngược 1: Cùng một hàng -> Dịch trái cuộn vòng
                plaintext.append(matrix[r1][(c1 - 1) % 5])
                plaintext.append(matrix[r2][(c2 - 1) % 5])
            elif c1 == c2:  # Quy tắc ngược 2: Cùng một cột -> Dịch lên cuộn vòng
                plaintext.append(matrix[(r1 - 1) % 5][c1])
                plaintext.append(matrix[(r2 - 1) % 5][c2])
            else:  # Quy tắc ngược 3: Hình chữ nhật -> Lấy chuẩn tọa độ đối góc tương ứng
                plaintext.append(matrix[r1][c2])
                plaintext.append(matrix[r2][c1])
                
        return "".join(plaintext)