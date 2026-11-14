# 🎮 Flipper Zero BadUSB 사용 방법

## 파일 정보
- **파일명**: `screen_time_bruteforce.txt`
- **크기**: 276.79KB
- **라인 수**: 30,143줄
- **시도 횟수**: 10,000개 (0000~9999)
- **예상 시간**: ~1시간 48분

## 단계별 실행 방법

### 1️⃣ 파일 준비
```bash
cd /Users/choieuro/Developer/screen-breaker
./target/release/screen_breaker bad-usb --output screen_time_bruteforce.txt
```

### 2️⃣ Flipper Zero에 파일 복사

**방법 A: 명령어로 복사**
```bash
# Flipper Zero를 Mac에 USB로 연결한 후
cp /Users/choieuro/Developer/screen-breaker/screen_time_bruteforce.txt /Volumes/Flipper*/sd/badusb/
```

**방법 B: 수동으로 복사**
1. Flipper Zero를 Mac에 USB-C로 연결
2. Finder에서 "Flipper Zero" 마운트 확인
3. `/sd/badusb/` 폴더 열기
4. `screen_time_bruteforce.txt` 파일 드래그&드롭

### 3️⃣ iPhone 준비
1. iPhone의 **설정** 앱 열기
2. **스크린 타임** 탭
3. **Screen Time 암호** 항목 클릭
4. **암호 입력 화면**이 나타날 때까지 진행
5. 입력 필드가 활성화되어 있는지 확인

### 4️⃣ 공격 실행
1. iPhone을 **Screen Time 암호 입력 화면** 상태로 유지
2. **Flipper Zero를 iPhone에 USB-C로 연결**
3. Flipper Zero에서:
   - **BadUSB** 앱 실행
   - `screen_time_bruteforce.txt` 파일 선택
   - **실행** (또는 OK 버튼)
4. 자동으로 0000부터 9999까지 시도 시작

### 5️⃣ 모니터링
- 프로그램이 자동으로 진행됨
- iPhone 화면 변화 감시
- 공격 성공 시 Screen Time이 해제될 것

## ⏱️ 예상 타임라인
- 100번 시도: ~1분 5초
- 1,000번 시도: ~11분
- 5,000번 시도: ~57분 (중간값)
- 10,000번 시도: ~1시간 48분 (최악의 경우)

## 🔧 문제 해결

### Flipper Zero가 파일을 인식 못 함
- 파일 경로 확인: `/sd/badusb/screen_time_bruteforce.txt`
- 파일명에 공백이 없는지 확인
- 파일 권한 확인

### 공격이 작동하지 않음
- iPhone 화면이 Screen Time 암호 입력 상태인지 확인
- USB 연결이 안정적인지 확인
- iPhone을 다시 연결해보기
- Flipper Zero 재부팅 후 다시 시도

### 진행이 너무 느림
- 예상 시간이 맞는지 확인 (1시간 48분)
- 중단했다가 나중에 재개 가능
- 진행 상황 저장됨 (필요시 수정된 스크립트로 재개)

## 💡 팁
- 긴 시간이 걸리므로 Flipper Zero를 거치대에 고정하기
- iPhone 화면이 꺼지지 않도록 설정 확인
- 중단 필요시 Flipper Zero 리셋 버튼 누르기

## 📋 확인 체크리스트
- [ ] DuckyScript 파일 생성됨
- [ ] Flipper Zero에 파일 복사됨
- [ ] iPhone Screen Time 암호 설정됨
- [ ] iPhone 암호 입력 화면 준비됨
- [ ] USB 연결 준비됨
- [ ] Flipper Zero 배터리 충분함
- [ ] iPhone 배터리 충분함
