# Python Calculator

A simple and user-friendly Python calculator with both command-line and GUI interfaces.

## Features

- ✅ Basic arithmetic operations (addition, subtraction, multiplication, division)
- ✅ Power operations (exponentiation)
- ✅ Square root calculation
- ✅ Both CLI and GUI versions
- ✅ Error handling (division by zero, invalid input)
- ✅ Clean and intuitive interface

## Files

- **calculator.py** - Command-line version with menu-driven interface
- **calculator_gui.py** - GUI version using tkinter

## Requirements

- Python 3.6 or higher
- No external dependencies (uses only Python standard library)

## Usage

### Command-Line Version

```bash
python calculator.py
```

Follow the on-screen prompts:
1. Select an operation (1-6)
2. Enter two numbers
3. View the result

### GUI Version

```bash
python calculator_gui.py
```

Click the buttons to:
- Perform calculations
- Use C to clear
- Use Del to delete the last character
- Use √ for square root
- Use ^ for power operation

## Example

**CLI Example:**
```
Select operation:
1. Add
2. Subtract
3. Multiply
4. Divide
5. Power
6. Exit

Enter choice (1/2/3/4/5/6): 1
Enter first number: 10
Enter second number: 5

10.0 + 5.0 = 15.0
```

## Functions (calculator.py)

- `add(x, y)` - Returns the sum of x and y
- `subtract(x, y)` - Returns the difference of x and y
- `multiply(x, y)` - Returns the product of x and y
- `divide(x, y)` - Returns the quotient of x and y (with zero-division check)
- `power(x, y)` - Returns x raised to the power of y

## License

MIT License - Free to use and modify

## Author

Created as a simple Python learning project
