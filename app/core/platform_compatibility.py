"""
💻 Platform Compatibility Service - Brilliox Ultimate v7.0.0
Features: Auto-detection of OS/device/browser, system info, optimized settings
"""

import platform
import os
import sys
from typing import Dict, List, Optional, Any, Union
import psutil
import time

class PlatformCompatibilityService:
    """Multi-Platform Compatibility Service"""
    
    def __init__(self):
        self.name = "Platform Compatibility Service"
        self.version = "7.0.0"
        
        # Supported platforms
        self.supported_platforms = {
            "windows": {"versions": ["10", "11"], "architecture": ["x64", "x86"]},
            "macos": {"versions": ["10.15+"], "architecture": ["x64", "arm64"]},
            "linux": {"distributions": ["Ubuntu", "Debian", "CentOS", "Fedora"], "architecture": ["x64", "arm64"]},
            "docker": {"base_images": ["python:3.9", "ubuntu:20.04", "alpine:latest"]},
            "cloud": {"platforms": ["AWS", "Google Cloud", "Azure", "Railway", "Heroku"]},
            "raspberry_pi": {"models": ["3B+", "4B", "Zero W"], "os": ["Raspberry Pi OS"]}
        }
        
        # Current platform info
        self.current_platform = self._detect_platform()
        self.system_info = self._get_system_info()
        self.performance_metrics = {}
        
    def get_status(self) -> Dict[str, Any]:
        """Get service status"""
        return {
            "service": self.name,
            "version": self.version,
            "status": "active",
            "current_platform": self.current_platform,
            "supported_platforms": len(self.supported_platforms),
            "features": [
                "Auto Platform Detection",
                "System Information Gathering",
                "Performance Monitoring",
                "Optimized Configuration",
                "Cross-Platform Support",
                "Hardware Compatibility Check"
            ]
        }
    
    def _detect_platform(self) -> Dict[str, Any]:
        """Detect current platform and system details"""
        
        system = platform.system().lower()
        
        platform_info = {
            "os": system,
            "os_version": platform.version(),
            "architecture": platform.machine(),
            "processor": platform.processor(),
            "python_version": platform.python_version(),
            "hostname": platform.node(),
            "platform_details": platform.platform()
        }
        
        # Add specific platform details
        if system == "windows":
            platform_info["windows_version"] = platform.win32_ver()
        elif system == "darwin":  # macOS
            platform_info["macos_version"] = platform.mac_ver()
            platform_info["os"] = "macos"
        elif system == "linux":
            try:
                # Try to get distribution info
                with open('/etc/os-release', 'r') as f:
                    os_release = f.read()
                    for line in os_release.split('\n'):
                        if line.startswith('NAME='):
                            platform_info["distribution"] = line.split('=')[1].strip('"')
                            break
            except:
                platform_info["distribution"] = "Unknown Linux"
        
        return platform_info
    
    def _get_system_info(self) -> Dict[str, Any]:
        """Get detailed system information"""
        
        try:
            # CPU information
            cpu_info = {
                "cores": psutil.cpu_count(logical=False),
                "logical_cores": psutil.cpu_count(logical=True),
                "cpu_freq": psutil.cpu_freq()._asdict() if psutil.cpu_freq() else None,
                "cpu_percent": psutil.cpu_percent(interval=1)
            }
            
            # Memory information
            memory = psutil.virtual_memory()
            memory_info = {
                "total": self._bytes_to_gb(memory.total),
                "available": self._bytes_to_gb(memory.available),
                "used": self._bytes_to_gb(memory.used),
                "percentage": memory.percent
            }
            
            # Disk information
            disk = psutil.disk_usage('/')
            disk_info = {
                "total": self._bytes_to_gb(disk.total),
                "free": self._bytes_to_gb(disk.free),
                "used": self._bytes_to_gb(disk.used),
                "percentage": (disk.used / disk.total) * 100
            }
            
            # Network information
            network_info = {
                "interfaces": list(psutil.net_if_addrs().keys()),
                "stats": psutil.net_io_counters()._asdict()
            }
            
            return {
                "cpu": cpu_info,
                "memory": memory_info,
                "disk": disk_info,
                "network": network_info,
                "boot_time": psutil.boot_time()
            }
            
        except Exception as e:
            return {"error": f"Could not gather system info: {e}"}
    
    def _bytes_to_gb(self, bytes_value: int) -> str:
        """Convert bytes to GB"""
        return f"{bytes_value / (1024**3):.2f} GB"
    
    def is_platform_supported(self, platform_name: str = None) -> Dict[str, Any]:
        """Check if platform is supported"""
        
        if platform_name is None:
            platform_name = self.current_platform["os"]
        
        is_supported = platform_name.lower() in self.supported_platforms
        
        support_info = {
            "platform": platform_name,
            "supported": is_supported,
            "current_platform": self.current_platform["os"] == platform_name.lower()
        }
        
        if is_supported:
            support_info["details"] = self.supported_platforms[platform_name.lower()]
        
        return support_info
    
    def get_optimized_settings(self) -> Dict[str, Any]:
        """Get optimized settings for current platform"""
        
        settings = {
            "general": {
                "max_workers": min(self.system_info.get("cpu", {}).get("logical_cores", 4), 8),
                "memory_limit": "80%",
                "cache_size": "1GB"
            },
            "database": {
                "connection_pool_size": 5,
                "query_timeout": 30
            },
            "api": {
                "rate_limit": 1000,
                "timeout": 30
            }
        }
        
        # Platform-specific optimizations
        os_type = self.current_platform["os"]
        
        if os_type == "windows":
            settings["platform_specific"] = {
                "async_io": "asyncio",
                "file_system": "NTFS optimized",
                "process_priority": "normal"
            }
        elif os_type == "macos":
            settings["platform_specific"] = {
                "async_io": "kqueue",
                "file_system": "APFS optimized",
                "process_priority": "normal"
            }
        elif os_type == "linux":
            settings["platform_specific"] = {
                "async_io": "epoll",
                "file_system": "ext4 optimized",
                "process_priority": "normal"
            }
        
        # Memory-based optimizations
        memory_gb = float(self.system_info.get("memory", {}).get("total", "4.00 GB").split()[0])
        
        if memory_gb < 4:
            settings["memory_optimization"] = {
                "cache_size": "256MB",
                "max_workers": 2,
                "batch_size": 100
            }
        elif memory_gb < 8:
            settings["memory_optimization"] = {
                "cache_size": "512MB",
                "max_workers": 4,
                "batch_size": 500
            }
        else:
            settings["memory_optimization"] = {
                "cache_size": "1GB",
                "max_workers": 8,
                "batch_size": 1000
            }
        
        return settings
    
    def monitor_performance(self) -> Dict[str, Any]:
        """Monitor current system performance"""
        
        try:
            # Get current metrics
            cpu_percent = psutil.cpu_percent(interval=1)
            memory = psutil.virtual_memory()
            disk = psutil.disk_usage('/')
            
            # Store in performance metrics
            timestamp = time.time()
            self.performance_metrics[timestamp] = {
                "cpu_percent": cpu_percent,
                "memory_percent": memory.percent,
                "disk_percent": (disk.used / disk.total) * 100,
                "timestamp": timestamp
            }
            
            # Keep only last 10 measurements
            if len(self.performance_metrics) > 10:
                oldest_key = min(self.performance_metrics.keys())
                del self.performance_metrics[oldest_key]
            
            # Calculate performance status
            performance_status = self._calculate_performance_status(cpu_percent, memory.percent)
            
            return {
                "current": {
                    "cpu_percent": cpu_percent,
                    "memory_percent": memory.percent,
                    "disk_percent": (disk.used / disk.total) * 100
                },
                "status": performance_status,
                "recommendations": self._get_performance_recommendations(performance_status),
                "history": list(self.performance_metrics.values())[-5:]  # Last 5 measurements
            }
            
        except Exception as e:
            return {"error": f"Could not monitor performance: {e}"}
    
    def _calculate_performance_status(self, cpu_percent: float, memory_percent: float) -> str:
        """Calculate overall performance status"""
        
        if cpu_percent > 80 or memory_percent > 85:
            return "high_load"
        elif cpu_percent > 60 or memory_percent > 70:
            return "moderate_load"
        elif cpu_percent < 30 and memory_percent < 50:
            return "low_load"
        else:
            return "normal_load"
    
    def _get_performance_recommendations(self, status: str) -> List[str]:
        """Get performance recommendations based on current status"""
        
        recommendations = []
        
        if status == "high_load":
            recommendations.extend([
                "فكر في ترقية الهاردوير",
                "قم بإغلاق التطبيقات غير الضرورية",
                "تحقق من العمليات التي تستهلك موارد كثيرة"
            ])
        elif status == "moderate_load":
            recommendations.extend([
                "راقب استخدام الموارد",
                "قم بتحسين التطبيقات المفتوحة",
                "فكر في زيادة ذاكرة التخزين المؤقت"
            ])
        elif status == "low_load":
            recommendations.extend([
                "الأداء ممتاز - يمكن تشغيل مهام إضافية",
                "فكر في زيادة عدد العمليات المتوازية",
                "النظام جاهز للمهام المعقدة"
            ])
        else:
            recommendations.extend([
                "الأداء جيد - استمر كما أنت",
                "راقب الموارد بانتظام",
                "النظام يعمل بكفاءة"
            ])
        
        return recommendations
    
    def check_compatibility_requirements(self) -> Dict[str, Any]:
        """Check if system meets minimum requirements"""
        
        requirements = {
            "python_version": "3.9+",
            "memory_min": "2 GB",
            "disk_space_min": "1 GB",
            "cpu_cores_min": 2
        }
        
        compatibility_check = {}
        
        # Check Python version
        current_python = tuple(map(int, self.current_platform["python_version"].split('.')))
        required_python = (3, 9)
        compatibility_check["python"] = {
            "current": self.current_platform["python_version"],
            "required": "3.9+",
            "compatible": current_python >= required_python
        }
        
        # Check memory
        memory_gb = float(self.system_info.get("memory", {}).get("total", "0.00 GB").split()[0])
        compatibility_check["memory"] = {
            "current": f"{memory_gb:.1f} GB",
            "required": requirements["memory_min"],
            "compatible": memory_gb >= 2.0
        }
        
        # Check disk space
        disk_free_gb = float(self.system_info.get("disk", {}).get("free", "0.00 GB").split()[0])
        compatibility_check["disk_space"] = {
            "current": f"{disk_free_gb:.1f} GB free",
            "required": requirements["disk_space_min"],
            "compatible": disk_free_gb >= 1.0
        }
        
        # Check CPU cores
        cpu_cores = self.system_info.get("cpu", {}).get("cores", 1)
        compatibility_check["cpu_cores"] = {
            "current": cpu_cores,
            "required": requirements["cpu_cores_min"],
            "compatible": cpu_cores >= 2
        }
        
        # Overall compatibility
        overall_compatible = all(check["compatible"] for check in compatibility_check.values())
        
        return {
            "overall_compatible": overall_compatible,
            "requirements": requirements,
            "checks": compatibility_check,
            "recommendations": self._get_compatibility_recommendations(compatibility_check)
        }
    
    def _get_compatibility_recommendations(self, checks: Dict[str, Any]) -> List[str]:
        """Get recommendations for compatibility issues"""
        
        recommendations = []
        
        for component, check in checks.items():
            if not check["compatible"]:
                if component == "python":
                    recommendations.append(f"قم بترقية Python إلى {check['required']}")
                elif component == "memory":
                    recommendations.append(f"قم بزيادة الذاكرة إلى {check['required']} على الأقل")
                elif component == "disk_space":
                    recommendations.append(f"تأكد من توفر {check['required']} مساحة فارغة")
                elif component == "cpu_cores":
                    recommendations.append(f"يُنصح بـ {check['required']} نواة معالج على الأقل")
        
        if not recommendations:
            recommendations.append("النظام يلبي جميع المتطلبات - ممتاز!")
        
        return recommendations
    
    def get_deployment_recommendations(self) -> Dict[str, Any]:
        """Get deployment recommendations for current platform"""
        
        os_type = self.current_platform["os"]
        memory_gb = float(self.system_info.get("memory", {}).get("total", "4.00 GB").split()[0])
        
        recommendations = {
            "recommended_deployment": [],
            "environment_setup": [],
            "performance_tips": []
        }
        
        if os_type == "linux":
            recommendations["recommended_deployment"].extend([
                "Production ready - استخدم Docker للنشر",
                "مناسب للخوادم السحابية",
                "يدعم جميع ميزات النظام"
            ])
            recommendations["environment_setup"].extend([
                "sudo apt update && sudo apt install python3-pip",
                "pip install -r requirements.txt",
                "systemctl للإدارة كخدمة"
            ])
        elif os_type == "windows":
            recommendations["recommended_deployment"].extend([
                "مناسب للتطوير والاختبار",
                "استخدم virtual environment",
                "IIS أو Apache للنشر"
            ])
        elif os_type == "macos":
            recommendations["recommended_deployment"].extend([
                "ممتاز للتطوير",
                "استخدم Homebrew للإدارة",
                "Docker Desktop للحاويات"
            ])
        
        # Memory-based recommendations
        if memory_gb >= 8:
            recommendations["performance_tips"].extend([
                "يمكن تشغيل عدة instances",
                "استخدم Redis للتخزين المؤقت",
                "فعل الـ parallel processing"
            ])
        elif memory_gb >= 4:
            recommendations["performance_tips"].extend([
                "أداء جيد للاستخدام العادي",
                "راقب استخدام الذاكرة",
                "استخدم SQLite بدلاً من PostgreSQL"
            ])
        
        return recommendations

