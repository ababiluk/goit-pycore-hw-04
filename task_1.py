def total_salary(path):
    total = 0
    count = 0
    
    try:
        with open(path, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()
                if line:
                    parts = line.split(",")
                    if len(parts) == 2:
                        salary = int(parts[1])
                        total += salary
                        count += 1
        
        if count == 0:
            return 0, 0
            
        average = total / count
        return total, average
        
    except FileNotFoundError:
        return 0, 0
    except Exception:
        return 0, 0

total, average = total_salary("salary_file.txt")
print(f"Загальна сума заробітної плати: {total}, Середня заробітна плата: {average}")