import sqlite3

connection = sqlite3.connect("learning.db")
cursor = connection.cursor()

user_sku = input("Введите SKU: ")

# ❌ НЕБЕЗОПАСНЫЙ ВАРИАНТ (просто показываем как пример)
unsafe_query = f"SELECT * FROM Products WHERE SKU = '{user_sku}'"

print("\nНЕБЕЗОПАСНЫЙ SQL:")
print(unsafe_query)


# ✅ БЕЗОПАСНЫЙ ВАРИАНТ
safe_query = "SELECT * FROM Products WHERE SKU = ?"

cursor.execute(safe_query, (user_sku,))
results = cursor.fetchall()

if results:
    print("Товар найден:", results)
else:
    print("Товар не найден")

print("\nРезультат:")
print(results)

connection.close()