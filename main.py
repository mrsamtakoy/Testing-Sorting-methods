import tkinter as tk
from tkinter import ttk, scrolledtext
import random
import time
from typing import List, Callable

class SortingTester:
    def __init__(self, root):
        self.root = root
        self.root.title("Тестер алгоритмов сортировки")
        self.root.geometry("1100x500")
        root.resizable(width=False, height=False)
        
        # Данные
        self.data = []
        self.original_data = []

        # Настройка интерфейса
        self.setup_ui()

    def setup_ui(self):
        # Фрейм генерации данных
        data_frame = ttk.LabelFrame(self.root, text="Генерация данных")
        data_frame.pack(fill="x", padx=10, pady=5)

        ttk.Label(data_frame, text="Размер массива:").grid(row=0, column=0, padx=5, pady=5)
        self.size_entry = ttk.Entry(data_frame, width=10)
        self.size_entry.insert(0, "1000")
        self.size_entry.grid(row=0, column=1, padx=5, pady=5)

        ttk.Button(data_frame, text="Случайные данные",
                  command=self.generate_random).grid(row=0, column=2, padx=5, pady=5)
        ttk.Button(data_frame, text="По порядку",
                  command=self.generate_ordered).grid(row=0, column=3, padx=5, pady=5)
        ttk.Button(data_frame, text="В обратном порядке",
                  command=self.generate_invert_ordered).grid(row=0, column=4, padx=5, pady=5)
        ttk.Button(data_frame, text="Массив единиц",
                  command=self.generate_units).grid(row=0, column=5, padx=5, pady=5)

        # Фрейм алгоритмов
        algo_frame = ttk.LabelFrame(self.root, text="Алгоритмы сортировки")
        algo_frame.pack(fill="x", padx=10, pady=5)

        ttk.Button(algo_frame, text="Сортировка пузырьком",
                  command=lambda: self.run_algorithm(self.bubble_sort)).grid(row=0, column=0, padx=5, pady=5)
        ttk.Button(algo_frame, text="Сортировка вставками",
                  command=lambda: self.run_algorithm(self.insertion_sort)).grid(row=0, column=1, padx=5, pady=5)
        ttk.Button(algo_frame, text="Сортировка выбором",
                  command=lambda: self.run_algorithm(self.selection_sort)).grid(row=0, column=2, padx=5, pady=5)
        ttk.Button(algo_frame, text="Пирамидальная сортировка",
                  command=lambda: self.run_algorithm(self.heap_sort)).grid(row=0, column=3, padx=5, pady=5)
        ttk.Button(algo_frame, text="Быстрая сортировка",
                  command=lambda: self.run_algorithm(self.quick_sort)).grid(row=0, column=4, padx=5, pady=5)
        ttk.Button(algo_frame, text="Сортировка слиянием",
                  command=lambda: self.run_algorithm(self.merge_sort)).grid(row=0, column=5, padx=5, pady=5)
        ttk.Button(algo_frame, text="Пакетное тестирование",
                  command=self.batch_test).grid(row=0, column=6, padx=5, pady=5)

        # Область вывода результатов
        result_frame = ttk.LabelFrame(self.root, text="Результаты")
        result_frame.pack(fill="both", expand=True, padx=10, pady=5)

        self.result_text = scrolledtext.ScrolledText(result_frame, height=20)
        self.result_text.pack(fill="both", expand=True, padx=5, pady=5)

    # Генераторы данных
    def generate_random(self):
        try:
            size = int(self.size_entry.get())
            self.data = [random.randint(1, 1000) for _ in range(size)]
            self.original_data = self.data.copy()
            self.log_message(f"Сгенерировано {size} случайных чисел")
        except ValueError:
            self.log_message("Ошибка: введите корректный размер массива")

    def generate_ordered(self):
        try:
            size = int(self.size_entry.get())
            self.data = list(range(1, size + 1))
            self.original_data = self.data.copy()
            self.log_message(f"Сгенерирован упорядоченный массив из {size} элементов")
        except ValueError:
            self.log_message("Ошибка: введите корректный размер массива")
    
    def generate_units(self):
        try:
            size = int(self.size_entry.get())
            self.data = [1] * size
            self.original_data = self.data.copy()
            self.log_message(f"Сгенерирован  массив из {size} единиц")
        except ValueError:
            self.log_message("Ошибка: введите корректный размер массива")
   
    def generate_invert_ordered(self):
        try:
            size = int(self.size_entry.get())
            self.data = list(range(size, 0, -1))
            self.original_data = self.data.copy()
            self.log_message(f"Сгенерирован массив в обратном порядке из {size} элементов")
        except ValueError:
            self.log_message("Ошибка: введите корректный размер массива")
    

    # Алгоритмы сортировки
    def bubble_sort(self, arr: List[int]) -> List[int]:
        n = len(arr)
        for i in range(n):
            for j in range(0, n - i - 1):
                if arr[j] > arr[j + 1]:
                    arr[j], arr[j + 1] = arr[j + 1], arr[j]
        return arr

    def insertion_sort(self, arr: List[int]) -> List[int]:
        for i in range(1, len(arr)):
            key = arr[i]
            j = i - 1
            while j >= 0 and arr[j] > key:
                arr[j + 1] = arr[j]
                j -= 1
            arr[j + 1] = key
        return arr

    def selection_sort(self, arr: List[int]) -> List[int]:
        n = len(arr)
        for i in range(n):
            min_idx = i
            for j in range(i + 1, n):
                if arr[j] < arr[min_idx]:
                    min_idx = j
            arr[i], arr[min_idx] = arr[min_idx], arr[i]
        return arr

    def heap_sort(self, arr: List[int]) -> List[int]:
        def heapify(arr, n, i):
            """Преобразует поддерево с корнем i в max-heap"""
            largest = i
            left = 2 * i + 1
            right = 2 * i + 2

            if left < n and arr[left] > arr[largest]:
                largest = left
            if right < n and arr[right] > arr[largest]:
                largest = right
            if largest != i:
                arr[i], arr[largest] = arr[largest], arr[i]
                heapify(arr, n, largest)

        n = len(arr)

        # Построение max-heap (начинаем с последнего нелистового узла)
        for i in range(n // 2 - 1, -1, -1):
            heapify(arr, n, i)

        # Извлечение элементов из heap один за другим
        for i in range(n - 1, 0, -1):
            arr[0], arr[i] = arr[i], arr[0]  # Перемещаем текущий корень в конец
            heapify(arr, i, 0)  # Восстанавливаем heap для оставшейся части

        return arr

    def quick_sort(self, arr: List[int]) -> List[int]:
        if len(arr) <= 1:
            return arr

        pivot = arr[len(arr) // 2]  # Выбираем средний элемент в качестве опорного
        left = [x for x in arr if x < pivot]
        middle = [x for x in arr if x == pivot]
        right = [x for x in arr if x > pivot]

        return self.quick_sort(left) + middle + self.quick_sort(right)


    def merge(self, left, right):
        result = []
        i = j = 0

        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                result.append(left[i])
                i += 1
            else:
                result.append(right[j])
                j += 1

        result.extend(left[i:])
        result.extend(right[j:])
        return result
    
    def merge_sort(self, arr: List[int]) -> List[int]:
        if len(arr) <= 1:
            return arr

        mid = len(arr) // 2
        left = self.merge_sort(arr[:mid])
        right = self.merge_sort(arr[mid:])

        return self.merge(left, right)

    

    # Запуск алгоритма с измерением времени
    def run_algorithm(self, algorithm: Callable[[List[int]], List[int]]):
        if not self.data:
            self.log_message("Сначала сгенерируйте данные!")
            return

        # Работаем с копией данных
        data_copy = self.original_data.copy()

        start_time = time.time()
        sorted_data = algorithm(data_copy)
        end_time = time.time()

        execution_time = end_time - start_time
        self.log_message(f"{algorithm.__name__}: {execution_time:.6f} секунд")

    # Пакетное тестирование
    def batch_test(self):
        if not self.data:
            self.log_message("Сначала сгенерируйте данные!")
            return

        algorithms = [
            (self.bubble_sort, "Сортировка пузырьком"),
            (self.insertion_sort, "Сортировка вставками"),
            (self.selection_sort, "Сортировка выбором"),
            (self.heap_sort, "Пирамидальная сортировка"),
            (self.quick_sort, "Быстрая сортировка"),
            (self.merge_sort, "Сортировка слиянием")
        ]

        self.log_message("\n" + "="*50)
        self.log_message("ПАКЕТНОЕ ТЕСТИРОВАНИЕ")
        self.log_message("="*50)

        for algorithm, name in algorithms:
            data_copy = self.original_data.copy()

            start_time = time.time()
            sorted_data = algorithm(data_copy)
            end_time = time.time()

            execution_time = end_time - start_time
            self.log_message(f"{name}: {execution_time:.6f} секунд")
        
        self.log_message("\n" + "="*50)
        self.log_message("ПАКЕТНОЕ ТЕСТИРОВАНИЕ - КОНЕЦ")
        self.log_message("="*50)

    # Логирование сообщений
    def log_message(self, message: str):
        self.result_text.insert(tk.END, message + "\n")
        self.result_text.see(tk.END)

# Запуск приложения
if __name__ == "__main__":
    root = tk.Tk()
    app = SortingTester(root)
    root.mainloop()
