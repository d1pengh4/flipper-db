#!/usr/bin/env python3
"""
Screen Breaker - Interactive TUI
완전한 대화형 인터페이스 (파이썬 기반)
"""

import os
import sys
import subprocess
import time
from typing import List, Optional
import json
from pathlib import Path

class Colors:
    """터미널 색상"""
    CYAN = '\033[0;36m'
    GREEN = '\033[0;32m'
    YELLOW = '\033[0;33m'
    RED = '\033[0;31m'
    MAGENTA = '\033[0;35m'
    BLUE = '\033[0;34m'
    NC = '\033[0m'  # No Color
    BOLD = '\033[1m'

class ScreenBreaker:
    def __init__(self):
        self.binary = "./target/release/screen_breaker"
        self.device_id = None
        self.device_connected = False
        self.wordlist = []
        self.config = {
            "start": 0,
            "end": 10000,
            "delay": 150,
            "mode": "normal"
        }
        self.check_device()

    def check_device(self):
        """iPhone 연결 상태 확인"""
        try:
            result = subprocess.run(
                ["idevice_id", "-l"],
                capture_output=True,
                text=True,
                timeout=3
            )
            if result.returncode == 0 and result.stdout.strip():
                self.device_id = result.stdout.strip().split('\n')[0]
                self.device_connected = True
        except Exception as e:
            self.device_connected = False

    def clear_screen(self):
        """화면 지우기"""
        os.system('clear' if os.name == 'posix' else 'cls')

    def print_header(self):
        """헤더 출력"""
        self.clear_screen()
        print(f"{Colors.CYAN}{'═' * 60}{Colors.NC}")
        print(f"{Colors.CYAN}║{Colors.NC}  {Colors.BOLD}Screen Breaker v2.0{Colors.NC} - {Colors.GREEN}Interactive TUI{Colors.NC}")
        print(f"{Colors.CYAN}╠{'═' * 58}╣{Colors.NC}")

        if self.device_connected:
            print(f"{Colors.CYAN}║{Colors.NC}  📱 {Colors.GREEN}✅ iPhone 준비됨{Colors.NC} | ID: {self.device_id[:16]}...")
        else:
            print(f"{Colors.CYAN}║{Colors.NC}  📱 {Colors.RED}❌ iPhone 미연결{Colors.NC} | 기기를 연결해주세요")

        print(f"{Colors.CYAN}{'═' * 60}{Colors.NC}\n")

    def print_menu(self, title: str, options: List[str], selected: int = 0) -> int:
        """메뉴 표시 및 선택"""
        self.print_header()
        print(f"{Colors.YELLOW}╔{Colors.NC} {Colors.BOLD}{title}{Colors.NC}")
        print(f"{Colors.YELLOW}╚{'═' * 58}{Colors.NC}\n")

        for i, option in enumerate(options):
            if i == selected:
                print(f"  {Colors.YELLOW}▶{Colors.NC} {Colors.BOLD}{Colors.YELLOW}{option}{Colors.NC}")
            else:
                print(f"    {option}")

        print(f"\n{Colors.CYAN}┌{'─' * 58}┐{Colors.NC}")
        print(f"{Colors.CYAN}│{Colors.NC} ↑↓: 이동 | Enter: 선택 | Q: 뒤로 | Ctrl+C: 종료")
        print(f"{Colors.CYAN}└{'─' * 58}┘{Colors.NC}\n")

        return selected

    def get_choice(self, options: List[str]) -> Optional[int]:
        """사용자 선택 받기"""
        selected = 0
        while True:
            self.print_menu("메인 메뉴", options, selected)

            key = input(f"{Colors.GREEN}선택: {Colors.NC}").strip()

            if key.lower() == 'q':
                return None
            elif key == '':
                return selected
            try:
                choice = int(key)
                if 0 <= choice < len(options):
                    return choice
            except:
                pass

    def main_menu(self):
        """메인 메뉴"""
        options = [
            "🚀 Direct Attack (직접 공격)",
            "🎮 BadUSB (Flipper Zero)",
            "✅ Simulation (시뮬레이션)",
            "📝 Wordlist Manager (워드리스트)",
            "📱 Device Info (기기 정보)",
            "📊 Statistics (통계)",
            "⚙️  Settings (설정)",
            "ℹ️  Help (도움말)"
        ]

        selected = 0
        while True:
            self.print_header()
            print(f"{Colors.YELLOW}╔{Colors.NC} {Colors.BOLD}Main Menu{Colors.NC}")
            print(f"{Colors.YELLOW}╚{'═' * 58}{Colors.NC}\n")

            for i, option in enumerate(options):
                if i == selected:
                    print(f"  {Colors.YELLOW}▶{Colors.NC} {Colors.BOLD}{Colors.YELLOW}{option}{Colors.NC}")
                else:
                    print(f"    {option}")

            print(f"\n{Colors.CYAN}┌{'─' * 58}┐{Colors.NC}")
            print(f"{Colors.CYAN}│{Colors.NC} ↑↓: 이동 | Enter: 선택 | Ctrl+C: 종료")
            print(f"{Colors.CYAN}└{'─' * 58}┘{Colors.NC}\n")

            try:
                key = input(f"{Colors.GREEN}선택 (0-{len(options)-1}): {Colors.NC}").strip()

                if key.lower() == 'q':
                    break
                elif key == '':
                    choice = selected
                else:
                    try:
                        choice = int(key)
                        if 0 <= choice < len(options):
                            if choice == 0:
                                self.direct_attack_menu()
                            elif choice == 1:
                                self.badusb_menu()
                            elif choice == 2:
                                self.simulation_menu()
                            elif choice == 3:
                                self.wordlist_menu()
                            elif choice == 4:
                                self.device_info_menu()
                            elif choice == 5:
                                self.statistics_menu()
                            elif choice == 6:
                                self.settings_menu()
                            elif choice == 7:
                                self.help_menu()
                    except ValueError:
                        pass
            except KeyboardInterrupt:
                print(f"\n{Colors.CYAN}프로그램을 종료합니다.{Colors.NC}")
                sys.exit(0)

    def direct_attack_menu(self):
        """직접 공격 메뉴"""
        self.print_header()
        print(f"{Colors.GREEN}🚀 Direct Attack{Colors.NC}\n")

        if not self.device_connected:
            print(f"{Colors.RED}❌ iPhone이 연결되지 않았습니다!{Colors.NC}")
            print(f"\n준비 사항:")
            print(f"  1. USB 케이블로 iPhone 연결")
            print(f"  2. '이 Mac을 신뢰하시겠습니까?' → 신뢰 선택")
            print(f"  3. Screen Time 암호 입력 화면 준비")
            input(f"\n{Colors.YELLOW}엔터를 눌러 계속...{Colors.NC}")
            self.check_device()
            return

        print(f"설정:\n")

        try:
            start = input(f"  시작 (기본값 0): ").strip()
            start = int(start) if start else 0

            end = input(f"  종료 (기본값 10000): ").strip()
            end = int(end) if end else 10000

            delay = input(f"  지연시간 ms (기본값 150): ").strip()
            delay = int(delay) if delay else 150

            print(f"\n{Colors.YELLOW}⚠️  iPhone 화면이 'Screen Time 암호 입력' 상태인지 확인하세요!{Colors.NC}")
            input(f"{Colors.YELLOW}준비되면 엔터를 누르세요...{Colors.NC}")

            print(f"\n{Colors.GREEN}공격 시작...{Colors.NC}\n")

            cmd = [
                self.binary,
                "direct",
                "--start", str(start),
                "--end", str(end),
                "--delay", str(delay)
            ]

            subprocess.run(cmd)

        except ValueError:
            print(f"{Colors.RED}❌ 잘못된 입력입니다.{Colors.NC}")
        except KeyboardInterrupt:
            print(f"\n{Colors.YELLOW}공격이 취소되었습니다.{Colors.NC}")

    def badusb_menu(self):
        """BadUSB 메뉴"""
        self.print_header()
        print(f"{Colors.MAGENTA}🎮 BadUSB (Flipper Zero){Colors.NC}\n")

        options = ["Normal (빠름)", "Recovery (느림)", "Debug (로깅)"]

        for i, opt in enumerate(options, 1):
            print(f"  {i}. {opt}")

        try:
            choice = input(f"\n{Colors.GREEN}선택 (1-3): {Colors.NC}").strip()
            choice = int(choice)

            if choice == 1:
                mode = "normal"
                mode_name = "Normal"
            elif choice == 2:
                mode = "recovery"
                mode_name = "Recovery"
            elif choice == 3:
                mode = "debug"
                mode_name = "Debug"
            else:
                print(f"{Colors.RED}❌ 잘못된 선택{Colors.NC}")
                return

            output = input(f"출력 파일명 (기본값: {mode}_script.txt): ").strip()
            output = output if output else f"{mode}_script.txt"

            print(f"\n{Colors.GREEN}스크립트 생성 중...{Colors.NC}\n")

            cmd = [
                self.binary,
                "bad-usb",
                "--output", output,
                "--mode", mode
            ]

            subprocess.run(cmd)

            print(f"\n{Colors.GREEN}✅ 완료!{Colors.NC}")
            print(f"\nFlipper Zero에 복사하려면:")
            print(f"  {Colors.YELLOW}cp {output} /Volumes/Flipper*/sd/badusb/{Colors.NC}")

            input(f"\n{Colors.YELLOW}엔터를 눌러 계속...{Colors.NC}")

        except (ValueError, KeyboardInterrupt):
            print(f"{Colors.RED}❌ 오류 발생{Colors.NC}")

    def simulation_menu(self):
        """시뮬레이션 메뉴"""
        self.print_header()
        print(f"{Colors.CYAN}✅ Simulation{Colors.NC}\n")

        script = input(f"스크립트 파일 경로: ").strip()

        if not os.path.exists(script):
            print(f"{Colors.RED}❌ 파일을 찾을 수 없습니다.{Colors.NC}")
            input(f"\n{Colors.YELLOW}엔터를 눌러 계속...{Colors.NC}")
            return

        success_at = input(f"성공 지점 (기본값: 없음): ").strip()
        limit = input(f"제한 (기본값: 없음): ").strip()

        print(f"\n{Colors.GREEN}시뮬레이션 실행 중...{Colors.NC}\n")

        cmd = [self.binary, "simulate", "--script", script]

        if success_at:
            cmd.extend(["--success-at", success_at])
        if limit:
            cmd.extend(["--limit", limit])

        subprocess.run(cmd)

        input(f"\n{Colors.YELLOW}엔터를 눌러 계속...{Colors.NC}")

    def wordlist_menu(self):
        """워드리스트 관리 메뉴"""
        self.print_header()
        print(f"{Colors.YELLOW}📝 Wordlist Manager{Colors.NC}\n")

        options = [
            "현재 워드리스트 보기",
            "항목 추가",
            "파일에서 로드",
            "범위 생성",
            "내보내기"
        ]

        for i, opt in enumerate(options, 1):
            print(f"  {i}. {opt}")

        try:
            choice = input(f"\n{Colors.GREEN}선택: {Colors.NC}").strip()
            choice = int(choice)

            if choice == 1:
                self.print_header()
                print(f"{Colors.YELLOW}📝 Current Wordlist:{Colors.NC}\n")
                if self.wordlist:
                    for i, word in enumerate(self.wordlist, 1):
                        print(f"  {i}. {word}")
                else:
                    print(f"  (비어있음)")

            elif choice == 2:
                word = input(f"추가할 암호: ").strip()
                if word:
                    self.wordlist.append(word)
                    print(f"{Colors.GREEN}✅ 추가되었습니다.{Colors.NC}")

            elif choice == 3:
                filepath = input(f"파일 경로: ").strip()
                if os.path.exists(filepath):
                    with open(filepath, 'r') as f:
                        self.wordlist = [line.strip() for line in f if line.strip()]
                    print(f"{Colors.GREEN}✅ {len(self.wordlist)} 개 항목 로드됨{Colors.NC}")
                else:
                    print(f"{Colors.RED}❌ 파일을 찾을 수 없습니다.{Colors.NC}")

            elif choice == 4:
                start = input(f"시작: ").strip()
                end = input(f"종료: ").strip()
                try:
                    self.wordlist = [f"{i:04d}" for i in range(int(start), int(end)+1)]
                    print(f"{Colors.GREEN}✅ {len(self.wordlist)} 개 항목 생성됨{Colors.NC}")
                except ValueError:
                    print(f"{Colors.RED}❌ 숫자를 입력하세요.{Colors.NC}")

            elif choice == 5:
                filepath = input(f"저장 경로 (기본값: wordlist.txt): ").strip()
                filepath = filepath if filepath else "wordlist.txt"
                with open(filepath, 'w') as f:
                    f.write('\n'.join(self.wordlist))
                print(f"{Colors.GREEN}✅ {filepath}에 저장됨{Colors.NC}")

            input(f"\n{Colors.YELLOW}엔터를 눌러 계속...{Colors.NC}")

        except (ValueError, KeyboardInterrupt):
            print(f"{Colors.RED}❌ 오류 발생{Colors.NC}")

    def device_info_menu(self):
        """기기 정보 메뉴"""
        self.print_header()
        print(f"{Colors.BLUE}📱 Device Information{Colors.NC}\n")

        if self.device_connected:
            print(f"{Colors.GREEN}✅ 상태: 연결됨{Colors.NC}")
            print(f"  Device ID: {self.device_id}")

            try:
                result = subprocess.run(
                    ["ideviceinfo", "-u", self.device_id],
                    capture_output=True,
                    text=True,
                    timeout=5
                )
                if result.returncode == 0:
                    lines = result.stdout.split('\n')[:10]
                    for line in lines:
                        if line.strip():
                            print(f"  {line}")
            except:
                pass
        else:
            print(f"{Colors.RED}❌ iPhone이 연결되지 않았습니다.{Colors.NC}")
            print(f"\n준비:")
            print(f"  1. USB 케이블 연결")
            print(f"  2. '이 Mac을 신뢰' 선택")
            print(f"  3. brew services restart usbmuxd")

        input(f"\n{Colors.YELLOW}엔터를 눌러 계속...{Colors.NC}")

    def statistics_menu(self):
        """통계 메뉴"""
        self.print_header()
        print(f"{Colors.MAGENTA}📊 Statistics{Colors.NC}\n")

        print(f"워드리스트 항목: {len(self.wordlist)}")
        print(f"현재 설정:")
        print(f"  - 시작: {self.config['start']}")
        print(f"  - 종료: {self.config['end']}")
        print(f"  - 지연: {self.config['delay']}ms")

        print(f"\n예상 시간:")
        total_attempts = self.config['end'] - self.config['start']
        total_ms = total_attempts * self.config['delay']
        total_seconds = total_ms / 1000
        total_minutes = total_seconds / 60

        print(f"  총 시도: {total_attempts}")
        print(f"  예상 시간: {total_minutes:.1f}분 ({total_seconds:.0f}초)")

        input(f"\n{Colors.YELLOW}엔터를 눌러 계속...{Colors.NC}")

    def settings_menu(self):
        """설정 메뉴"""
        self.print_header()
        print(f"{Colors.CYAN}⚙️  Settings{Colors.NC}\n")

        print(f"현재 설정:")
        print(f"  1. 시작: {self.config['start']}")
        print(f"  2. 종료: {self.config['end']}")
        print(f"  3. 지연: {self.config['delay']}ms")
        print(f"  4. 모드: {self.config['mode']}")

        try:
            choice = input(f"\n{Colors.GREEN}수정할 항목 (1-4): {Colors.NC}").strip()
            choice = int(choice)

            if choice == 1:
                val = input(f"시작 값: ").strip()
                self.config['start'] = int(val)
            elif choice == 2:
                val = input(f"종료 값: ").strip()
                self.config['end'] = int(val)
            elif choice == 3:
                val = input(f"지연 (ms): ").strip()
                self.config['delay'] = int(val)
            elif choice == 4:
                val = input(f"모드 (normal/recovery/debug): ").strip()
                self.config['mode'] = val

            print(f"{Colors.GREEN}✅ 설정이 저장되었습니다.{Colors.NC}")

        except (ValueError, KeyboardInterrupt):
            print(f"{Colors.RED}❌ 오류 발생{Colors.NC}")

        input(f"\n{Colors.YELLOW}엔터를 눌러 계속...{Colors.NC}")

    def help_menu(self):
        """도움말 메뉴"""
        self.print_header()
        print(f"{Colors.BLUE}ℹ️  Help{Colors.NC}\n")

        help_text = """
Direct Attack (직접 공격):
  Mac의 USB를 통해 iPhone을 직접 제어합니다.
  - 가장 빠른 방식 (~25분)
  - iPhone을 USB로 연결 필요

BadUSB (Flipper Zero):
  Flipper Zero로 실행할 DuckyScript를 생성합니다.
  - 무선 공격 가능
  - 초기화 화면에서도 작동

Simulation (시뮬레이션):
  실제 공격 없이 스크립트를 검증합니다.
  - 안전한 테스트
  - 시간 예측

Wordlist Manager:
  공격에 사용할 암호 목록을 관리합니다.
  - 항목 추가/제거
  - 파일 로드/내보내기

Device Info:
  연결된 iPhone의 정보를 표시합니다.
  - 연결 상태 확인
  - 기기 정보 조회

Statistics:
  공격 예상 시간 등의 통계를 표시합니다.
        """

        print(help_text)
        input(f"\n{Colors.YELLOW}엔터를 눌러 계속...{Colors.NC}")

def main():
    try:
        app = ScreenBreaker()
        app.main_menu()
    except KeyboardInterrupt:
        print(f"\n{Colors.CYAN}프로그램을 종료합니다. 감사합니다!{Colors.NC}")
        sys.exit(0)
    except Exception as e:
        print(f"\n{Colors.RED}❌ 오류: {e}{Colors.NC}")
        sys.exit(1)

if __name__ == "__main__":
    main()
