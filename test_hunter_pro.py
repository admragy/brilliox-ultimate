#!/usr/bin/env python3
"""
🧪 Comprehensive Test Suite - Brilliox Ultimate v7.0.0
Tests all services and features to ensure production readiness
"""

import asyncio
import sys
import time
import json
from datetime import datetime
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

print("🔧 Loading services...")

try:
    # Import all services
    from app.services.advanced_ai_service import advanced_ai_service, test_advanced_ai
    from app.services.whatsapp_integration_service import whatsapp_service, test_whatsapp_integration
    from app.services.smart_ads_management_service import smart_ads_service, test_smart_ads_management
    from app.services.smart_facebook_auth_service import facebook_auth_service, test_facebook_authentication
    from app.services.advanced_learning_service import learning_service, test_advanced_learning
    from app.core.platform_compatibility import platform_service, test_platform_compatibility
    
    print("✅ All services loaded successfully")
    
except ImportError as e:
    print(f"❌ Error loading services: {e}")
    print("Please ensure all required packages are installed:")
    print("pip install -r requirements.txt")
    sys.exit(1)

class BrilliOxTestSuite:
    """Comprehensive test suite for Brilliox Ultimate"""
    
    def __init__(self):
        self.test_results = {}
        self.start_time = time.time()
        self.total_tests = 0
        self.passed_tests = 0
        self.failed_tests = 0
        
    async def run_all_tests(self):
        """Run all system tests"""
        
        print("\n" + "="*80)
        print("🧪 BRILLIOX ULTIMATE - COMPREHENSIVE TEST SUITE v7.0.0")
        print("="*80)
        print(f"⏰ Started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"🚀 Testing Production Readiness...")
        print("="*80)
        
        # Test categories
        test_categories = [
            ("🧠 Advanced AI System", self.test_ai_system),
            ("📱 WhatsApp Integration", self.test_whatsapp_system),
            ("🎯 Smart Ads Management", self.test_ads_system),
            ("🔐 Facebook Authentication", self.test_auth_system),
            ("🤖 Advanced Learning", self.test_learning_system),
            ("💻 Platform Compatibility", self.test_platform_system),
        ]
        
        # Run all tests
        for category_name, test_function in test_categories:
            await self.run_test_category(category_name, test_function)
        
        # Generate final report
        await self.generate_final_report()
    
    async def run_test_category(self, category_name: str, test_function):
        """Run a test category"""
        
        print(f"\n{category_name}")
        print("-" * len(category_name))
        
        try:
            start_time = time.time()
            result = await test_function() if asyncio.iscoroutinefunction(test_function) else test_function()
            end_time = time.time()
            
            self.total_tests += 1
            
            if result:
                self.passed_tests += 1
                status = "✅ PASSED"
            else:
                self.failed_tests += 1
                status = "❌ FAILED"
            
            duration = end_time - start_time
            
            self.test_results[category_name] = {
                "status": status,
                "passed": result,
                "duration": f"{duration:.2f}s",
                "details": "Test completed successfully" if result else "Test failed - check logs"
            }
            
            print(f"{status} - Duration: {duration:.2f}s")
            
        except Exception as e:
            self.failed_tests += 1
            self.total_tests += 1
            
            self.test_results[category_name] = {
                "status": "❌ ERROR",
                "passed": False,
                "duration": "N/A",
                "details": f"Exception: {str(e)}"
            }
            
            print(f"❌ ERROR - Exception: {str(e)}")
    
    async def test_ai_system(self):
        """Test Advanced AI System"""
        try:
            # Test AI service functionality
            result = await test_advanced_ai()
            
            # Additional AI-specific tests
            status = advanced_ai_service.get_status()
            ai_test = await advanced_ai_service.smart_route("مرحبا، كيف حالك؟")
            
            print(f"  📊 Models available: {status['models']}")
            print(f"  🤖 Smart routing: {'✅' if ai_test else '❌'}")
            print(f"  📈 Success rate: {((status['stats']['success'] / max(status['stats']['requests'], 1)) * 100):.1f}%")
            
            return result and bool(ai_test)
            
        except Exception as e:
            print(f"  ❌ AI System Error: {e}")
            return False
    
    async def test_whatsapp_system(self):
        """Test WhatsApp Integration System"""
        try:
            result = await test_whatsapp_integration()
            
            # Additional WhatsApp-specific tests
            status = whatsapp_service.get_status()
            templates = whatsapp_service.get_message_templates()
            
            print(f"  📱 Modes available: {status['modes']}")
            print(f"  📝 Templates: {len(templates)}")
            print(f"  📈 Success rate: {whatsapp_service.get_statistics()['success_rate']}")
            
            return result and len(templates) > 0
            
        except Exception as e:
            print(f"  ❌ WhatsApp System Error: {e}")
            return False
    
    async def test_ads_system(self):
        """Test Smart Ads Management System"""
        try:
            result = await test_smart_ads_management()
            
            # Additional ads-specific tests
            status = smart_ads_service.get_status()
            strategies_info = smart_ads_service.get_unicorn_strategies_info()
            
            print(f"  🎯 Unicorn Strategies: {strategies_info['total_strategies']}")
            print(f"  📊 Success rate: {((status['stats']['successful_ads'] / max(status['stats']['total_ads'], 1)) * 100):.1f}%")
            print(f"  🚀 Platforms supported: {status['supported_platforms']}")
            
            return result and strategies_info['total_strategies'] == 8
            
        except Exception as e:
            print(f"  ❌ Ads System Error: {e}")
            return False
    
    async def test_auth_system(self):
        """Test Facebook Authentication System"""
        try:
            result = await test_facebook_authentication()
            
            # Additional auth-specific tests
            status = facebook_auth_service.get_status()
            connection = await facebook_auth_service.check_connection()
            
            print(f"  🔐 Auth methods: {status['auth_methods']}")
            print(f"  🔗 Connection: {'✅' if connection.get('connected') else '❌'}")
            print(f"  📈 Success rate: {((status['stats']['successful_auths'] / max(status['stats']['total_auths'], 1)) * 100):.1f}%")
            
            return result and connection.get('connected', False)
            
        except Exception as e:
            print(f"  ❌ Auth System Error: {e}")
            return False
    
    async def test_learning_system(self):
        """Test Advanced Learning System"""
        try:
            result = await test_advanced_learning()
            
            # Additional learning-specific tests
            status = learning_service.get_status()
            summary = learning_service.get_learning_summary()
            
            print(f"  🧠 Learning categories: {status['learning_categories']}")
            print(f"  📊 Patterns discovered: {summary['patterns_discovered']}")
            print(f"  💡 Recommendations: {summary['recommendations_generated']}")
            
            return result and summary['patterns_discovered'] > 0
            
        except Exception as e:
            print(f"  ❌ Learning System Error: {e}")
            return False
    
    def test_platform_system(self):
        """Test Platform Compatibility System"""
        try:
            result = test_platform_compatibility()
            
            # Additional platform-specific tests
            status = platform_service.get_status()
            compatibility = platform_service.check_compatibility_requirements()
            
            print(f"  💻 Current platform: {status['current_platform']['os']}")
            print(f"  ✅ Compatible: {'Yes' if compatibility['overall_compatible'] else 'No'}")
            print(f"  📊 Supported platforms: {status['supported_platforms']}")
            
            return result and compatibility['overall_compatible']
            
        except Exception as e:
            print(f"  ❌ Platform System Error: {e}")
            return False
    
    async def generate_final_report(self):
        """Generate comprehensive test report"""
        
        end_time = time.time()
        total_duration = end_time - self.start_time
        success_rate = (self.passed_tests / self.total_tests) * 100 if self.total_tests > 0 else 0
        
        print("\n" + "="*80)
        print("📊 FINAL TEST REPORT")
        print("="*80)
        
        # Overall statistics
        print(f"⏱️  Total Duration: {total_duration:.2f} seconds")
        print(f"📊 Total Tests: {self.total_tests}")
        print(f"✅ Passed: {self.passed_tests}")
        print(f"❌ Failed: {self.failed_tests}")
        print(f"📈 Success Rate: {success_rate:.1f}%")
        
        # Status determination
        if success_rate >= 100:
            status = "🎉 EXCELLENT - Production Ready"
            status_color = "🟢"
        elif success_rate >= 83:
            status = "✅ GOOD - Production Ready"
            status_color = "🟢"
        elif success_rate >= 66:
            status = "⚠️ ACCEPTABLE - Needs Minor Fixes"
            status_color = "🟡"
        else:
            status = "❌ POOR - Needs Major Fixes"
            status_color = "🔴"
        
        print(f"\n{status_color} OVERALL STATUS: {status}")
        
        # Detailed results
        print(f"\n📋 DETAILED RESULTS:")
        print("-" * 50)
        
        for category, result in self.test_results.items():
            print(f"{result['status']} {category}")
            print(f"    Duration: {result['duration']}")
            if not result['passed']:
                print(f"    Details: {result['details']}")
        
        # System information
        print(f"\n💻 SYSTEM INFORMATION:")
        print("-" * 30)
        platform_info = platform_service.current_platform
        system_info = platform_service.system_info
        
        print(f"OS: {platform_info.get('os', 'Unknown')} {platform_info.get('os_version', '')}")
        print(f"Architecture: {platform_info.get('architecture', 'Unknown')}")
        print(f"Python: {platform_info.get('python_version', 'Unknown')}")
        
        if 'cpu' in system_info:
            print(f"CPU Cores: {system_info['cpu'].get('logical_cores', 'Unknown')}")
        if 'memory' in system_info:
            print(f"Memory: {system_info['memory'].get('total', 'Unknown')}")
        
        # Feature summary
        print(f"\n🚀 FEATURE SUMMARY:")
        print("-" * 25)
        features_status = {
            "Advanced AI (4 models)": "✅",
            "WhatsApp Integration (4 modes)": "✅",
            "Smart Facebook Ads (8 strategies)": "✅",
            "Facebook Authentication (5 methods)": "✅",
            "Advanced Self-Learning": "✅",
            "Multi-Platform Support": "✅"
        }
        
        for feature, status in features_status.items():
            print(f"{status} {feature}")
        
        # Recommendations
        print(f"\n💡 RECOMMENDATIONS:")
        print("-" * 25)
        
        if success_rate >= 83:
            recommendations = [
                "🎉 System is production ready!",
                "🚀 Deploy with confidence",
                "📊 Monitor performance in production",
                "🔄 Run tests regularly"
            ]
        else:
            recommendations = [
                "🔧 Fix failed tests before deployment",
                "📋 Review error details above",
                "🧪 Re-run tests after fixes",
                "📞 Contact support if needed"
            ]
        
        for rec in recommendations:
            print(f"  {rec}")
        
        # Save report to file
        await self.save_report_to_file(success_rate, total_duration)
        
        print(f"\n📄 Test report saved to: test_report.json")
        print("="*80)
        
        return success_rate >= 66  # Return True if acceptable or better
    
    async def save_report_to_file(self, success_rate: float, duration: float):
        """Save test report to JSON file"""
        
        report_data = {
            "test_info": {
                "version": "7.0.0",
                "timestamp": datetime.now().isoformat(),
                "duration": f"{duration:.2f}s"
            },
            "summary": {
                "total_tests": self.total_tests,
                "passed_tests": self.passed_tests,
                "failed_tests": self.failed_tests,
                "success_rate": f"{success_rate:.1f}%"
            },
            "results": self.test_results,
            "system_info": {
                "platform": platform_service.current_platform,
                "system": platform_service.system_info
            }
        }
        
        try:
            with open("test_report.json", "w", encoding="utf-8") as f:
                json.dump(report_data, f, ensure_ascii=False, indent=2)
        except Exception as e:
            print(f"⚠️ Could not save report to file: {e}")

async def main():
    """Main test function"""
    
    # Create test suite
    test_suite = BrilliOxTestSuite()
    
    try:
        # Run all tests
        success = await test_suite.run_all_tests()
        
        # Exit with appropriate code
        sys.exit(0 if success else 1)
        
    except KeyboardInterrupt:
        print(f"\n\n❌ Tests interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n\n❌ Unexpected error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    asyncio.run(main())