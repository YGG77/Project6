"""
ЭКСПЕРТНАЯ СИСТЕМА ДЛЯ ООО "ДМУ"
Система выбора технологии укрепления земляного полотна
ВЕРСИЯ 2.0 - ИСПРАВЛЕННАЯ
"""

class ExpertSystem:
    """
    Класс экспертной системы для выбора технологии укрепления земляного полотна
    """

    def __init__(self):
        """
        Инициализация экспертной системы
        """
        self.facts = {}
        self.recommendations = []
        self.activated_rules = []

        # Исправленные правила с корректными условиями
        self.rules = [
            {
                "id": "R1",
                "name": "Слабые водонасыщенные грунты",
                "conditions": [
                    ("тип-грунта", "in", ["торф", "плывун"]),
                    ("уровень-вод", "in", ["высокий", "средний"])
                ],
                "actions": {
                    "технология": "Полная замена слабого грунта с устройством песчано-щебеночной подушки и геотекстиля",
                    "уверенность": 90,
                    "материал": "геотекстиль",
                    "обоснование": [
                        "Требуется предотвратить выпор и просадку основания",
                        "Слабый грунт не обеспечит несущую способность",
                        "Высокий УГВ требует дренажа"
                    ]
                }
            },
            {
                "id": "R2",
                "name": "Пучинистые грунты под высокие нагрузки",
                "conditions": [
                    ("тип-грунта", "in", ["глина", "суглинок"]),
                    ("категория-дороги", "in", ["I-Б", "I-А"]),  # Исправлено
                    ("уровень-вод", "in", ["средний", "низкий"])
                ],
                "actions": {
                    "технология": "Стабилизация грунта вяжущими (цемент) с устройством морозозащитного слоя",
                    "уверенность": 85,
                    "материал": "цемент",
                    "обоснование": [
                        "Повышение несущей способности пучинистого грунта",
                        "Снижение морозного пучения для тяжелых нагрузок",
                        "Обеспечение требуемого модуля упругости"
                    ]
                }
            },
            {
                "id": "R3",
                "name": "Дренаж на участках с уклоном",
                "conditions": [
                    ("уровень-вод", "in", ["высокий", "средний"]),
                    ("уклон-местности", "==", "значительный"),
                    ("доступные-материалы", "==", "щебень")  # Исправлено с "содержит" на "=="
                ],
                "actions": {
                    "технология": "Устройство дренирующего слоя из крупного щебня с продольными дренами",
                    "уверенность": 75,
                    "материал": "щебень",
                    "обоснование": [
                        "Отвод воды для предотвращения размыва",
                        "Снижение капиллярного поднятия влаги",
                        "Стабилизация основания на сложном рельефе"
                    ]
                }
            },
            {
                "id": "R4",
                "name": "Экономичное решение для легких дорог",
                "conditions": [
                    ("тип-грунта", "in", ["песок", "супесь"]),
                    ("категория-дороги", "in", ["IV", "V"]),  # Исправлено
                    ("уровень-вод", "==", "низкий"),
                    ("бюджет", "==", "ограничен")  # Исправлено: должно быть "ограничен", а не "неограничен"
                ],
                "actions": {
                    "технология": "Уплотнение природного грунта с поверхностным укреплением органо-минеральными смесями",
                    "уверенность": 70,
                    "материал": "битумная-эмульсия",
                    "обоснование": [
                        "Достаточная несущая способность при минимальных затратах",
                        "Стабильный грунт основания",
                        "Экономия на дорогих материалах"
                    ]
                }
            }
        ]

    def add_fact(self, parameter, value):
        """
        Добавление факта в базу знаний
        """
        self.facts[parameter] = value
        print(f"✓ Добавлен факт: {parameter} = {value}")

    def check_condition(self, fact_name, operator, expected):
        """
        Проверка условия правила (исправленная версия)
        """
        if fact_name not in self.facts:
            return False

        actual_value = self.facts[fact_name]

        try:
            if operator == "==":
                return actual_value == expected
            elif operator == "in":
                return actual_value in expected
            elif operator == "contains":
                # Проверяем, содержится ли expected в actual_value
                # Если actual_value - строка, проверяем подстроку
                # Если actual_value - список, проверяем наличие элемента
                if isinstance(actual_value, str):
                    return expected in actual_value
                elif isinstance(actual_value, list):
                    return expected in actual_value
                else:
                    return str(expected) in str(actual_value)
            else:
                return False
        except Exception as e:
            print(f"Ошибка при проверке условия: {e}")
            return False

    def run_inference(self):
        """
        Запуск механизма логического вывода (исправленная версия)
        """
        print("\n" + "="*50)
        print("ЗАПУСК МЕХАНИЗМА ЛОГИЧЕСКОГО ВЫВОДА...")
        print("="*50)

        self.recommendations = []
        self.activated_rules = []

        # Проходим по всем правилам
        for rule in self.rules:
            rule_activated = True

            # Выводим отладочную информацию
            print(f"\nПроверка правила {rule['id']} ({rule['name']}):")

            # Проверяем все условия правила
            for condition in rule["conditions"]:
                fact_name, operator, expected = condition

                # Проверяем наличие факта
                if fact_name not in self.facts:
                    print(f"  ✗ Факт '{fact_name}' отсутствует")
                    rule_activated = False
                    break

                # Проверяем условие
                condition_result = self.check_condition(fact_name, operator, expected)
                fact_value = self.facts[fact_name]

                if condition_result:
                    print(f"  ✓ {fact_name} = {fact_value} удовлетворяет условию ({operator} {expected})")
                else:
                    print(f"  ✗ {fact_name} = {fact_value} НЕ удовлетворяет условию ({operator} {expected})")
                    rule_activated = False
                    break

            # Если все условия выполнены, активируем правило
            if rule_activated:
                print(f"  → Правило {rule['id']} АКТИВИРОВАНО!")
                self.activated_rules.append(rule["id"])

                # Добавляем рекомендацию
                recommendation = rule["actions"].copy()
                recommendation["id"] = rule["id"]
                recommendation["название-правила"] = rule["name"]
                self.recommendations.append(recommendation)
            else:
                print(f"  → Правило {rule['id']} НЕ активировано")

        # Сортируем рекомендации по убыванию уверенности
        self.recommendations.sort(key=lambda x: x["уверенность"], reverse=True)

        print(f"\n" + "="*50)
        print(f"ИТОГ: Активировано правил: {len(self.activated_rules)}")
        print("="*50)

        return len(self.recommendations) > 0

    def display_menu(self):
        """
        Отображение главного меню
        """
        print("\n" + "="*50)
        print("   ЭКСПЕРТНАЯ СИСТЕМА ООО 'ДМУ'")
        print("   'ДОРОЖНЫЙ ТЕХНОЛОГ' v2.0 (исправленная)")
        print("="*50)
        print("\nГЛАВНОЕ МЕНЮ:")
        print("1. Ввести данные и получить рекомендации")
        print("2. Объяснить рекомендацию")
        print("3. Показать введенные данные")
        print("4. Запустить тестирование")
        print("5. Выход")

    def input_data(self):
        """
        Ввод данных пользователем (исправленная версия)
        """
        print("\n" + "="*50)
        print("ВВЕДИТЕ ДАННЫЕ ПО УЧАСТКУ СТРОИТЕЛЬСТВА:")
        print("="*50)

        # Сбрасываем старые данные
        self.facts = {}

        # Тип грунта
        print("\n1. Основной тип грунта в основании:")
        print("   1 - Песок")
        print("   2 - Супесь")
        print("   3 - Суглинок")
        print("   4 - Глина")
        print("   5 - Торф")
        print("   6 - Плывун")
        choice = input("   Выбор: ").strip()

        soil_map = {"1": "песок", "2": "супесь", "3": "суглинок",
                   "4": "глина", "5": "торф", "6": "плывун"}
        soil = soil_map.get(choice, "суглинок")
        self.add_fact("тип-грунта", soil)

        # Уровень грунтовых вод
        print("\n2. Уровень грунтовых вод:")
        print("   1 - Низкий (>3м от поверхности)")
        print("   2 - Средний (1.5-3м)")
        print("   3 - Высокий (<1.5м)")
        choice = input("   Выбор: ").strip()

        water_map = {"1": "низкий", "2": "средний", "3": "высокий"}
        water = water_map.get(choice, "средний")
        self.add_fact("уровень-вод", water)

        # Категория дороги
        print("\n3. Проектная категория дороги / нагрузка:")
        print("   1 - I-А (магистраль, очень высокая)")
        print("   2 - I-Б (магистраль, очень высокая)")
        print("   3 - II (улично-дорожная сеть, высокая)")
        print("   4 - III (улично-дорожная сеть, высокая)")
        print("   5 - IV (местные дороги, низкая)")
        print("   6 - V (местные дороги, низкая)")
        choice = input("   Выбор: ").strip()

        road_map = {"1": "I-А", "2": "I-Б", "3": "II", "4": "III", "5": "IV", "6": "V"}
        road = road_map.get(choice, "III")
        self.add_fact("категория-дороги", road)

        # Уклон местности
        print("\n4. Наличие значительного уклона (>5%):")
        print("   1 - Да")
        print("   2 - Нет")
        choice = input("   Выбор: ").strip()

        slope = "значительный" if choice == "1" else "ровный"
        self.add_fact("уклон-местности", slope)

        # Доступные материалы
        print("\n5. Доступные основные материалы в регионе:")
        print("   1 - Цемент")
        print("   2 - Щебень")
        print("   3 - Песок")
        print("   4 - Геотекстиль")
        print("   5 - Битумная эмульсия")
        print("   6 - Все материалы доступны")
        choice = input("   Выбор: ").strip()

        materials_map = {
            "1": "цемент", "2": "щебень", "3": "песок",
            "4": "геотекстиль", "5": "битумная-эмульсия", "6": "все"
        }
        materials = materials_map.get(choice, "все")
        self.add_fact("доступные-материалы", materials)

        # Бюджет
        print("\n6. Ограничения по бюджету:")
        print("   1 - Бюджет ограничен")
        print("   2 - Бюджет стандартный")
        print("   3 - Приоритет - надежность (бюджет не ограничен)")
        choice = input("   Выбор: ").strip()

        budget_map = {"1": "ограничен", "2": "стандартный", "3": "неограничен"}
        budget = budget_map.get(choice, "стандартный")
        self.add_fact("бюджет", budget)

        print("\n" + "="*50)
        print("ВВОД ДАННЫХ ЗАВЕРШЕН")
        print("="*50)

    def display_results(self):
        """
        Отображение результатов
        """
        if not self.recommendations:
            print("\n⚠ Система не смогла подобрать технологию для заданных условий.")
            print("  Возможные причины:")
            print("  1. Введенные данные не соответствуют ни одному правилу")
            print("  2. Не все необходимые факты были введены")
            print("  3. Условия слишком специфичны")
            print("\n  Рекомендуется консультация с главным инженером ООО 'ДМУ'.")
            return

        print("\n" + "="*60)
        print("   АНАЛИЗ ВЫПОЛНЕН. РЕКОМЕНДАЦИИ СИСТЕМЫ:")
        print("="*60)

        for i, rec in enumerate(self.recommendations, 1):
            print(f"\n[ПРИОРИТЕТ {i}: Уверенность {rec['уверенность']}%]")
            print(f"**{rec['технология']}**")
            print(f"- Ключевой материал: {rec['материал']}")
            print(f"- Обоснование:")
            for reason in rec['обоснование']:
                print(f"  • {reason}")
            print(f"- Сформировано правилом: {rec['id']} ({rec['название-правила']})")
            print("-" * 40)

    def explain_recommendation(self, rec_number):
        """
        Объяснение процесса принятия решений
        """
        if rec_number < 1 or rec_number > len(self.recommendations):
            print("⚠ Ошибка: неверный номер рекомендации")
            return

        rec = self.recommendations[rec_number - 1]
        rule_id = rec['id']

        # Находим правило по ID
        rule = None
        for r in self.rules:
            if r["id"] == rule_id:
                rule = r
                break

        if not rule:
            print("⚠ Ошибка: правило не найдено")
            return

        print("\n" + "="*60)
        print(f"   ОБЪЯСНЕНИЕ РЕКОМЕНДАЦИИ #{rec_number}:")
        print("="*60)

        print(f"\nРекомендация: {rec['технология']}")
        print(f"Уверенность: {rec['уверенность']}%")
        print(f"\nАктивировано правило: {rule['id']} - {rule['name']}")

        print("\nУсловия правила и фактические значения:")
        for condition in rule["conditions"]:
            fact_name, operator, expected = condition
            current_value = self.facts.get(fact_name, "не задано")
            print(f"  • {fact_name}: {current_value} (требуется: {operator} {expected})")

        print("\nЛогическая цепочка:")
        print("  1. Система проверила все факты в базе знаний")
        print("  2. Было обнаружено совпадение с условиями правила", rule["id"])
        print("  3. Правило активировано и добавило рекомендацию")
        print("  4. Рекомендация ранжирована по уровню уверенности")

        input("\nНажмите Enter для продолжения...")

    def show_facts(self):
        """
        Показать все введенные факты
        """
        print("\n" + "="*40)
        print("   ВВЕДЕННЫЕ ДАННЫЕ:")
        print("="*40)

        if not self.facts:
            print("  Данные не введены")
            return

        for param, value in self.facts.items():
            print(f"  {param}: {value}")

    def run_tests(self):
        """
        Тестирование системы на различных сценариях (исправленная версия)
        """
        print("\n" + "="*60)
        print("   ТЕСТИРОВАНИЕ ЭКСПЕРТНОЙ СИСТЕМЫ v2.0")
        print("="*60)

        test_cases = [
            {
                "name": "Тест 1: Слабый грунт + высокий УГВ (должен активировать R1)",
                "facts": {
                    "тип-грунта": "торф",
                    "уровень-вод": "высокий",
                    "категория-дороги": "III",  # Не важно для R1
                    "уклон-местности": "ровный",
                    "доступные-материалы": "все",
                    "бюджет": "стандартный"
                },
                "expected_rules": ["R1"]
            },
            {
                "name": "Тест 2: Пучинистый грунт + высокая нагрузка (должен активировать R2)",
                "facts": {
                    "тип-грунта": "глина",
                    "уровень-вод": "средний",
                    "категория-дороги": "I-Б",  # Высокая категория
                    "уклон-местности": "ровный",
                    "доступные-материалы": "цемент",
                    "бюджет": "неограничен"
                },
                "expected_rules": ["R2"]
            },
            {
                "name": "Тест 3: Дренаж для уклона (должен активировать R3)",
                "facts": {
                    "тип-грунта": "суглинок",
                    "уровень-вод": "высокий",
                    "категория-дороги": "III",
                    "уклон-местности": "значительный",
                    "доступные-материалы": "щебень",  # Точное совпадение
                    "бюджет": "стандартный"
                },
                "expected_rules": ["R1", "R3"]  # R1 тоже должен активироваться
            },
            {
                "name": "Тест 4: Экономичное решение (должен активировать R4)",
                "facts": {
                    "тип-грунта": "песок",
                    "уровень-вод": "низкий",
                    "категория-дороги": "V",  # Низкая категория
                    "уклон-местности": "ровный",
                    "доступные-материалы": "битумная-эмульсия",
                    "бюджет": "ограничен"  # Ограниченный бюджет
                },
                "expected_rules": ["R4"]
            },
            {
                "name": "Тест 5: Сложный случай - несколько правил",
                "facts": {
                    "тип-грунта": "глина",
                    "уровень-вод": "высокий",
                    "категория-дороги": "I-Б",
                    "уклон-местности": "значительный",
                    "доступные-материалы": "щебень",
                    "бюджет": "неограничен"
                },
                "expected_rules": ["R1", "R2", "R3"]  # Должны активироваться несколько правил
            }
        ]

        all_passed = True
        passed_tests = 0
        total_tests = len(test_cases)

        for i, test in enumerate(test_cases, 1):
            print(f"\n{'='*60}")
            print(f"ТЕСТ {i}: {test['name']}")
            print(f"{'='*60}")

            # Сбрасываем факты и загружаем тестовые
            self.facts = test["facts"].copy()

            # Показываем тестовые данные
            print("Тестовые данные:")
            for param, value in self.facts.items():
                print(f"  {param}: {value}")

            # Запускаем вывод
            has_results = self.run_inference()

            # Проверяем результаты
            activated_ids = [rec["id"] for rec in self.recommendations]

            if not has_results and not test['expected_rules']:
                print(f"✓ Тест {i} пройден: как и ожидалось, рекомендаций нет")
                passed_tests += 1
            elif has_results:
                # Проверяем, активировались ли ожидаемые правила
                expected_set = set(test["expected_rules"])
                actual_set = set(activated_ids)

                if expected_set == actual_set:
                    print(f"✓ Тест {i} пройден. Активированы правила: {', '.join(activated_ids)}")
                    passed_tests += 1
                else:
                    print(f"✗ Тест {i} не пройден.")
                    print(f"  Ожидалось: {', '.join(test['expected_rules'])}")
                    print(f"  Получено: {', '.join(activated_ids)}")

                    # Показываем различия
                    missing = expected_set - actual_set
                    extra = actual_set - expected_set

                    if missing:
                        print(f"  Отсутствуют правила: {', '.join(missing)}")
                    if extra:
                        print(f"  Лишние правила: {', '.join(extra)}")

                    all_passed = False
            else:
                print(f"✗ Тест {i} не пройден: ожидались правила, но рекомендаций нет")
                all_passed = False

        print("\n" + "="*60)
        print(f"   РЕЗУЛЬТАТЫ ТЕСТИРОВАНИЯ:")
        print(f"   Пройдено: {passed_tests} из {total_tests}")
        print("="*60)

        if all_passed and passed_tests == total_tests:
            print("   ВСЕ ТЕСТЫ ПРОЙДЕНЫ УСПЕШНО! ✓")
        else:
            print("   НЕКОТОРЫЕ ТЕСТЫ НЕ ПРОЙДЕНЫ!")
            print("   Проверьте логику правил и условия.")

        print("="*60)

        input("\nНажмите Enter для продолжения...")

    def run(self):
        """
        Главный цикл программы
        """
        print("Загрузка экспертной системы ООО 'ДМУ' v2.0...")
        print("Система выбора технологии укрепления земляного полотна")

        while True:
            self.display_menu()
            choice = input("\nВыберите действие (1-5): ").strip()

            if choice == "1":
                # Ввод данных и получение рекомендаций
                self.facts = {}
                self.recommendations = []
                self.activated_rules = []

                self.input_data()

                # Запуск механизма вывода
                if self.run_inference():
                    self.display_results()
                else:
                    print("\n⚠ Не удалось сформировать рекомендации.")
                    print("Попробуйте ввести другие данные или запустите тестирование для проверки.")

                input("\nНажмите Enter для продолжения...")

            elif choice == "2":
                # Объяснение рекомендации
                if not self.recommendations:
                    print("\n⚠ Сначала получите рекомендации (пункт 1)")
                    input("Нажмите Enter для продолжения...")
                else:
                    print(f"\nДоступно рекомендаций: {len(self.recommendations)}")
                    try:
                        rec_num = int(input("Введите номер рекомендации для объяснения: "))
                        self.explain_recommendation(rec_num)
                    except ValueError:
                        print("⚠ Ошибка: введите число")

            elif choice == "3":
                # Показать введенные данные
                self.show_facts()
                input("\nНажмите Enter для продолжения...")

            elif choice == "4":
                # Запустить тестирование
                self.run_tests()

            elif choice == "5":
                # Выход
                print("\nСпасибо за использование экспертной системы ООО 'ДМУ'!")
                print("До свидания!")
                break

            else:
                print("⚠ Неверный выбор. Попробуйте снова.")
                input("Нажмите Enter для продолжения...")


# ============================================
# ЗАПУСК ПРОГРАММЫ
# ============================================

if __name__ == "__main__":
    # Создаем экземпляр экспертной системы
    expert_system = ExpertSystem()

    # Запускаем систему
    expert_system.run()