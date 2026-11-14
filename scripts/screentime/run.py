#!/usr/bin/env python3
"""
Main launcher for Screen Time Brute Force Tool
Provides menu-driven interface for selecting attack mode
"""

import sys
import subprocess
import os
from pathlib import Path


class Menu:
    """Interactive menu system"""

    @staticmethod
    def print_banner():
        """Print ASCII banner"""
        print("\n")
        print("╔══════════════════════════════════════════════════════════╗")
        print("║   iPhone Screen Time Brute Force - Flipper Zero Tool    ║")
        print("║                                                          ║")
        print("║   ⚠️  For authorized recovery use only                   ║")
        print("╚══════════════════════════════════════════════════════════╝")
        print()

    @staticmethod
    def print_main_menu():
        """Display main menu options"""
        print("Select Attack Mode:")
        print("-" * 60)
        print("1. Standard Attack (Fast & Simple)")
        print("   ├─ Default settings")
        print("   ├─ 150ms delay per attempt")
        print("   └─ ~25 minutes worst case")
        print()
        print("2. Advanced Attack (Full Features)")
        print("   ├─ Progress saving & resume")
        print("   ├─ Statistics tracking")
        print("   └─ Customizable delay")
        print()
        print("3. Quick Utilities")
        print("   ├─ Device detection")
        print("   ├─ Connection testing")
        print("   ├─ Performance analysis")
        print("   └─ Statistics display")
        print()
        print("4. Configuration")
        print("   ├─ Edit settings")
        print("   ├─ Port selection")
        print("   └─ Optimization")
        print()
        print("5. Documentation")
        print("   ├─ View README")
        print("   ├─ Troubleshooting")
        print("   └─ Technical info")
        print()
        print("0. Exit")
        print("-" * 60)

    @staticmethod
    def run_attack_standard():
        """Run standard attack"""
        print("\n" + "="*60)
        print("Standard Attack Mode - Starting...")
        print("="*60 + "\n")

        try:
            subprocess.run([sys.executable, "screentime_bruteforce.py"], check=True)
        except subprocess.CalledProcessError:
            print("✗ Attack failed or was interrupted")
        except FileNotFoundError:
            print("✗ screentime_bruteforce.py not found")

    @staticmethod
    def run_attack_advanced():
        """Run advanced attack"""
        print("\n" + "="*60)
        print("Advanced Attack Mode - Starting...")
        print("="*60 + "\n")

        print("Options:")
        print("  1. New attack")
        print("  2. Resume previous attack")
        print()

        choice = input("Select (1-2): ").strip()

        args = [sys.executable, "advanced_screentime_breaker.py"]

        if choice == "2":
            args.append("--resume")

        try:
            subprocess.run(args, check=True)
        except subprocess.CalledProcessError:
            print("✗ Attack failed or was interrupted")
        except FileNotFoundError:
            print("✗ advanced_screentime_breaker.py not found")

    @staticmethod
    def run_utilities():
        """Run utilities menu"""
        try:
            subprocess.run([sys.executable, "utilities.py"], check=True)
        except subprocess.CalledProcessError:
            pass
        except FileNotFoundError:
            print("✗ utilities.py not found")

    @staticmethod
    def show_configuration():
        """Show configuration menu"""
        print("\n" + "="*60)
        print("Configuration Menu")
        print("="*60 + "\n")

        print("1. Edit config.json")
        print("2. Detect Flipper Zero port")
        print("3. Optimize delay settings")
        print("4. View current settings")
        print("0. Back")
        print()

        choice = input("Select option: ").strip()

        if choice == "1":
            os.system("nano config.json" if os.name != "nt" else "notepad config.json")

        elif choice == "2":
            from utilities import PortScanner
            PortScanner.print_available_ports()

        elif choice == "3":
            from utilities import PerformanceOptimizer

            try:
                minutes = int(input("Target time (minutes): "))
                delay = PerformanceOptimizer.calculate_optimal_delay(minutes)
                print(f"\nRecommended delay: {delay:.4f} seconds ({delay*1000:.1f}ms)")
                PerformanceOptimizer.print_performance_info(delay)
            except ValueError:
                print("Invalid input")

        elif choice == "4":
            try:
                with open("config.json", "r") as f:
                    print(f.read())
            except FileNotFoundError:
                print("config.json not found")

    @staticmethod
    def show_documentation():
        """Show documentation menu"""
        print("\n" + "="*60)
        print("Documentation")
        print("="*60 + "\n")

        print("1. View README")
        print("2. Quick Start Guide")
        print("3. Troubleshooting")
        print("4. Technical Details")
        print("0. Back")
        print()

        choice = input("Select option: ").strip()

        if choice == "1":
            try:
                with open("README.md", "r") as f:
                    print(f.read())
                input("\nPress Enter to continue...")
            except FileNotFoundError:
                print("README.md not found")

        elif choice == "2":
            Menu.show_quickstart()

        elif choice == "3":
            Menu.show_troubleshooting()

        elif choice == "4":
            Menu.show_technical_details()

    @staticmethod
    def show_quickstart():
        """Show quick start guide"""
        print("\n" + "="*60)
        print("Quick Start Guide")
        print("="*60 + "\n")

        print("""
1. PREPARATION
   ├─ Connect Flipper Zero to computer via USB
   ├─ Ensure iPhone is nearby
   └─ Open Screen Time settings on iPhone

2. INSTALLATION
   ├─ pip install -r requirements.txt
   └─ Optional: python utilities.py (detect port)

3. BASIC ATTACK
   ├─ python screentime_bruteforce.py
   └─ Wait for result

4. ADVANCED OPTIONS
   ├─ python advanced_screentime_breaker.py
   ├─ python advanced_screentime_breaker.py --resume
   └─ python advanced_screentime_breaker.py --timing

5. OPTIMIZATION
   ├─ Adjust delay in config.json
   ├─ Lower delay = faster but may miss attempts
   └─ Higher delay = slower but more reliable
        """)
        input("Press Enter to continue...")

    @staticmethod
    def show_troubleshooting():
        """Show troubleshooting tips"""
        print("\n" + "="*60)
        print("Troubleshooting Guide")
        print("="*60 + "\n")

        print("""
ISSUE: "Cannot connect to Flipper Zero"
  → Check USB cable is connected
  → Verify port (use utilities.py to scan)
  → Install USB drivers if needed
  → On Windows, check Device Manager for COM port

ISSUE: "Brute force not working on iPhone"
  → Ensure Screen Time screen is visible
  → Check Flipper Zero is in range (~10m)
  → Verify passcode is 4 digits
  → Try with lower delay value

ISSUE: "Script crashes or stops"
  → Use advanced mode with --resume flag
  → Check connection stability
  → Try lower delay between attempts
  → Ensure pyserial is installed

ISSUE: "Too slow / taking too long"
  → Lower delay in config.json (try 0.10)
  → Use --delay parameter
  → Monitor CPU usage
  → Ensure no background processes

ISSUE: "Previous attack stats lost"
  → Check attack_stats.json file exists
  → Use --resume flag
  → If corrupted, delete and restart
        """)
        input("Press Enter to continue...")

    @staticmethod
    def show_technical_details():
        """Show technical information"""
        print("\n" + "="*60)
        print("Technical Details")
        print("="*60 + "\n")

        print("""
PROTOCOL INFORMATION
  ├─ Baudrate: 230400 bps
  ├─ Data bits: 8
  ├─ Stop bits: 1
  ├─ Parity: None
  └─ Flow control: None

ATTACK MECHANICS
  ├─ Passcode format: 0000-9999 (4 digits)
  ├─ Total combinations: 10,000
  ├─ Average attempts: 5,000
  ├─ No rate limiting on Screen Time
  └─ Instant response per attempt

FLIPPER ZERO CAPABILITIES
  ├─ Keyboard emulation
  ├─ 1-10m range (depends on environment)
  ├─ USB communication
  └─ Lua scripting support

TIMING EXAMPLES
  ├─ 150ms delay: ~25 min (worst case)
  ├─ 100ms delay: ~17 min (worst case)
  ├─ 50ms delay:  ~8 min (worst case)
  └─ Average:     Half of worst case

PASSCODE ENTRY SIMULATION
  1. Detect key press for each digit (0-9)
  2. 100ms delay between keypresses
  3. Press Enter to submit
  4. 500ms delay to check response
  5. Analyze success state
        """)
        input("Press Enter to continue...")


def main():
    """Main application loop"""
    os.system("clear" if os.name != "nt" else "cls")

    while True:
        try:
            Menu.print_banner()
            Menu.print_main_menu()

            choice = input("Select option (0-5): ").strip()

            if choice == "1":
                Menu.run_attack_standard()
            elif choice == "2":
                Menu.run_attack_advanced()
            elif choice == "3":
                Menu.run_utilities()
            elif choice == "4":
                Menu.show_configuration()
            elif choice == "5":
                Menu.show_documentation()
            elif choice == "0":
                print("\nExiting... Thank you for using Screen Time Brute Force Tool")
                break
            else:
                print("✗ Invalid option")

            input("\nPress Enter to continue...")
            os.system("clear" if os.name != "nt" else "cls")

        except KeyboardInterrupt:
            print("\n\nExiting...")
            break
        except Exception as e:
            print(f"Error: {e}")
            input("Press Enter to continue...")


if __name__ == "__main__":
    main()
