# Import necessary libraries
import json
import os
import datetime

conf_leaves_path = "conf/leaves.json"

def load_leaves():
    """Load existing leaves data"""
    if os.path.exists(conf_leaves_path):
        with open(conf_leaves_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    return {}

def save_leaves(leaves_data):
    """Save leaves data to file"""
    with open(conf_leaves_path, 'w', encoding='utf-8') as f:
        json.dump(leaves_data, f, ensure_ascii=False, indent=4)

def validate_hours(hours_str):
    """Validate that hours is a multiple of 0.5"""
    try:
        hours = float(hours_str)
        if hours < 0:
            return False, "工時不能為負數"
        if (hours * 2) % 1 != 0:  # Check if it's multiple of 0.5
            return False, "工時必須是 0.5 的倍數 (例如: 0.5, 1, 1.5, 2, ...)"
        return True, hours
    except ValueError:
        return False, "請輸入有效的數字"

def main():
    print("=== Flyday 請假管理 ===")
    
    # Get current date for default
    current_date = datetime.datetime.today()
    formatted_date = current_date.strftime('%m/%d')
    
    # Prompt for date
    date_input = input(f"請輸入請假日期（MM/DD）（預設：{formatted_date}）：") or formatted_date
    
    # Validate date format
    try:
        datetime.datetime.strptime(f"2024/{date_input}", "%Y/%m/%d")
    except ValueError:
        print("❌ 日期格式錯誤，請使用 MM/DD 格式")
        return
    
    # Prompt for leave hours
    while True:
        hours_input = input("請輸入請假工時（必須是 0.5 的倍數）：")
        is_valid, result = validate_hours(hours_input)
        
        if is_valid:
            leave_hours = result
            break
        else:
            print(f"❌ {result}")
    
    # Load existing leaves
    leaves_data = load_leaves()
    
    # Check if date already exists
    if date_input in leaves_data:
        existing_hours = leaves_data[date_input]
        print(f"⚠️  {date_input} 已有請假記錄：{existing_hours} 小時")
        overwrite = input("是否要覆蓋現有記錄？(y/N)：").lower()
        if overwrite != 'y':
            print("❌ 操作已取消")
            return
    
    # Update leaves data
    leaves_data[date_input] = leave_hours
    
    # Save to file
    try:
        save_leaves(leaves_data)
        print(f"✅ 請假記錄已儲存：{date_input} - {leave_hours} 小時")
        
        # Show current leaves summary
        print("\n=== 目前請假記錄 ===")
        for date, hours in sorted(leaves_data.items()):
            print(f"{date}: {hours} 小時")
            
    except Exception as e:
        print(f"❌ 儲存失敗：{e}")

if __name__ == "__main__":
    main()
