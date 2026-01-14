import csv
from functools import reduce

with open('random_numbers.csv', newline='', encoding='utf-8') as file:
    reader = csv.reader(file)
    count = 0
    new_list = []
    for row in reader:
        count += 1
        number = int(row[0])
        new_list.append(number)

    #     for i in row:
    #         num_sum += int(i)
        
    #         new_list.append(int(i))

    print('Сумма всех чисел',sum(new_list))
    print('Среднее арифметическое', sum(new_list)/count)
    print('Минимальное число',min(new_list))
    print('Максимальное число',max(new_list))
    print('Количество чисел',count)


    # numbers = list(csv.DictReader(file))
    # num_sum = reduce(lambda x, y: {k: int(x[k]) + int(y[k]) for k in x},numbers)

    # print(num_sum)
    # print(len(numbers))
    # count = 1
    # for keys in numbers:
    #     count += 1

    # print(count)