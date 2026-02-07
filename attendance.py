

total_classes = int(input("Enter total number of classes conducted: "))
attended_classes = int(input("Enter number of classes you attended: "))


if attended_classes > total_classes:
    print("❌ Attended classes cannot be more than total classes")
    exit()


current_percentage = (attended_classes / total_classes) * 100
print("\nCurrent attendance =", round(current_percentage, 2), "%")


if current_percentage >= 75:
    print("✅ You already have 75% or more attendance.")
else:
    
    needed_classes = 0

    while True:
        new_attended = attended_classes + needed_classes
        new_total = total_classes + needed_classes

        new_percentage = (new_attended / new_total) * 100

        if new_percentage >= 75:
            break

        needed_classes += 1

    print("📘 You must attend the next", needed_classes,
          "classes continuously to reach 75% attendance.")
