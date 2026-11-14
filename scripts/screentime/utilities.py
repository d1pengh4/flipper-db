#!/usr/bin/env python3
"""
Utility functions for Screen Time brute force attack
Includes: device detection, port scanning, configuration
"""

import sys
import subprocess
from typing import List, Optional
import platform


class PortScanner:
    """Detect available serial ports for Flipper Zero"""

    @staticmethod
    def get_available_ports() -> List[str]:
        """Get list of available serial ports"""
        ports = []
        system = platform.system()

        if system == "Linux":
            ports = PortScanner._scan_linux()
        elif system == "Darwin":  # macOS
            ports = PortScanner._scan_macos()
        elif system == "Windows":
            ports = PortScanner._scan_windows()

        return ports

    @staticmethod
    def _scan_linux() -> List[str]:
        """Scan Linux for serial ports"""
        try:
            result = subprocess.run(
                ["ls", "/dev/tty*"],
                capture_output=True,
                text=True
            )
            ports = [p for p in result.stdout.split("\n") if p and "USB" in p or "ACM" in p]
            return ports or ["/dev/ttyUSB0"]
        except:
            return ["/dev/ttyUSB0"]

    @staticmethod
    def _scan_macos() -> List[str]:
        """Scan macOS for serial ports"""
        try:
            result = subprocess.run(
                ["ls", "/dev/tty.*"],
                capture_output=True,
                text=True
            )
            ports = result.stdout.split("\n")
            return [p for p in ports if p and "usb" in p.lower()]
        except:
            return ["/dev/tty.usbserial-*"]

    @staticmethod
    def _scan_windows() -> List[str]:
        """Scan Windows for serial ports"""
        try:
            result = subprocess.run(
                ["wmic", "logicaldisk", "get", "name"],
                capture_output=True,
                text=True
            )
            # Windows: COM3, COM4, etc.
            return [f"COM{i}" for i in range(1, 10)]
        except:
            return ["COM3"]

    @staticmethod
    def print_available_ports() -> None:
        """Print available ports for user selection"""
        ports = PortScanner.get_available_ports()

        print("Available Serial Ports:")
        print("-" * 40)
        for i, port in enumerate(ports, 1):
            print(f"  {i}. {port}")
        print()


class Config:
    """Configuration management"""

    DEFAULT_CONFIG = {
        "port": "/dev/ttyUSB0",
        "baudrate": 230400,
        "delay_per_attempt": 0.15,
        "max_attempts": 10000,
        "enable_progress_saving": True,
        "resume_on_restart": True,
        "verbose": True,
    }

    @staticmethod
    def create_default_config() -> None:
        """Create default configuration file"""
        import json

        with open("config.json", "w") as f:
            json.dump(Config.DEFAULT_CONFIG, f, indent=2)
        print("✓ Created config.json with default settings")

    @staticmethod
    def load_config(filename: str = "config.json") -> dict:
        """Load configuration from file"""
        import json

        try:
            with open(filename, "r") as f:
                return json.load(f)
        except FileNotFoundError:
            print(f"Warning: {filename} not found, using defaults")
            return Config.DEFAULT_CONFIG.copy()
        except Exception as e:
            print(f"Error loading config: {e}")
            return Config.DEFAULT_CONFIG.copy()


class PasswordValidator:
    """Validate passcode format"""

    @staticmethod
    def is_valid_passcode(passcode: str) -> bool:
        """Check if passcode is valid 4-digit format"""
        if not isinstance(passcode, str):
            return False
        if len(passcode) != 4:
            return False
        return passcode.isdigit()

    @staticmethod
    def format_passcode(num: int) -> str:
        """Convert number to 4-digit passcode string"""
        if not 0 <= num <= 9999:
            raise ValueError("Passcode must be between 0000-9999")
        return f"{num:04d}"


