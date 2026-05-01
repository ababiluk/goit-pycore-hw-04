def get_cats_info(path):
    cats_info = []
    
    try:
        with open(path, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()
                if line:
                    parts = line.split(",")
                    if len(parts) == 3:
                        cat_dict = {
                            "id": parts[0],
                            "name": parts[1],
                            "age": parts[2]
                        }
                        cats_info.append(cat_dict)
                        
        return cats_info
        
    except FileNotFoundError:
        return []
    except Exception:
        return []

cats_info = get_cats_info("cats_file.txt")
print(cats_info)