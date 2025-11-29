PYTHON := python3
FLASK_PORT := 5000
AUTH_SCRIPT := backend/services/auth.py
FRONTEND_FILE := frontend/html/login.html

.PHONY: all run clean

all: run

run: start_backend start_frontend
	@echo "--- Ứng dụng đang chạy. Nhấn Ctrl+C để dừng và làm sạch ---"
	@# Giữ tiến trình chạy cho đến khi người dùng ngắt
	@wait

start_backend:
	@echo "--- 1. Khởi động Backend trên cổng $(FLASK_PORT) ---"
	@nohup $(PYTHON) $(AUTH_SCRIPT) > auth.log 2>&1 &
	@sleep 3
	@if ! pgrep -f "$(AUTH_SCRIPT)" > /dev/null; then \
		echo "❌ Lỗi: Backend không khởi động được. Kiểm tra auth.log." ; \
		exit 1; \
	fi
	@echo "✅ Backend đã chạy."

start_frontend:
	@echo "--- 2. Khởi động Frontend ---"
	@FILE_PATH=$$(realpath $(FRONTEND_FILE)) ; \
	if [ "$$(uname)" = "Darwin" ]; then \
		open "file://$$FILE_PATH"; \
	elif [ "$$(uname -s)" = "Linux" ]; then \
		xdg-open "file://$$FILE_PATH"; \
	elif [[ "$$(uname -s)" =~ "MINGW|MSYS" ]]; then \
		start "file://$$FILE_PATH"; \
	else \
		echo "Cảnh báo: Không thể tự động mở. Mở thủ công: file://$$FILE_PATH"; \
	fi
	@echo "✅ Frontend đã được mở."

clean:
	@echo "--- Dừng Backend ---"
	@PID=$$(lsof -t -i:$(FLASK_PORT)); \
	if [ ! -z "$$PID" ]; then \
		kill $$PID; \
		echo "Backend (PID: $$PID) đã được dừng."; \
	else \
		echo "Không tìm thấy tiến trình Backend nào đang chạy."; \
	fi