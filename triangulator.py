import math
def calc_triangle_area_by_sides(a, b, c):
    p = (a+b+c)/2
    return math.sqrt(p*(p-a)*(p-b)*(p-c))
a = input('Введите длины сторон через пробелы: ').split()
print('Площядь треугольника:', calc_triangle_area_by_sides(float(a[0]), float(a[1]), float(a[2])))