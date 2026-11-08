
import numpy as np
import matplotlib.pyplot as plt



# 1. DATASET


cities = np.array([
    "Tehran", "Shiraz", "Isfahan", "Tabriz",
    "Mashhad", "Kerman", "Rasht", "Yazd",
    "Ahvaz", "Qom"
])

population = np.array([
    8693706, 1565572, 1961260, 1558693,
    3001184, 537718, 679995, 529673,
    1184788, 1201158
])

sales = np.array([
    850000, 420000, 610000, 390000,
    720000, 280000, 350000, 310000,
    490000, 460000
])

expenses = np.array([
    520000, 290000, 350000, 310000,
    430000, 210000, 260000, 190000,
    360000, 300000
])

customers = np.array([
    12500, 7800, 9100, 6500, 11000,
    4200, 5900, 5100, 8200, 7600
])

customer_satisfaction = np.array([
    8.5, 7.8, 9.1, 6.9, 8.8,
    7.2, 8.1, 9.3, 7.5, 8.4
])

longitude = np.array([
    51.42151, 52.53113, 51.67462, 46.29190,
    59.60567, 57.07879, 49.58862, 54.36750,
    48.66920, 50.87460
])

latitude = np.array([
    35.69439, 29.61031, 32.65246, 38.08000,
    36.29807, 30.28321, 37.27611, 31.89722,
    31.31830, 34.64160
])

months = np.array([
    "Jan", "Feb", "Mar", "Apr", "May", "Jun",
    "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"
])

monthly_sales = np.array([
    [65000, 68000, 72000, 70000, 75000, 80000,
     82000, 85000, 78000, 76000, 74000, 85000],

    [30000, 32000, 35000, 34000, 36000, 38000,
     39000, 40000, 37000, 36000, 35000, 38000],

    [45000, 47000, 49000, 50000, 52000, 54000,
     55000, 56000, 53000, 51000, 50000, 58000],

    [28000, 29000, 30000, 31000, 32000, 33000,
     34000, 35000, 33000, 32000, 31000, 35000],

    [55000, 57000, 59000, 60000, 62000, 65000,
     66000, 68000, 64000, 62000, 60000, 66000],

    [18000, 19000, 20000, 21000, 22000, 23000,
     24000, 25000, 23000, 22000, 21000, 24000],

    [22000, 23000, 24000, 25000, 26000, 27000,
     28000, 29000, 27000, 26000, 25000, 28000],

    [19000, 20000, 21000, 22000, 23000, 24000,
     25000, 26000, 24000, 23000, 22000, 25000],

    [35000, 36000, 38000, 39000, 40000, 42000,
     43000, 44000, 41000, 40000, 38000, 44000],

    [32000, 33000, 34000, 35000, 36000, 38000,
     39000, 40000, 38000, 37000, 35000, 41000]
])



# 2. DATA VALIDATION

assert len(cities) == len(sales) == len(expenses)
assert len(cities) == len(customers)
assert len(cities) == len(customer_satisfaction)
assert len(cities) == len(longitude) == len(latitude)
assert monthly_sales.shape == (len(cities), len(months))

assert np.all(sales >= 0)
assert np.all(expenses >= 0)
assert np.all(customers >= 0)
assert np.all((customer_satisfaction >= 0) &
              (customer_satisfaction <= 10))



# 3. FINANCIAL ANALYSIS

# Calculate net profit for each city
net_profit = sales - expenses

# Calculate profit margin for each city
profit_margin = (net_profit / sales) * 100

# Calculate total company sales and expenses
total_sales = np.sum(sales)
total_expenses = np.sum(expenses)

# Calculate overall company profit
total_net_profit = total_sales - total_expenses

# Calculate overall company profit margin
company_profit_margin = (
    total_net_profit / total_sales
) * 100

# Calculate monthly sales across all cities
monthly_total_sales = np.sum(monthly_sales, axis=0)

# Calculate average monthly sales for each city
average_monthly_sales = np.mean(monthly_sales, axis=1)

# Calculate average customer satisfaction
average_satisfaction = np.mean(customer_satisfaction)



# 4. BUSINESS PERFORMANCE REPORT

highest_profit_index = np.argmax(net_profit)
lowest_profit_index = np.argmin(net_profit)

highest_sales_index = np.argmax(sales)
lowest_sales_index = np.argmin(sales)

print("\n" + "=" * 50)
print("          BUSINESS PERFORMANCE REPORT")
print("=" * 50)

print(f"Total Sales:              {total_sales:,.0f}")
print(f"Total Expenses:           {total_expenses:,.0f}")
print(f"Total Net Profit:         {total_net_profit:,.0f}")
print(f"Company Profit Margin:    {company_profit_margin:.2f}%")

print("-" * 50)

