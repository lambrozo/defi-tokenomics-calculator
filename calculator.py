# Простой калькулятор токеномики для DeFi (из опыта AZWEB)
# Версия 1.0

def calculate_supply(total_supply, burn_rate):
    burned = total_supply * burn_rate
    circulating = total_supply - burned
    return f"Общий сапплай: {total_supply}\nСожжено: {burned}\nВ обращении: {circulating}"

def vesting_schedule(tokens, months):
    monthly = tokens / months
    return f"Вестинг: {monthly} токенов в месяц на {months} месяцев"

# Примеры
print(calculate_supply(1000000, 0.2))  # 1M токенов, 20% сжигание
print(vesting_schedule(500000, 12))
