#!/usr/bin/env python3
"""
Test script for leave functionality
"""
import json
import os
import tempfile
import shutil
from leave import load_leaves, save_leaves, validate_hours

def test_leave_functionality():
    """Test the leave management functionality"""
    print("=== Testing Leave Functionality ===")
    
    # Test validate_hours function
    print("\n1. Testing validate_hours function:")
    
    # Valid cases
    valid_cases = ["0.5", "1", "1.5", "2", "4", "8"]
    for case in valid_cases:
        is_valid, result = validate_hours(case)
        assert is_valid, f"Expected {case} to be valid"
        print(f"✅ {case} -> {result} (valid)")
    
    # Invalid cases
    invalid_cases = ["0.3", "1.2", "-1", "abc", "2.7"]
    for case in invalid_cases:
        is_valid, result = validate_hours(case)
        assert not is_valid, f"Expected {case} to be invalid"
        print(f"❌ {case} -> {result} (invalid)")
    
    # Test load/save functions with temporary directory
    print("\n2. Testing load/save functions:")
    
    # Create temporary directory
    temp_dir = tempfile.mkdtemp()
    temp_leaves_file = os.path.join(temp_dir, "leaves.json")
    
    # Backup original conf_leaves_path
    import leave
    original_path = leave.conf_leaves_path
    leave.conf_leaves_path = temp_leaves_file
    
    try:
        # Test loading empty file
        leaves = load_leaves()
        assert leaves == {}, "Empty file should return empty dict"
        print("✅ Load empty leaves file")
        
        # Test saving and loading data
        test_data = {
            "06/25": 4.0,
            "06/26": 0.5,
            "06/27": 8.0
        }
        
        save_leaves(test_data)
        print("✅ Save leaves data")
        
        loaded_data = load_leaves()
        assert loaded_data == test_data, "Loaded data should match saved data"
        print("✅ Load saved leaves data")
        
        # Test updating existing data
        test_data["06/28"] = 2.0
        save_leaves(test_data)
        loaded_data = load_leaves()
        assert loaded_data == test_data, "Updated data should match"
        print("✅ Update leaves data")
        
    finally:
        # Restore original path and cleanup
        leave.conf_leaves_path = original_path
        shutil.rmtree(temp_dir)
    
    print("\n✅ All tests passed! Leave functionality is working correctly.")

if __name__ == "__main__":
    test_leave_functionality()
