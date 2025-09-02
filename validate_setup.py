#!/usr/bin/env python3
"""
Simple validation script to check if the testing infrastructure is set up correctly.
This script can be run independently to verify the testing setup works.
"""

import os
import sys
import importlib.util

def test_directory_structure():
    """Test that testing directories exist."""
    required_dirs = [
        'tests',
        'tests/unit',
        'tests/integration'
    ]
    
    for dir_path in required_dirs:
        full_path = os.path.join(os.getcwd(), dir_path)
        if not os.path.exists(full_path):
            print(f"❌ Missing directory: {dir_path}")
            return False
        else:
            print(f"✅ Directory exists: {dir_path}")
    
    return True

def test_init_files():
    """Test that __init__.py files exist."""
    required_files = [
        'tests/__init__.py',
        'tests/unit/__init__.py',
        'tests/integration/__init__.py'
    ]
    
    for file_path in required_files:
        full_path = os.path.join(os.getcwd(), file_path)
        if not os.path.exists(full_path):
            print(f"❌ Missing file: {file_path}")
            return False
        else:
            print(f"✅ File exists: {file_path}")
    
    return True

def test_config_files():
    """Test that configuration files exist."""
    config_files = [
        'pyproject.toml',
        '.gitignore'
    ]
    
    for file_path in config_files:
        full_path = os.path.join(os.getcwd(), file_path)
        if not os.path.exists(full_path):
            print(f"❌ Missing file: {file_path}")
            return False
        else:
            print(f"✅ Config file exists: {file_path}")
    
    return True

def test_pyproject_content():
    """Test that pyproject.toml contains testing configuration."""
    pyproject_path = os.path.join(os.getcwd(), 'pyproject.toml')
    
    if not os.path.exists(pyproject_path):
        print("❌ pyproject.toml not found")
        return False
    
    with open(pyproject_path, 'r') as f:
        content = f.read()
    
    required_sections = [
        '[tool.pytest.ini_options]',
        '[tool.coverage.run]',
        '[tool.poetry.group.test.dependencies]'
    ]
    
    for section in required_sections:
        if section not in content:
            print(f"❌ Missing section in pyproject.toml: {section}")
            return False
        else:
            print(f"✅ Section found in pyproject.toml: {section}")
    
    return True

def test_test_files():
    """Test that test files exist."""
    test_files = [
        'tests/conftest.py',
        'tests/test_infrastructure.py',
        'tests/unit/test_sample_unit.py',
        'tests/integration/test_sample_integration.py'
    ]
    
    for file_path in test_files:
        full_path = os.path.join(os.getcwd(), file_path)
        if not os.path.exists(full_path):
            print(f"❌ Missing test file: {file_path}")
            return False
        else:
            print(f"✅ Test file exists: {file_path}")
    
    return True

def test_python_imports():
    """Test that we can import test-related modules."""
    test_modules = ['pytest', 'unittest']
    
    for module_name in test_modules:
        try:
            spec = importlib.util.find_spec(module_name)
            if spec is None:
                print(f"❌ Cannot find module: {module_name}")
                return False
            else:
                print(f"✅ Module available: {module_name}")
        except ImportError as e:
            print(f"❌ Error importing {module_name}: {e}")
            return False
    
    return True

def run_simple_test():
    """Run a simple test to verify basic functionality."""
    try:
        # Simple assertion test
        assert 1 + 1 == 2
        print("✅ Basic assertion test passed")
        
        # Test mock functionality
        from unittest.mock import Mock
        mock_obj = Mock()
        mock_obj.test_method.return_value = "test"
        assert mock_obj.test_method() == "test"
        print("✅ Mock functionality test passed")
        
        return True
    except Exception as e:
        print(f"❌ Simple test failed: {e}")
        return False

def main():
    """Run all validation tests."""
    print("🧪 Validating Python Testing Infrastructure Setup")
    print("=" * 50)
    
    tests = [
        ("Directory Structure", test_directory_structure),
        ("Init Files", test_init_files),
        ("Configuration Files", test_config_files),
        ("PyProject Content", test_pyproject_content),
        ("Test Files", test_test_files),
        ("Python Imports", test_python_imports),
        ("Simple Test", run_simple_test)
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        print(f"\n🔍 Running: {test_name}")
        if test_func():
            passed += 1
            print(f"✅ {test_name}: PASSED")
        else:
            print(f"❌ {test_name}: FAILED")
    
    print("\n" + "=" * 50)
    print(f"📊 Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! Testing infrastructure is set up correctly.")
        return True
    else:
        print("⚠️  Some tests failed. Check the output above for details.")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)