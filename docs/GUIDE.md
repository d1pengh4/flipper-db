# iPhone Screen Time Brute Force - 완전 가이드

## 📋 프로젝트 개요

이 프로젝트는 Flipper Zero 펜테스트 도구를 사용하여 iPhone의 Screen Time 4자리 암호를 무차별 대입(브루트포스)하는 도구입니다.

### 핵심 특징

```
✓ Screen Time은 틀린 횟수에 따른 대기시간이 없음
✓ 0000부터 9999까지 무차별 대입 가능
✓ 성공 시 즉시 종료
✓ 최악의 경우: ~25분 (150ms 지연 기준)
✓ 평균: ~12.5분
```

## 📁 파일 구조

```
screen-breaker/
├── README.md                      # 프로젝트 기본 설명
├── GUIDE.md                       # 이 파일 (상세 가이드)
├── report.md                      # 프로젝트 요구사항
│
├── screentime_bruteforce.py       # 기본 버전 (심플)
├── advanced_screentime_breaker.py # 고급 버전 (완전 기능)
├── screentime_bruteforce.lua      # Lua 버전 (Flipper Zero 직접 실행)
├── utilities.py                   # 유틸리티 함수들
├── run.py                         # 메인 런처 (메뉴 시스템)
│
├── requirements.txt               # Python 의존성
├── config.json                    # 설정 파일
├── .gitignore                     # Git 제외 파일
└── attack_stats.json              # 공격 통계 (자동 생성)
```

## 🚀 빠른 시작

### 1단계: 설치

```bash
# 저장소 클론
cd screen-breaker

# 의존성 설치
pip install -r requirements.txt
```

### 2단계: 준비

```bash
# Flipper Zero를 USB로 연결
# iPhone에서 Screen Time 설정 > 암호 입력 화면으로 이동
# Flipper Zero를 iPhone 근처에 배치
```

### 3단계: 실행

#### 옵션 A: 메인 메뉴 (권장)

```bash
python run.py
# 대화식 메뉴가 표시됨
```

#### 옵션 B: 기본 공격

```bash
python screentime_bruteforce.py
```

#### 옵션 C: 고급 모드

```bash
# 새로운 공격
python advanced_screentime_breaker.py

# 이전 공격 재개
python advanced_screentime_breaker.py --resume

# 타이밍 분석만 표시
python advanced_screentime_breaker.py --timing
```

#### 옵션 D: 유틸리티

```bash
python utilities.py
# 포트 검출, 연결 테스트, 성능 분석 등
```

## 🔧 고급 설정

### 포트 자동 검출

```bash
python utilities.py
# 옵션 1: "Scan for Flipper Zero ports" 선택
```

### 연결 테스트

```bash
python utilities.py
# 옵션 2: "Test connection" 선택
```

### 성능 최적화

```bash
# 빠른 공격 (50ms 지연)
python advanced_screentime_breaker.py --delay 0.05

# 일반 속도 (100ms 지연)
python advanced_screentime_breaker.py --delay 0.10

# 안정적 (150ms 지연, 기본값)
python advanced_screentime_breaker.py --delay 0.15
```

### 카스텀 포트 지정

```bash
# Linux/Mac
python screentime_bruteforce.py /dev/ttyUSB1

# Windows
python screentime_bruteforce.py COM3
```

## 📊 성능 분석

### 타이밍 가이드

| 지연 시간 | 최악의 경우 | 평균 | 속도 |
|---------|-----------|-----|------|
| 50ms    | 8.3분     | 4.2분 | 20 시도/초 |
| 100ms   | 16.7분    | 8.3분 | 10 시도/초 |
| 150ms   | 25분      | 12.5분 | 6.7 시도/초 |
| 200ms   | 33.3분    | 16.7분 | 5 시도/초 |

### 옵션별 추천

```
일반 복구:  150ms 지연 (안정적)
빠른 테스트: 100ms 지연 (균형)
최고 속도:   50ms 지연 (위험: 일부 시도 누락 가능)
```

## 🛠️ 작동 원리

### 공격 흐름

```
1. Flipper Zero와 USB 연결
   ↓
2. 각 숫자(0-9)에 대해 키 시뮬레이션
   - 숫자: 100ms 지연
   ↓
3. Enter 키 입력으로 제출
   ↓
4. 500ms 대기 후 성공 여부 확인
   ↓
5. 성공 시 종료, 실패 시 다음 시도로
   ↓
6. 0000-9999 모두 시도할 때까지 반복
```

### 시간 계산

```
총 시간 = 시도당 시간 × 시도 횟수

최악의 경우:
= 0.15초 × 10,000
= 1,500초
= 25분

평균:
= 0.15초 × 5,000
= 750초
= 12.5분
```

## 🐛 문제 해결

### "Cannot connect to Flipper Zero"

**확인 사항:**
```bash
# 1. USB 케이블 연결 확인
# 2. 포트 스캔
python utilities.py  # 옵션 1

# 3. 연결 테스트
python utilities.py  # 옵션 2

# 4. 드라이버 확인
# Linux/Mac: 자동 인식
# Windows: Device Manager에서 포트 번호 확인
```

