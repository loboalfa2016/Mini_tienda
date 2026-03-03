Project Overview

This project is a console-based billing system developed in Python. It simulates a purchase process by collecting customer and product information, validating user input, applying discounts based on customer type, calculating tax (19% IVA), classifying the purchase according to its final value, and displaying a detailed financial breakdown.

The system follows structured programming principles and uses conditional logic to implement business rules.

Program Workflow

The execution flow follows these stages:

User Input Collection

Input Validation

Subtotal Calculation

Discount Application

Tax Calculation

Final Total Calculation

Purchase Classification

Output Display

Input Collection

The system collects the following data from the user:

Customer name (string)

Client type (integer: 1 = Regular, 2 = VIP)

Product name (string)

Unit price (float)

Quantity (integer)

These values are required to perform the billing calculations.

Input Validation

The program validates user input before performing calculations.

Validation Rules:

Name cannot be empty.

Client type must be either 1 or 2.

Price must be greater than zero.

Quantity must be greater than zero.

If any validation fails, the program terminates immediately using sys.exit(1) to prevent incorrect calculations.

Business Logic

5.1 Subtotal Calculation

The subtotal is calculated by multiplying price by quantity.

Subtotal = price × quantity

5.2 Customer Type Determination

Client types:

1 → Regular
2 → VIP

This determines both the label shown to the user and the discount percentage applied.

5.3 Discount Rules

Discount policies:

Regular customers receive a 5% discount.

VIP customers receive a 10% discount.

VIP customers with a subtotal greater than 200,000 receive a 15% discount.

Discount formula:

Discount = Subtotal × Discount Rate

5.4 Subtotal After Discount

Subtotal with discount = Subtotal − Discount

5.5 Tax Calculation (IVA 19%)

IVA = Subtotal with discount × 0.19

5.6 Final Total

Total Final = Subtotal with discount + IVA

Purchase Classification

The system classifies the purchase according to the final total value.

If total is less than 50,000 → Small Purchase

If total is between 50,000 and less than 150,000 → Medium Purchase

If total is 150,000 or greater → Large Purchase

Output Structure

The program displays:

Customer information

Product details

Financial breakdown (subtotal, discount, tax, total)

Final mandatory message including purchase classification

Final required message format:

Thank you for your purchase, [Customer Name].
You are a [Regular/VIP] client.
Purchase type: [Small/Medium/Large Purchase].

Programming Concepts Applied

This project demonstrates:

User input handling

Conditional statements (if, elif, else)

Boolean validation flags

Program termination with sys.exit()

Arithmetic operations

Structured output formatting with f-strings

Defensive programming techniques

System Characteristics

Console-based application

No external libraries required

Deterministic logic flow

Structured validation process

Clear business rule implementation

Easy to extend and maintain

Conclusion

The Console-Based Billing System is a structured implementation of fundamental programming concepts. It demonstrates proper input validation, business rule enforcement, tax and discount calculations, and value-based classification using numeric ranges.

This project serves as a strong foundation for future improvements such as modularization with functions, object-oriented design, database integration, graphical interfaces, or enterprise-level system expansion.