# Global service instance
platform_service = PlatformCompatibilityService()

# Test function
def test_platform_compatibility():
    """Test the Platform Compatibility Service"""
    print(f"\n🧪 Testing {platform_service.name}")
    
    # Test status
    status = platform_service.get_status()
    print(f"📊 Status: {status}")
    
    # Test platform detection
    print(f"\n💻 Current Platform:")
    print(f"  OS: {platform_service.current_platform['os']}")
    print(f"  Architecture: {platform_service.current_platform['architecture']}")
    print(f"  Python: {platform_service.current_platform['python_version']}")
    
    # Test system information
    print(f"\n📈 System Information:")
    if "cpu" in platform_service.system_info:
        cpu_info = platform_service.system_info["cpu"]
        print(f"  CPU Cores: {cpu_info.get('cores', 'N/A')}")
        print(f"  CPU Usage: {cpu_info.get('cpu_percent', 'N/A')}%")
    
    if "memory" in platform_service.system_info:
        memory_info = platform_service.system_info["memory"]
        print(f"  Total Memory: {memory_info.get('total', 'N/A')}")
        print(f"  Memory Usage: {memory_info.get('percentage', 'N/A')}%")
    
    # Test compatibility check
    print(f"\n✅ Compatibility Check:")
    compatibility = platform_service.check_compatibility_requirements()
    print(f"  Overall Compatible: {compatibility['overall_compatible']}")
    
    for component, check in compatibility["checks"].items():
        status_icon = "✅" if check["compatible"] else "❌"
        print(f"  {status_icon} {component}: {check['current']} (required: {check['required']})")
    
    # Test performance monitoring
    print(f"\n⚡ Performance Monitoring:")
    performance = platform_service.monitor_performance()
    if "current" in performance:
        current = performance["current"]
        print(f"  CPU: {current['cpu_percent']:.1f}%")
        print(f"  Memory: {current['memory_percent']:.1f}%")
        print(f"  Status: {performance['status']}")
    
    # Test optimized settings
    print(f"\n⚙️ Optimized Settings:")
    settings = platform_service.get_optimized_settings()
    if "general" in settings:
        general = settings["general"]
        print(f"  Max Workers: {general['max_workers']}")
        print(f"  Memory Limit: {general['memory_limit']}")
    
    return compatibility['overall_compatible']

if __name__ == "__main__":
    test_platform_compatibility()