### "Brute force not working"

**해결책:**
```
1. iPhone의 Screen Time 화면이 표시되어 있는지 확인
2. Flipper Zero가 iPhone에 충분히 가까운지 확인 (~10m)
3. 지연 시간을 낮춰보기 (config.json 수정)
4. 다른 USB 포트 시도
```

### "Script crashes"

**재개 방법:**
```bash
# 이전 진행 상태에서 계속
python advanced_screentime_breaker.py --resume
```

## 📝 설정 파일 (config.json)

```json
{
  "port": "/dev/ttyUSB0",           // 포트 경로
  "baudrate": 230400,               // 통신 속도
  "delay_per_attempt": 0.15,        // 시도당 지연 (초)
  "max_attempts": 10000,            // 최대 시도 횟수
  "enable_progress_saving": true,   // 진행상황 저장 활성화
  "resume_on_restart": true,        // 재시작 시 재개
  "verbose": true                   // 상세 출력
}
```

## 🔐 보안 고려사항

### 합법적 사용 사례

✓ 자신의 iPhone 복구
✓ 기술적 교육/연구
✓ 보안 테스트 (승인된 범위)
✓ Flipper Zero 기능 테스트

### 불법적 사용

✗ 타인의 기기에 무단 접근
✗ 불법적인 해킹
✗ 데이터 무단 접근

## 📚 기술 상세정보

### Flipper Zero 사양

```
시리얼 통신:
- 보드레이트: 230400 bps
- 데이터 비트: 8
- 정지 비트: 1
- 패리티: 없음
- 흐름 제어: 없음

무선 통신:
- 범위: ~10m (환경 의존)
- 프로토콜: 다중 표준 지원 (RF, NFC, IR 등)
```

### iPhone Screen Time 암호

```
형식: 4자리 숫자 (0000-9999)
총 조합: 10,000가지
특징: 
- 실패에 따른 대기시간 없음
- 각 시도는 즉시 처리
- 암호화된 저장소
```

## 🎯 사용 시나리오

### 시나리오 1: 빠른 복구

```bash
# 빠른 설정으로 실행
python advanced_screentime_breaker.py --delay 0.10
# 예상 시간: 16-17분
```

### 시나리오 2: 중단된 공격 재개

```bash
# 이전 진행상태 확인
cat attack_stats.json

# 공격 재개
python advanced_screentime_breaker.py --resume
```

### 시나리오 3: 최적화된 공격

```bash
# 성능 분석
python advanced_screentime_breaker.py --timing

# 맞춤 지연으로 실행
python advanced_screentime_breaker.py --delay 0.08
```

## 📈 모니터링

### 실시간 진행 상황

```bash
# 통계 파일 모니터링 (새 터미널)
watch -n 1 cat attack_stats.json
```

### 로그 파일

```bash
# 공격 로그 보기
tail -f attack.log

# 통계 확인
cat attack_stats.json
```

## ✅ 체크리스트

공격 전 확인사항:

```
□ Flipper Zero 배터리 충전됨
□ USB 케이블 연결됨
□ 포트 번호 확인됨 (python utilities.py)
□ iPhone 근처에 Flipper Zero 배치
□ Screen Time 암호 입력 화면 표시됨
□ Python 의존성 설치됨 (pip install -r requirements.txt)
□ config.json 설정 확인됨
□ 충분한 시간 확보됨 (최악: 25분)
```

## 🔗 추가 자료

### Flipper Zero 공식 자료
- [공식 문서](https://docs.flipper.net/)
- [GitHub 저장소](https://github.com/flipperdevices/flipperzero-firmware)

### iOS Screen Time
- [Apple 공식 지원](https://support.apple.com/ko-kr/HT208982)
- [Screen Time 보안](https://support.apple.com/en-us/HT211383)

## 📞 지원 및 피드백

### 문제 보고
```
프로젝트 홈: /Users/choieuro/Developer/screen-breaker
```

### 상식적 문제 해결
```bash
# 1. 유틸리티 메뉴 확인
python utilities.py

# 2. 트러블슈팅 가이드
# 이 GUIDE.md의 "🐛 문제 해결" 섹션 참고

# 3. 연결 테스트
python utilities.py  # 옵션 2
```

## 📄 라이선스 및 면책

이 도구는 교육 및 개인 사용 목적으로 제공됩니다.

**면책:**
- 사용자는 자신의 기기에만 사용할 책임이 있습니다
- 타인의 기기에 사용 시 법적 책임이 발생할 수 있습니다
- 개발자는 부정당한 사용에 대한 책임을 지지 않습니다

---

## 요약

| 항목 | 정보 |
|-----|------|
| 프로젝트명 | iPhone Screen Time Brute Force |
| 도구 | Flipper Zero |
| 타겟 | Screen Time 4자리 암호 |
| 시도 범위 | 0000-9999 |
| 특징 | 실패 대기시간 없음 |
| 평균 시간 | 12.5분 |
| 최악 시간 | 25분 |
| 권장 지연 | 150ms |
| 의존성 | pyserial |

---

**마지막 업데이트**: 2026-11-13
**버전**: 1.0
