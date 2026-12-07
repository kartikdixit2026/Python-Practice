marks = [43,33,50,75,55,12,11,61]
passed = [m for m in marks if m>=41]  # passing marks are 41
print(f"passed:- {passed}")
print(f"average marks of paased students are:- {sum(passed)/len(passed)}")

