import sqlite3
from datetime import datetime

def view_database():
    """Улучшенный просмотр базы данных финансового бота"""
    
    # Подключение к базе данных
    conn = sqlite3.connect('user.db')
    cursor = conn.cursor()
    
    print("=" * 60)
    print("🏦 ФИНАНСОВЫЙ БОТ - ПРОСМОТР БАЗЫ ДАННЫХ")
    print("=" * 60)
    print(f"📅 Время: {datetime.now().strftime('%d.%m.%Y %H:%M:%S')}")
    
    # Просмотр структуры таблицы
    print("\n📋 СТРУКТУРА ТАБЛИЦЫ:")
    print("-" * 40)
    cursor.execute("PRAGMA table_info(users)")
    columns = cursor.fetchall()
    for i, column in enumerate(columns, 1):
        print(f"{i}. {column[1]} ({column[2]})")
    
    # Получение всех данных
    print("\n👥 ПОЛЬЗОВАТЕЛИ В СИСТЕМЕ:")
    print("-" * 40)
    cursor.execute("SELECT * FROM users")
    users = cursor.fetchall()
    
    if users:
        print(f"📊 Всего пользователей: {len(users)}")
        print("=" * 60)
        
        for i, user in enumerate(users, 1):
            print(f"\n👤 ПОЛЬЗОВАТЕЛЬ #{i}")
            print(f"🆔 ID: {user[0]}")
            print(f"📱 Telegram ID: {user[1]}")
            print(f"👋 Имя: {user[2]}")
            
            # Проверяем, есть ли финансовые данные
            has_financial_data = any(user[3:9])  # category1-expenses3
            
            if has_financial_data:
                print("\n💰 ФИНАНСОВЫЕ ДАННЫЕ:")
                print("-" * 30)
                
                # Категория 1
                if user[3] and user[4]:
                    print(f"📂 {user[3]}: {user[4]:.2f} руб.")
                
                # Категория 2  
                if user[5] and user[6]:
                    print(f"📂 {user[5]}: {user[6]:.2f} руб.")
                
                # Категория 3
                if user[7] and user[8]:
                    print(f"📂 {user[7]}: {user[8]:.2f} руб.")
                
                # Общая сумма
                total = sum([user[4] or 0, user[6] or 0, user[8] or 0])
                print(f"\n💵 ОБЩАЯ СУММА: {total:.2f} руб.")
            else:
                print("❌ Финансовые данные не заполнены")
            
            print("-" * 40)
    else:
        print("❌ В базе данных нет пользователей")
    
    # Статистика
    print("\n📈 СТАТИСТИКА:")
    print("-" * 30)
    cursor.execute("SELECT COUNT(*) FROM users")
    total_users = cursor.fetchone()[0]
    
    cursor.execute("SELECT COUNT(*) FROM users WHERE category1 IS NOT NULL")
    users_with_data = cursor.fetchone()[0]
    
    print(f"👥 Всего пользователей: {total_users}")
    print(f"💰 С данными о финансах: {users_with_data}")
    print(f"📊 Заполненность: {(users_with_data/total_users*100):.1f}%" if total_users > 0 else "📊 Заполненность: 0%")
    
    # Закрытие соединения
    conn.close()
    print("\n✅ Просмотр завершен!")

if __name__ == "__main__":
    view_database()
