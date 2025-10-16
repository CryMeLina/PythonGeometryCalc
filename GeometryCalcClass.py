import math
from typing import Union
from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def calculate_area(self) -> float:
        pass

class Circle(Shape):
    def __init__(self, radius: float):
        if radius <= 0:
            raise ValueError("Радиус должен быть положительным числом")
        self.radius = radius
    
    def calculate_area(self) -> float:
        return math.pi * self.radius ** 2

class Triangle(Shape):
    def __init__(self, side_a: float, side_b: float, side_c: float):
        if side_a <= 0 or side_b <= 0 or side_c <= 0:
            raise ValueError("Все стороны треугольника должны быть положительными числами")
        
        if not self._is_valid_triangle(side_a, side_b, side_c):
            raise ValueError("Треугольник с такими сторонами не существует")
        
        self.side_a = side_a
        self.side_b = side_b
        self.side_c = side_c
    
    def calculate_area(self) -> float:
        # Формула Герона
        semi_perimeter = (self.side_a + self.side_b + self.side_c) / 2
        return math.sqrt(
            semi_perimeter *
            (semi_perimeter - self.side_a) *
            (semi_perimeter - self.side_b) *
            (semi_perimeter - self.side_c)
        )
    
    def is_right_triangle(self, tolerance: float = 1e-10) -> bool:
        # Проверяем, является ли треугольник прямоугольным
        sides = sorted([self.side_a, self.side_b, self.side_c])
        # Теорема Пифагора: a² + b² = c²
        return abs(sides[0]**2 + sides[1]**2 - sides[2]**2) < tolerance
    
    @staticmethod
    def _is_valid_triangle(a: float, b: float, c: float) -> bool:
        # Проверка неравенства треугольника
        return a + b > c and a + c > b and b + c > a

class Hexagon(Shape):
    def __init__(self, side: float):
        if side <= 0:
            raise ValueError("Сторона шестиугольника должна быть положительным числом")
        self.side = side
    
    def calculate_area(self) -> float:
        # Площадь правильного шестиугольника: (3√3 * s²) / 2
        return (3 * math.sqrt(3) * self.side ** 2) / 2
    
    def calculate_perimeter(self) -> float:
        # Периметр шестиугольника
        return 6 * self.side
    
    def get_circumradius(self) -> float:
        # Радиус описанной окружности (равен стороне)
        return self.side
    
    def get_inradius(self) -> float:
        # Радиус вписанной окружности: (√3 * s) / 2
        return (math.sqrt(3) * self.side) / 2

class GeometryCalculator:
    @staticmethod
    def calculate_circle_area(radius: float) -> float:
        circle = Circle(radius)
        return circle.calculate_area()
    
    @staticmethod
    def calculate_triangle_area(side_a: float, side_b: float, side_c: float) -> float:
        triangle = Triangle(side_a, side_b, side_c)
        return triangle.calculate_area()
    
    @staticmethod
    def is_right_triangle(side_a: float, side_b: float, side_c: float) -> bool:
        triangle = Triangle(side_a, side_b, side_c)
        return triangle.is_right_triangle()
    
    @staticmethod
    def calculate_hexagon_area(side: float) -> float:
        hexagon = Hexagon(side)
        return hexagon.calculate_area()
    
    @staticmethod
    def calculate_hexagon_perimeter(side: float) -> float:
        hexagon = Hexagon(side)
        return hexagon.calculate_perimeter()
    
    @staticmethod
    def get_hexagon_circumradius(side: float) -> float:
        hexagon = Hexagon(side)
        return hexagon.get_circumradius()
    
    @staticmethod
    def get_hexagon_inradius(side: float) -> float:
        hexagon = Hexagon(side)
        return hexagon.get_inradius()
    
    @staticmethod
    def calculate_area(shape: Shape) -> float:
        return shape.calculate_area()