print(f"Highest Profit City:      {cities[highest_profit_index]}")
print(f"Lowest Profit City:       {cities[lowest_profit_index]}")

print(f"Highest Sales City:       {cities[highest_sales_index]}")
print(f"Lowest Sales City:        {cities[lowest_sales_index]}")

print(f"Average Satisfaction:     {average_satisfaction:.2f}/10")

print("=" * 50)



# 5. BUSINESS INSIGHTS


# 5.1 Cities with net profit above 200,000

high_profit_cities = cities[net_profit > 200_000]

print("\nCities with Net Profit Above 200,000:")
print(high_profit_cities)


# 5.2 Cities with high satisfaction and more than 8,000 customers

high_satisfaction_cities = cities[
    (customer_satisfaction > 8) &
    (customers > 8_000)
]

print("\nCities with High Customer Satisfaction:")
print(high_satisfaction_cities)


# 5.3 Cities with above-average company profit margin

above_average_margin_cities = cities[
    profit_margin > company_profit_margin
]

print("\nCities with Above-Average Profit Margin:")
print(above_average_margin_cities)


# 5.4 Cities with high sales but low customer satisfaction

high_sales_low_satisfaction = cities[
    (sales > np.mean(sales)) &
    (customer_satisfaction < 8)
]

print("\nCities Requiring Customer Satisfaction Improvement:")
print(high_sales_low_satisfaction)


# 5.5 Cities with above-average customer population

above_average_customer_cities = cities[
    customers > np.mean(customers)
]

print("\nCities with Above-Average Customers:")
print(above_average_customer_cities)


# 5.6 Identify the most profitable city by profit margin

best_margin_index = np.argmax(profit_margin)

print("\nCity with Highest Profit Margin:")
print(cities[best_margin_index])



# 6. DATA SORTING


# Sort cities by net profit in descending order

profit_ranking = np.argsort(net_profit)[::-1]

print("\nCity Profit Ranking:")

for rank, index in enumerate(profit_ranking, start=1):
    print(
        f"{rank}. {cities[index]} - "
        f"Net Profit: {net_profit[index]:,}"
    )



# 7. DATA VISUALIZATION



# 7.1 Net Profit Comparison

plt.figure(figsize=(12, 6))

plt.bar(cities, net_profit)

plt.title("Net Profit Comparison Across Cities")
plt.xlabel("City")
plt.ylabel("Net Profit")

plt.xticks(rotation=45)
plt.grid(axis="y", alpha=0.3)

plt.tight_layout()
plt.show()


# 7.2 Monthly Sales Trends of Top 3 Cities

top_city_indices = np.argsort(sales)[::-1][:3]

plt.figure(figsize=(12, 6))

for index in top_city_indices:

    plt.plot(
        months,
        monthly_sales[index],
        marker="o",
        label=cities[index]
    )

plt.title("Monthly Sales Trends - Top 3 Cities")
plt.xlabel("Month")
plt.ylabel("Monthly Sales")

plt.legend()
plt.grid(alpha=0.3)

plt.tight_layout()
plt.show()


# 7.3 Geographic Business Performance

plt.figure(figsize=(10, 7))

scatter = plt.scatter(
    longitude,
    latitude,
    s=customers / 10,
    c=net_profit,
    cmap="viridis",
    alpha=0.8,
    edgecolors="black"
)

plt.colorbar(scatter, label="Net Profit")

plt.title("Geographic Distribution of Business Performance")
plt.xlabel("Longitude")
plt.ylabel("Latitude")

plt.tight_layout()
plt.show()


# 7.4 Sales Contribution by City

plt.figure(figsize=(9, 9))

plt.pie(
    sales,
    labels=cities,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Sales Contribution by City")

plt.tight_layout()
plt.show()


# 7.5 Total Monthly Sales Across All Cities

plt.figure(figsize=(12, 6))

plt.plot(
    months,
    monthly_total_sales,
    marker="o",
    linewidth=2
)

plt.title("Total Monthly Sales Across All Cities")
plt.xlabel("Month")
plt.ylabel("Total Monthly Sales")

plt.grid(alpha=0.3)

plt.tight_layout()
plt.show()


# 7.6 Profit Margin Comparison

plt.figure(figsize=(12, 6))

plt.bar(cities, profit_margin)

plt.axhline(
    company_profit_margin,
    linestyle="--",
    label="Company Average Profit Margin"
)

plt.title("Profit Margin Comparison Across Cities")
plt.xlabel("City")
plt.ylabel("Profit Margin (%)")

plt.xticks(rotation=45)
plt.legend()
plt.grid(axis="y", alpha=0.3)

plt.tight_layout()
plt.show()



# 8. PROJECT COMPLETED

print("\nBusiness Performance Analysis Completed Successfully.")
