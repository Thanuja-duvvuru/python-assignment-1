def process_purchase(file_name):
    try:
        
        file = open(file_name, "r")
        lines = file.readlines()
        file.close()

        total_amount = 0       
        paid_items = 0         
        free_items = 0         
        discount = 0          

       
        for line in lines:
            line = line.strip()

            if line == "":
                continue  
            parts = line.split()

           
            value = parts[-1]
            name = " ".join(parts[:-1])

            
            if name.lower() == "discount":
                discount = float(value)
                continue

        
            if value.lower() == "free":
                free_items += 1
                continue

            
            total_amount += float(value)
            paid_items += 1

        final_amount = total_amount - discount

        
        print("\nProcessing:", file_name)
        print("Number of items purchased:", paid_items)
        print("Number of free items:", free_items)
        print("Amount to pay:", total_amount)
        print("Discount given:", discount)
        print("Final amount paid:", final_amount)