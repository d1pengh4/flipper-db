# 🔥 Direct Attack Mode - Mac에서 iPhone 직접 제어

Mac에서 USB로 iPhone을 연결하여 Screen Time 암호를 **직접** 브루트포스합니다.  
Flipper Zero가 필요 없습니다!

---

## 📋 필수 요구사항

### 1. libimobiledevice 설치

**macOS:**
```bash
brew install libimobiledevice
```

**Linux (Ubuntu/Debian):**
```bash
sudo apt-get install libimobiledevice-utils
```

### 2. iPhone 준비

- USB-C/Lightning 케이블로 Mac에 연결
- 화면 시간 암호 입력 화면 대기
- "Mac을 신뢰하시겠습니까?" 물음이 나오면 **신뢰** 선택

---

## 🚀 사용법

### 기본 사용
```bash
./target/release/screen_breaker direct
```

### 옵션

```bash
# 특정 범위만 시도 (1000~2000)
./target/release/screen_breaker direct --start 1000 --end 2000

# 더 빠른 속도 (100ms 지연)
./target/release/screen_breaker direct --delay 100

# 안정적인 속도 (200ms 지연)
./target/release/screen_breaker direct --delay 200

# 디버그 모드 (상세 로그)
./target/release/screen_breaker direct --log-level debug
```

---

## ⚙️ 기술 구조

### 통신 방식
```
Mac → USB → iPhone
      ↓
   usbmuxd (USB 멀티플렉싱 데몬)
      ↓
   libimobiledevice (iOS 통신 라이브러리)
      ↓
   HID 프로토콜 (키보드 신호)
```

### 성능

| 지연 시간 | 시도/초 | 전체 시간 |
|---------|--------|---------|
| 50ms    | 20     | 8분 20초 |
| 100ms   | 10     | 16분 40초|
| 150ms   | 6.7    | **25분** |
| 200ms   | 5      | 33분 20초|

---

## 🔑 작동 원리

### 1. 기기 탐지 단계
```
1. idevice_id -l 실행
2. 연결된 iPhone UUID 확인
3. USB 멀티플렉싱 준비
```

### 2. 암호 입력 단계
```
암호 0000 → 입력 → Enter 누르기 → 지연 대기
암호 0001 → 입력 → Enter 누르기 → 지연 대기
...
```

### 3. 반복 패턴
```
STRING 0000  (4자리 숫자 입력)
ENTER        (엔터 키 누르기)
DELAY 150    (150ms 대기)
```

---

## 📊 모드 비교

| 모드 | 방식 | 속도 | 신뢰성 | 권장 상황 |
|-----|------|------|--------|---------|
| BadUSB (Flipper) | 2.4GHz 무선 | 느림 | 높음 | 시스템 초기화 상태 |
| Direct (Mac) | USB 유선 | 빠름 | 높음 | **정상 작동 iPhone** |

---

## ✨ 주요 기능

### ✅ 구현됨
- [x] iPhone 자동 탐지
- [x] 암호 범위 지정 가능
- [x] 지연 시간 커스터마이징
- [x] 진행 상황 실시간 표시
- [x] 로그 기반 추적

### 🔄 개발 중
- [ ] 성공 자동 감지
- [ ] 암호화된 보안 저장소 지원
- [ ] 멀티 기기 지원
- [ ] 복구 프로필 자동 설정

---

## 🐛 트러블슈팅

### "기기를 찾을 수 없습니다" 오류

```bash
# 1. libimobiledevice 재설치
brew reinstall libimobiledevice

# 2. usbmuxd 데몬 재시작
brew services restart usbmuxd

# 3. iPhone 연결 확인
idevice_id -l

# 4. USB 포트 변경 후 재시도
```

### "신뢰" 물음이 나타나지 않음

```bash
# iPhone 재시작 필요
# Settings → General → Reset → Remove All Content and Settings
# 다시 Mac에 연결
```

### 느린 속도

```bash
# --delay 값 줄이기 (최소 50ms 권장)
./target/release/screen_breaker direct --delay 100

# 또는 더 빠른 Mac 사용
```

---

## ⚠️ 법적 고지사항

이 도구는 **자신의 기기에만** 사용해야 합니다.  
타인의 기기에 무단으로 사용하면 법적 책임이 발생할 수 있습니다.

---

## 📈 성능 예상치

```
범위: 0000 ~ 9999 (10000 조합)
지연: 150ms (기본값)

예상 시간:
- 최선의 경우: ~25분 (암호: 0000)
- 평균적인 경우: ~4시간 20분 (암호: 5000)
- 최악의 경우: ~8시간 40분 (암호: 9999)

실제 시간은 iPhone의 화면 시간 반응 속도에 따라 달라질 수 있습니다.
```

---

## 🔗 관련 도구

- **BadUSB Mode**: Flipper Zero를 사용한 브루트포스
  ```bash
  ./target/release/screen_breaker bad-usb --output script.txt
  ```

- **시뮬레이션 Mode**: 실제 실행 없이 스크립트 검증
  ```bash
  ./target/release/screen_breaker simulate --script script.txt
  ```

---

## 🎯 다음 단계

1. **Direct Attack 실행**
   ```bash
   ./target/release/screen_breaker direct
   ```

2. **진행 상황 모니터링**
   - 로그 실시간 확인
   - 성공 시 자동 알림

3. **결과 분석**
   - 발견된 암호 저장
   - 소요 시간 통계

---

**⚡ 준비 완료! Let's break some Screen Time!**
