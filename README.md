# Python Debugging Exercises - Cybersecurity Scripts

A collection of buggy Python scripts designed for practicing debugging skills. These scripts focus on cybersecurity concepts and cover common programming errors.

## Scripts Included

### 1. Port Scanner (Buggy)
A network security script with intentional errors to practice debugging.

**Concepts Covered:**
- Variables: Missing imports
- Functions: Parameter mismatches
- Loops: Logic issues with variable passing
- Data types: String/bytes conversion
- String operations: Type conversion errors

**Bugs to Fix:**
- Missing `import socket` and `import hashlib`
- Function parameter `ports` vs actual argument `p`
- SHA256 requires bytes: `password.encode()`
- Integer vs string method calls (`.lower()`)

---

### 2. Password Strength Checker (Buggy)
A security script that validates password strength with deliberate bugs.

**Concepts Covered:**
- Variables: String literals vs parameters
- Functions: Variable scope issues
- Loops: Type checking in iterations
- Data types: Type mismatches
- String operations: Concatenation with mixed types

**Bugs to Fix:**
- Hardcoded string `"password"` instead of parameter
- String concatenation with literal strings
- Mixing integer and string concatenation
- Type errors when passing integers to string functions

---

## 🚀 How to Use

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd python
   ```

2. **Review the buggy code**
   ```bash
   cat debugging.py
   ```

3. **Try to identify and fix bugs**
   - Run the script to see errors
   - Use hints provided in comments
   - Fix one bug at a time

4. **Test your fixes**
   ```bash
   python debugging.py
   ```

---

##  Step-by-Step Debugging Guide

### For Port Scanner:
1. ✅ Add missing imports (`socket`, `hashlib`)
2. ✅ Fix function parameter mismatch
3. ✅ Convert string to bytes for SHA256
4. ✅ Handle type conversion for string methods

### For Password Checker:
1. ✅ Replace hardcoded strings with function parameters
2. ✅ Fix string concatenation operators
3. ✅ Convert variables to strings before concatenation
4. ✅ Handle type errors from mixed-type inputs

---

## 🎯 Learning Objectives

- Understand Python syntax errors
- Practice type conversion (`str()`, `.encode()`)
- Learn function parameter scope
- Master string concatenation
- Debug cybersecurity-related code

---

## 💡 Tips for Debugging

1. **Read error messages carefully** - they tell you line number and type of error
2. **Check data types** - use `type()` to verify variable types
3. **Test incrementally** - fix one bug, run the code, then fix the next
4. **Use print statements** - debug what variables contain at each step
5. **Think about scope** - where are variables defined and accessible?

---

## 📦 Requirements

- Python 3.6+
- No external packages required (uses only standard library: `socket`, `hashlib`, `re`)

---

## ✨ Future Enhancements

- Add more cybersecurity scripts (encryption, authentication, etc.)
- Create difficulty levels (beginner, intermediate, advanced)
- Add automated test cases

---

## 📄 License

This is an educational project for learning Python debugging concepts.

---

**Happy Debugging! 🐛**