# Дополнительный класс для работы с неправильными шестиугольниками
class IrregularHexagon(Shape):
    def __init__(self, sides: list[float], diagonals: list[float] = None):
        """
        Инициализация шестиугольника.
        
        Args:
            sides: список из 6 сторон шестиугольника
            diagonals: опционально список диагоналей для разбиения на треугольники
        """
        if len(sides) != 6:
            raise ValueError("Шестиугольник должен иметь 6 сторон")
        
        if any(side <= 0 for side in sides):
            raise ValueError("Все стороны должны быть положительными числами")
        
        self.sides = sides
        
        # Если предоставлены диагонали, используем их для разбиения
        if diagonals and len(diagonals) >= 3:
            self.diagonals = diagonals
        else:
            self.diagonals = None
    
    def calculate_area(self) -> float:
        # Для неправильного шестиугольника разбиваем на треугольники
        if self.diagonals:
            # Используем метод разбиения диагоналями
            return self._calculate_area_with_diagonals()
        else:
            # Используем формулу с координатами (предполагаем, что можем вычислить)
            return self._calculate_area_approximate()
    
    def _calculate_area_with_diagonals(self) -> float:
        # Разбиваем шестиугольник на 4 треугольника с помощью 3 диагоналей
        # Это упрощенный подход - в реальности нужна информация о том, какие вершины соединяются
        try:
            # Пример разбиения: треугольники (0,1,2), (0,2,3), (0,3,4), (0,4,5)
            area = 0
            # Первый треугольник
            area += Triangle(self.sides[0], self.sides[1], self.diagonals[0]).calculate_area()
            # Второй треугольник
            area += Triangle(self.diagonals[0], self.sides[2], self.diagonals[1]).calculate_area()
            # Третий треугольник
            area += Triangle(self.diagonals[1], self.sides[3], self.diagonals[2]).calculate_area()
            # Четвертый треугольник
            area += Triangle(self.diagonals[2], self.sides[4], self.sides[5]).calculate_area()
            return area
        except Exception:
            # Если разбиение не работает, используем приближенный метод
            return self._calculate_area_approximate()
    
    def _calculate_area_approximate(self) -> float:
        # Упрощенный метод для выпуклых шестиугольников
        # Используем формулу площади через стороны (приближенно)
        # Это грубое приближение и может не работать для всех случаев
        avg_side = sum(self.sides) / 6
        # Используем формулу правильного шестиугольника как приближение
        return (3 * math.sqrt(3) * avg_side ** 2) / 2
    
    def calculate_perimeter(self) -> float:
        return sum(self.sides)

# Примеры использования
if __name__ == "__main__":
    # Правильный шестиугольник
    hexagon_area = GeometryCalculator.calculate_hexagon_area(5.0)
    hexagon_perimeter = GeometryCalculator.calculate_hexagon_perimeter(5.0)
    circumradius = GeometryCalculator.get_hexagon_circumradius(5.0)
    inradius = GeometryCalculator.get_hexagon_inradius(5.0)
    
    print(f"Правильный шестиугольник со стороной 5:")
    print(f"Площадь: {hexagon_area:.2f}")
    print(f"Периметр: {hexagon_perimeter:.2f}")
    print(f"Радиус описанной окружности: {circumradius:.2f}")
    print(f"Радиус вписанной окружности: {inradius:.2f}")
    
    # Использование через интерфейс
    shapes = [
        Circle(3),
        Triangle(3, 4, 5),
        Hexagon(4),
        IrregularHexagon([2, 2, 2, 2, 2, 2])  # Фактически правильный шестиугольник
    ]
    
    print("\nПлощади различных фигур:")
    for i, shape in enumerate(shapes, 1):
        area = GeometryCalculator.calculate_area(shape)
        print(f"Фигура {i}: {shape.__class__.__name__} - Площадь: {area:.2f}")
    
    # Неправильный шестиугольник с диагоналями
    try:
        irregular_hex = IrregularHexagon(
            sides=[2, 3, 2.5, 2.8, 3.2, 2.7],
            diagonals=[4.0, 4.2, 4.1]  # Примерные диагонали
        )
        irregular_area = irregular_hex.calculate_area()
        print(f"\nНеправильный шестиугольник:")
        print(f"Площадь: {irregular_area:.2f}")
        print(f"Периметр: {irregular_hex.calculate_perimeter():.2f}")
    except Exception as e:
        print(f"Ошибка при расчете неправильного шестиугольника: {e}")