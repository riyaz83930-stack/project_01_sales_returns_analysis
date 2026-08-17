# Data Dictionary — E-commerce Returns & Profit Leakage Investigation

## orders.csv
| Column | Description |
|---|---|
| Order_ID | Unique order identifier |
| Order_Date | Date of purchase |
| Customer_ID | Customer identifier (repeats across orders) |
| Category | Product category (messy casing — needs cleaning) |
| Product | Product name |
| Region / City | Delivery location |
| Payment_Method | How the order was paid |
| Customer_Type | Regular / Premium |
| Gender, Customer_Age | Customer demographics |
| Unit_Price | Price per unit at time of sale (has missing values) |
| Quantity | Units purchased |

## returns.csv
| Column | Description |
|---|---|
| Return_ID | Unique return identifier |
| Order_ID | Should match orders.csv — **some do not (data quality issue, investigate)** |
| Return_Date | Date the return was processed |
| Return_Reason | Why it was returned (has missing values) |
| Refund_Amount | Amount refunded (has missing values) |

## product_cost.csv
| Column | Description |
|---|---|
| Product | Product name |
| Cost_Price | What it costs the business per unit — **one product is missing entirely, decide how to handle it and document the assumption** |

## Known data quality issues (do not fix silently — document them)
- Some `Order_ID`s in returns.csv have no match in orders.csv (~15 rows).
- Some `Unit_Price`, `Return_Reason`, `Refund_Amount` values are missing.
- Category/Region/Payment_Method/City have inconsistent casing/whitespace.
- Duplicate order rows exist.
- One product (`Winter Hoodie`) has no cost record.
