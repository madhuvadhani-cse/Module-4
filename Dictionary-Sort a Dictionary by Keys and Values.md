# 🔤 Dictionary-Python Program to Sort a Dictionary by Keys and Values

```python
dictionary = {'banana': 'yellow', 'apple': 'red', 'cherry': 'red', 'date': 'brown'}

by_keys = dict(sorted(dictionary.items()))
by_values = dict(sorted(dictionary.items(), key=lambda item: item[1]))

print("Original dictionary:", dictionary)
print("Sorted by keys:", by_keys)
print("Sorted by values:", by_values)
```

## 🎯 Aim

To write a Python program that sorts a dictionary's:
- Keys in alphabetical order
- Values in alphabetical order

---

## 🧠 Algorithm

1. **Start the program.**
2. **Define** a dictionary with key-value pairs.
3. **Sort by Keys**:
   - Use `sorted(dictionary.items())`
   - Convert the result to a dictionary using `dict()`
4. **Sort by Values**:
   - Use `sorted(dictionary.items(), key=lambda item: item[1])`
   - Convert the result to a dictionary using `dict()`
5. **Display** the original and sorted dictionaries.
6. **End the program.**

---

## 🧪Program
Add Code here

## Sample Output

![Question-3 Output](screenshots/Question-3.png)

## Result

Thus the Python program to sort a dictionary by its keys and values was executed successfully and the output was verified.