class PerformanceOptimizer:
    """Optimize attack performance"""

    @staticmethod
    def calculate_optimal_delay(target_duration_minutes: int = 20) -> float:
        """
        Calculate optimal delay between attempts

        Args:
            target_duration_minutes: Target total time for worst-case scenario

        Returns:
            Recommended delay in seconds
        """
        target_seconds = target_duration_minutes * 60
        total_attempts = 10000

        return target_seconds / total_attempts

    @staticmethod
    def estimate_time_needed(delay: float, num_attempts: int = 10000) -> dict:
        """Estimate time needed for brute force"""
        seconds = delay * num_attempts

        return {
            "seconds": seconds,
            "minutes": seconds / 60,
            "hours": seconds / 3600,
            "days": seconds / 86400,
        }

    @staticmethod
    def print_performance_info(delay: float) -> None:
        """Print performance information"""
        estimate = PerformanceOptimizer.estimate_time_needed(delay)

        print("\nPerformance Estimate:")
        print(f"  Delay per attempt: {delay*1000:.0f}ms")
        print(f"  Speed: {1/delay:.1f} attempts/second")
        print(f"  Worst case (10,000 attempts):")
        print(f"    - {estimate['minutes']:.1f} minutes")
        print(f"    - {estimate['hours']:.2f} hours")
        print(f"  Average case (5,000 attempts):")
        print(f"    - {estimate['minutes']/2:.1f} minutes")
        print(f"    - {estimate['hours']/2:.2f} hours")


class ProtocolDebugger:
    """Debug communication protocol"""

    @staticmethod
    def test_connection(port: str, baudrate: int = 230400) -> bool:
        """Test connection to Flipper Zero"""
        try:
            import serial

            serial_conn = serial.Serial(port, baudrate, timeout=1)

            # Send test command
            serial_conn.write(b"info\r\n")
            response = serial_conn.readline().decode().strip()

            serial_conn.close()

            if response:
                print(f"✓ Connection successful")
                print(f"  Response: {response}")
                return True
            else:
                print(f"✗ No response from device")
                return False

        except Exception as e:
            print(f"✗ Connection failed: {e}")
            return False

    @staticmethod
    def log_commands(commands: List[str]) -> None:
        """Log and validate commands"""
        print("\nCommand Log:")
        print("-" * 60)
        for i, cmd in enumerate(commands, 1):
            print(f"{i:3d}. {cmd}")


class Statistics:
    """Statistics and analysis tools"""

    @staticmethod
    def calculate_success_probability(attempts: int, total: int = 10000) -> float:
        """Calculate probability of success after N attempts"""
        return (attempts / total) * 100

    @staticmethod
    def print_statistics() -> None:
        """Print detailed statistics"""
        print("\n" + "="*60)
        print("Screen Time Brute Force Statistics")
        print("="*60)

        print("\nPassword Space:")
        print(f"  Total combinations: 10,000 (0000-9999)")
        print(f"  Average attempts needed: 5,000 (50% of total)")
        print(f"  Worst case: 10,000 attempts")
        print(f"  Best case: 1 attempt")

        print("\nTime Analysis (by speed):")
        delays = [(50, "50ms (Fast)"), (100, "100ms (Normal)"), (150, "150ms (Default)")]

        for delay_ms, label in delays:
            delay = delay_ms / 1000
            seconds = delay * 10000

            print(f"\n  {label}:")
            print(f"    Worst: {seconds/60:.1f} minutes ({seconds/3600:.2f} hours)")
            print(f"    Avg:   {seconds/120:.1f} minutes ({seconds/7200:.2f} hours)")

        print("\n" + "="*60)


def main():
    """Utility script main menu"""
    while True:
        print("\n" + "="*60)
        print("Screen Time Brute Force - Utilities")
        print("="*60)
        print("\n1. Scan for Flipper Zero ports")
        print("2. Test connection")
        print("3. Create default configuration")
        print("4. Show performance estimates")
        print("5. Show statistics")
        print("6. Exit")
        print()

        choice = input("Select option (1-6): ").strip()

        if choice == "1":
            PortScanner.print_available_ports()

        elif choice == "2":
            ports = PortScanner.get_available_ports()
            if ports:
                port = ports[0]
                print(f"\nTesting port: {port}")
                ProtocolDebugger.test_connection(port)
            else:
                print("No ports found")

        elif choice == "3":
            Config.create_default_config()

        elif choice == "4":
            PerformanceOptimizer.print_performance_info(0.15)

        elif choice == "5":
            Statistics.print_statistics()

        elif choice == "6":
            print("Exiting...")
            break

        else:
            print("Invalid option")


if __name__ == "__main__":
    main()
