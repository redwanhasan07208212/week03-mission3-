# 🛍️ Shop Sales Report (Python)

A Python program that turns the nested order data of a Facebook clothing shop (T-shirts, Panjabis, and Caps) into a monthly sales report. It answers the owner's questions: which product sells best, which district sends the most orders, and who the best customer is.

> Python Mission 3 of my course. Practices nested data (lists inside dicts inside lists), writing my own module, and building summary dictionaries with loops.

---

## 🎯 The Problem

The order data is **nested**: a list of orders, each order is a dict, and each order contains a list of item dicts. At the end of the month the owner wants to know:

- 💰 How much was sold, and how much delivery was charged?
- 👕 Which product sells the most?
- 📍 Which district gives the most sales?
- ⭐ Who is the best customer, and which order was the biggest?

---

## ✨ Features

- 🧾 **Per-order summary**: products price + delivery charge = total
- 💵 **Totals**: total sales, total delivery, and total money collected
- 👕 **Sales by product**: quantity sold and amount, built into a dictionary
- 📍 **Sales by district**, plus the best district
- 🏆 **Best customer** by total spending
- 📦 **Biggest order**
- 🗺️ **Number of different districts** (using a set)
- ⭐ **Bonus:** free delivery on orders of ৳1,500 or more, and a product report sorted from highest to lowest amount

---

## 🚚 Delivery Charges

| District            | Charge                                               |
| ------------------- | ---------------------------------------------------- |
| Dhaka               | ৳60                                                  |
| All other districts | ৳120                                                 |
| Bonus rule          | Free delivery when the products total ৳1,500 or more |

---

## 🗂️ Project Structure

```
.
├── shop_utils.py   # my own module: order_total() and delivery_charge()
├── report.py       # the order data and all the reports (imports shop_utils)
└── README.md
```

### `shop_utils.py`

| Function                                                   | What it does                                                                                                  |
| ---------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------- |
| `order_total(order)`                                       | Returns the price of the products in one order (delivery not included)                                        |
| `delivery_charge(district, order_value=0, free_from=None)` | Returns the delivery charge. If `free_from` is given and the order value reaches it, delivery is free (bonus) |

### `report.py`

Imports `shop_utils`, then builds every report from the `orders` list.

---

> Both files must be in the **same folder**, because `report.py` imports `shop_utils`.

---

## 🧠 How It Works

### Looping through nested data

```python
for order in orders:              # outer loop: each order
    for item in order["items"]:   # inner loop: each item in that order
        ...
```

### Building a summary dictionary

Start with an empty dict, then add up the numbers inside the loop:

```python
product_sales = {}
for order in orders:
    for item in order["items"]:
        name = item["name"]
        if name not in product_sales:
            product_sales[name] = {"qty": 0, "amount": 0}
        product_sales[name]["qty"] += item["qty"]
        product_sales[name]["amount"] += item["price"] * item["qty"]
```

### Finding the best one with `max()`

```python
best_district = max(district_sales, key=district_sales.get)
```

`key=district_sales.get` tells `max` to compare the dictionary's **values** and return the matching **key**.

### Sorting with `sorted()` (bonus)

```python
ranked = sorted(product_sales.items(), key=lambda pair: pair[1]["amount"], reverse=True)
```

Each item is a `(name, data)` pair. The `lambda` picks the amount to sort by, and `reverse=True` puts the biggest first.

### Counting unique districts with a set

```python
unique_districts = {order["district"] for order in orders}
```

A set keeps each district only once.

---

## 🧪 Expected Results

| Check                                   | Result                                                      |
| --------------------------------------- | ----------------------------------------------------------- |
| Order totals                            | #101 ৳960, #102 ৳1,320, #103 ৳1,610, #104 ৳720, #105 ৳1,520 |
| Total sales + delivery                  | ৳5,650 + ৳480 = ৳6,130                                      |
| Products                                | T-shirt 7 (৳2,450), Panjabi 2 (৳2,400), Cap 4 (৳800)        |
| Districts                               | Chattogram ৳2,600, Dhaka ৳2,450, Sylhet ৳600                |
| Best district                           | Chattogram                                                  |
| Best customer                           | Nila (৳2,600)                                               |
| Biggest order                           | #103 (৳1,550)                                               |
| Different districts                     | 3                                                           |
| Bonus: delivery with free-delivery rule | ৳420, total collected ৳6,070                                |

---

## 🖥️ Sample Output

```
--- Orders ---
Order #101 (Rafi, Dhaka): products ৳900 + delivery ৳60 = ৳960
Order #102 (Nila, Chattogram): products ৳1,200 + delivery ৳120 = ৳1,320
Order #103 (Rafi, Dhaka): products ৳1,550 + delivery ৳60 = ৳1,610
Order #104 (Tania, Sylhet): products ৳600 + delivery ৳120 = ৳720
Order #105 (Nila, Chattogram): products ৳1,400 + delivery ৳120 = ৳1,520

--- Totals ---
Total sales: ৳5,650
Total delivery: ৳480
Total collected: ৳6,130

--- Sales by product ---
T-shirt: 7 sold (৳2,450)
Cap: 4 sold (৳800)
Panjabi: 2 sold (৳2,400)

--- Sales by district ---
Dhaka: ৳2,450
Chattogram: ৳2,600
Sylhet: ৳600
Best district: Chattogram

Best customer: Nila (৳2,600)
Biggest order: #103 (৳1,550)
Different districts: 3

--- Bonus: free delivery on orders of ৳1,500 or more ---
Total delivery: ৳420
Total collected: ৳6,070

--- Products, highest to lowest amount ---
T-shirt: 7 sold (৳2,450)
Panjabi: 2 sold (৳2,400)
Cap: 4 sold (৳800)
```

---

## 📚 Concepts Practiced

- Nested data: a list of dicts that contain lists of dicts
- Nested loops
- Writing and importing **my own module**
- Building summary dictionaries (`.get()` and `if name not in ...`)
- `max()` and `sorted()` with `key=`
- `lambda` functions
- Sets and set comprehensions
- Default parameters

---

## 🔮 Possible Improvements

- Read the orders from a JSON or CSV file instead of writing them in the code
- Add a monthly report that groups orders by date
- Export the report to a text or CSV file
- Add a discount for repeat customers

---

## 👤 Author

**Redwan Hasan**
Frontend developer based in Dhaka, Bangladesh
[GitHub](https://github.com/redwanhasan07208212)
