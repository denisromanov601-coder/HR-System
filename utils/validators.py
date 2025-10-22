"""
Модуль валидации данных для HR-системы.

Содержит комплексные валидаторы для проверки корректности данных кандидатов
с детализированными сообщениями об ошибках.
"""
import re
from typing import Dict, List, Tuple, Optional


class ValidationError(Exception):
    """
    Исключение для ошибок валидации с детализированными сообщениями.
    
    Attributes:
        message: Основное сообщение об ошибке
        details: Детализированная информация об ошибке
        field: Поле в котором произошла ошибка
    """
    
    def __init__(self, message: str, details: str = "", field: str = ""):
        super().__init__(message)
        self.message = message
        self.details = details
        self.field = field
    
    def __str__(self) -> str:
        if self.details:
            return f"{self.message} ({self.details})"
        return self.message


class CandidateValidator:
    """
    Класс для комплексной валидации данных кандидатов.
    
    Предоставляет методы для проверки корректности всех полей кандидата
    с детализированными сообщениями об ошибках.
    """
    
    # Регулярные выражения для валидации
    NAME_REGEX = re.compile(r'^[A-Za-zА-Яа-я\-\.]{2,100}$')
    EMAIL_REGEX = re.compile(r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$')
    PHONE_REGEX = re.compile(r'^\+?[1-9]\d{1,14}$')
    
    def __init__(self):
        """Инициализирует валидатор с настройками по умолчанию."""
        self.min_age = 16
        self.max_age = 100
        self.max_name_length = 120
        self.max_email_length = 255
    
    def validate_full_name(self, full_name: str) -> Tuple[bool, List[str]]:
        """
        Валидирует полное имя кандидата.
        
        Args:
            full_name: Полное имя для проверки
            
        Returns:
            Кортеж (успех, список ошибок)
        """
        errors = []
        
        if not full_name:
            errors.append("ФИО не может быть пустым")
            return False, errors
        
        # Проверка длины
        if len(full_name) > self.max_name_length:
            errors.append(f"ФИО слишком длинное (максимум {self.max_name_length} символов)")
        
        # Проверка формата (допускаются буквы, пробелы, дефисы, точки)
        if not self.NAME_REGEX.match(full_name):
            errors.append("ФИО может содержать только буквы, пробелы, дефисы и точки")
        
        # Проверка наличия хотя бы двух слов (имя и фамилия)
        name_parts = full_name.strip().split()
        if len(name_parts) < 2:
            errors.append("Укажите имя и фамилию (минимум 2 слова)")
        
        # Проверка на минимальную длину каждого слова
        for part in name_parts:
            if len(part) < 2:
                errors.append("Каждая часть имени должна содержать минимум 2 символа")
            # Более мягкая проверка регистра
            if part and not part[0].isupper():
                errors.append("Каждое слово в ФИО должно начинаться с заглавной буквы")
        
        return len(errors) == 0, errors
    
    def validate_age(self, age: int) -> Tuple[bool, List[str]]:
        """
        Валидирует возраст кандидата.
        
        Args:
            age: Возраст для проверки
            
        Returns:
            Кортеж (успех, список ошибок)
        """
        errors = []
        
        if not isinstance(age, int):
            errors.append("Возраст должен быть целым числом")
            return False, errors
        
        if age < self.min_age:
            errors.append(f"Возраст должен быть не менее {self.min_age} лет")
        
        if age > self.max_age:
            errors.append(f"Возраст должен быть не более {self.max_age} лет")
        
        # Проверка на реалистичный возраст для работы
        if age < 16:
            errors.append("Возраст слишком мал для трудоустройства")
        elif age > 65:
            errors.append("Возраст близок к пенсионному")
        
        return len(errors) == 0, errors
    
    def validate_email(self, email: str) -> Tuple[bool, List[str]]:
        """
        Валидирует email адрес кандидата.
        
        Args:
            email: Email для проверки
            
        Returns:
            Кортеж (успех, список ошибок)
        """
        errors = []
        
        if not email:
            errors.append("Email не может быть пустым")
            return False, errors
        
        # Проверка длины
        if len(email) > self.max_email_length:
            errors.append(f"Email слишком длинный (максимум {self.max_email_length} символов)")
        
        # Базовая проверка формата регулярным выражением
        if not self.EMAIL_REGEX.match(email):
            errors.append("Неверный формат email адреса")
        
        # Проверка домена
        if '@' in email:
            domain = email.split('@')[1]
            if domain in ['example.com', 'test.com', 'localhost']:
                errors.append("Использован тестовый домен email")
            
            # Проверка популярных доменов (предупреждение, не ошибка)
            popular_domains = ['gmail.com', 'yahoo.com', 'hotmail.com', 'outlook.com', 'mail.ru', 'yandex.ru', 'alabuga.ru', 'space.com']
            if not any(domain.endswith(pop_domain) for pop_domain in popular_domains):
                # Это предупреждение, а не ошибка
                pass
        
        return len(errors) == 0, errors
    
    def validate_phone(self, phone: str) -> Tuple[bool, List[str]]:
        """
        Валидирует номер телефона кандидата.
        
        Args:
            phone: Номер телефона для проверки
            
        Returns:
            Кортеж (успех, список ошибок)
        """
        errors = []
        
        if not phone:
            return True, errors  # Телефон не обязателен
        
        # Удаление всех нецифровых символов кроме +
        cleaned_phone = re.sub(r'[^\d+]', '', phone)
        
        if not self.PHONE_REGEX.match(cleaned_phone):
            errors.append("Неверный формат номера телефона")
        
        # Проверка длины
        if len(cleaned_phone) < 10:
            errors.append("Слишком короткий номер телефона")
        elif len(cleaned_phone) > 17:
            errors.append("Слишком длинный номер телефона")
        
        return len(errors) == 0, errors
    
    def validate_salary_expectation(self, salary: Optional[float]) -> Tuple[bool, List[str]]:
        """
        Валидирует ожидания по зарплате.
        
        Args:
            salary: Ожидаемая зарплата
            
        Returns:
            Кортеж (успех, список ошибок)
        """
        errors = []
        
        if salary is None:
            return True, errors  # Зарплата не обязательна
        
        if not isinstance(salary, (int, float)):
            errors.append("Зарплата должна быть числом")
            return False, errors
        
        if salary < 0:
            errors.append("Зарплата не может быть отрицательной")
        
        if salary < 10000:
            errors.append("Зарплата ниже минимального разумного уровня")
        elif salary > 2500000:
            errors.append("Зарплата превышает разумный предел")
        
        return len(errors) == 0, errors
    
    def validate_experience(self, experience_years: Optional[int]) -> Tuple[bool, List[str]]:
        """
        Валидирует опыт работы в годах.
        
        Args:
            experience_years: Опыт работы в годах
            
        Returns:
            Кортеж (успех, список ошибок)
        """
        errors = []
        
        if experience_years is None:
            return True, errors  # Опыт не обязателен
        
        if not isinstance(experience_years, int):
            errors.append("Опыт работы должен быть целым числом")
            return False, errors
        
        if experience_years < 0:
            errors.append("Опыт работы не может быть отрицательным")
        
        if experience_years > 45:
            errors.append("Слишком большой опыт работы")
        
        return len(errors) == 0, errors
    
    def validate_candidate_data(self, full_name: str, age: int, email: str, 
                              phone: str = "", salary: Optional[float] = None,
                              experience_years: Optional[int] = None) -> Dict[str, List[str]]:
        """
        Комплексная валидация всех данных кандидата.
        
        Args:
            full_name: Полное имя кандидата
            age: Возраст кандидата
            email: Email кандидата
            phone: Телефон кандидата (опционально)
            salary: Ожидаемая зарплата (опционально)
            experience_years: Опыт работы в годах (опционально)
            
        Returns:
            Словарь с ошибками по полям
        """
        errors = {}
        
        # Валидация ФИО
        name_valid, name_errors = self.validate_full_name(full_name)
        if not name_valid:
            errors['full_name'] = name_errors
        
        # Валидация возраста
        age_valid, age_errors = self.validate_age(age)
        if not age_valid:
            errors['age'] = age_errors
        
        # Валидация email
        email_valid, email_errors = self.validate_email(email)
        if not email_valid:
            errors['email'] = email_errors
        
        # Валидация телефона (если предоставлен)
        if phone:
            phone_valid, phone_errors = self.validate_phone(phone)
            if not phone_valid:
                errors['phone'] = phone_errors
        
        # Валидация зарплаты (если предоставлена)
        if salary is not None:
            salary_valid, salary_errors = self.validate_salary_expectation(salary)
            if not salary_valid:
                errors['salary'] = salary_errors
        
        # Валидация опыта (если предоставлен)
        if experience_years is not None:
            experience_valid, experience_errors = self.validate_experience(experience_years)
            if not experience_valid:
                errors['experience'] = experience_errors
        
        return errors
    
    def validate_and_clean_full_name(self, full_name: str) -> str:
        """
        Валидирует и очищает полное имя.
        
        Args:
            full_name: Исходное полное имя
            
        Returns:
            Очищенное полное имя
            
        Raises:
            ValidationError: Если имя не прошло валидацию
        """
        # Очистка лишних пробелов
        cleaned_name = ' '.join(full_name.strip().split())
        
        # Проверка валидности
        is_valid, errors = self.validate_full_name(cleaned_name)
        if not is_valid:
            raise ValidationError(
                "Неверный формат ФИО", 
                "; ".join(errors),
                "full_name"
            )
        
        # Приведение к правильному регистру (каждое слово с заглавной)
        name_parts = cleaned_name.split()
        capitalized_parts = []
        for part in name_parts:
            if part:  # Проверка на пустую строку
                capitalized_parts.append(part.capitalize())
        
        return ' '.join(capitalized_parts)
    
    def validate_and_clean_email(self, email: str) -> str:
        """
        Валидирует и очищает email.
        
        Args:
            email: Исходный email
            
        Returns:
            Очищенный email в нижнем регистре
            
        Raises:
            ValidationError: Если email не прошел валидацию
        """
        cleaned_email = email.strip().lower()
        
        is_valid, errors = self.validate_email(cleaned_email)
        if not is_valid:
            raise ValidationError(
                "Неверный формат email",
                "; ".join(errors),
                "email"
            )
        
        return cleaned_email
    
    def validate_and_clean_age(self, age_str: str) -> int:
        """
        Валидирует и преобразует возраст.
        
        Args:
            age_str: Строка с возрастом
            
        Returns:
            Возраст как целое число
            
        Raises:
            ValidationError: Если возраст не прошел валидацию
        """
        try:
            age = int(age_str.strip())
        except (ValueError, TypeError):
            raise ValidationError(
                "Возраст должен быть числом",
                "Укажите целое число",
                "age"
            )
        
        is_valid, errors = self.validate_age(age)
        if not is_valid:
            raise ValidationError(
                "Неверный возраст",
                "; ".join(errors),
                "age"
            )
        
        return age


# Создание глобального экземпляра валидатора
validator = CandidateValidator()