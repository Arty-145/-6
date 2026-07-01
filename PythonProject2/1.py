temp = float(input("Введите температуру (°C): "))
pressure = int(input("Введите давление (верхнее): "))
pulse = int(input("Введите пульс (уд/мин): "))

if 36 <= temp <= 37:
    temp_level = 0
elif 35 <= temp < 36 or 37 < temp <= 38:
    temp_level = 1
else:
    temp_level = 2

if 110 <= pressure <= 130:
    pressure_level = 0
elif 105 <= pressure < 110 or 130 < pressure <= 140:
    pressure_level = 1
else:
    pressure_level = 2

if 60 <= pulse <= 100:
    pulse_level = 0
elif 55 <= pulse < 60 or 100 < pulse <= 110:
    pulse_level = 1
else:
    pulse_level = 2

max_level = max(temp_level, pressure_level, pulse_level)

if max_level == 0:
    print("Состояние нормальное")
elif max_level == 1:
    print("Легкое недомогание")
else:
    print("Требуется врач")