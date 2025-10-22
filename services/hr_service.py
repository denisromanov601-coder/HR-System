"""
Модуль сервиса HR-системы с улучшенными уведомлениями и валидацией.

Содержит бизнес-логику приложения, обработку уведомлений с оформлением
и координацию работы между репозиторием и пользовательским интерфейсом.
"""
from typing import List, Optional, Dict, Any

from models.candidate import Candidate, CandidateStatus
from repositories.candidate_repository import CandidateRepository
from utils.logger import setup_logger
from utils.validators import validator, ValidationError


class HRService:
    """
    Сервисный слой HR-системы с улучшенными уведомлениями и валидацией.
    
    Реализует бизнес-логику, обработку уведомлений с визуальными элементами
    и служит прослойкой между репозиторием и пользовательским интерфейсом.
    """
    
    def __init__(self, repository: CandidateRepository):
        """
        Инициализирует HR-сервис.
        
        Args:
            repository: Репозиторий для работы с данными кандидатов
        """
        self.repository = repository
        self.logger = setup_logger()
    
    def validate_and_add_candidate(self, full_name: str, age: int, email: str, 
                                 status: CandidateStatus, phone: str = "",
                                 salary: Optional[float] = None,
                                 experience_years: Optional[int] = None) -> Candidate:
        """
        Валидирует и добавляет нового кандидата в систему.
        
        Args:
            full_name: Полное имя кандидата
            age: Возраст кандидата
            email: Электронная почта
            status: Начальный статус кандидата
            phone: Номер телефона (опционально)
            salary: Ожидаемая зарплата (опционально)
            experience_years: Опыт работы в годах (опционально)
            
        Returns:
            Созданный объект кандидата
            
        Raises:
            ValidationError: Если данные не прошли валидацию
            Exception: При других ошибках добавления кандидата
        """
        try:
            # Комплексная валидация всех данных
            validation_errors = validator.validate_candidate_data(
                full_name, age, email, phone, salary, experience_years
            )
            
            if validation_errors:
                error_messages = []
                for field, errors in validation_errors.items():
                    field_errors = "; ".join(errors)
                    error_messages.append(f"{field}: {field_errors}")
                
                raise ValidationError(
                    "Ошибки валидации данных кандидата",
                    " | ".join(error_messages)
                )
            
            # Очистка и нормализация данных
            cleaned_full_name = validator.validate_and_clean_full_name(full_name)
            cleaned_email = validator.validate_and_clean_email(email)
            
            # Проверка уникальности email
            existing_candidates = self.repository.search_candidates(cleaned_email)
            if existing_candidates:
                raise ValidationError(
                    "Кандидат с таким email уже существует",
                    f"Email {cleaned_email} уже используется",
                    "email"
                )
            
            # Создание и добавление кандидата
            candidate = Candidate(
                id=0,
                full_name=cleaned_full_name,
                age=age,
                email=cleaned_email,
                status=status,
                phone=phone.strip() if phone else None,
                salary_expectation=salary,
                experience_years=experience_years
            )
            
            self.repository.add_candidate(candidate)
            self._send_success_notification(
                f"Кандидат {candidate.full_name} успешно добавлен (ID: {candidate.id})"
            )
            
            return candidate
            
        except ValidationError:
            raise  # Пробрасываем ValidationError без изменений
        except Exception as e:
            self.logger.error(f"Error adding candidate: {e}")
            self._send_error_notification(f"Ошибка при добавлении кандидата: {e}")
            raise
    
    def add_candidate(self, full_name: str, age: int, email: str, status: CandidateStatus) -> Candidate:
        """
        Добавляет нового кандидата в систему (старая версия для обратной совместимости).
        
        Args:
            full_name: Полное имя кандидата
            age: Возраст кандидата
            email: Электронная почта
            status: Начальный статус кандидата
            
        Returns:
            Созданный объект кандидата
        """
        return self.validate_and_add_candidate(full_name, age, email, status)
    
    def get_all_candidates(self) -> List[Candidate]:
        """
        Возвращает всех кандидатов.
        
        Returns:
            Список всех кандидатов в системе
        """
        return self.repository.get_all_candidates()
    
    def get_candidate_by_id(self, candidate_id: int) -> Optional[Candidate]:
        """
        Находит кандидата по ID.
        
        Args:
            candidate_id: ID кандидата для поиска
            
        Returns:
            Найденный кандидат или None
        """
        return self.repository.get_candidate_by_id(candidate_id)
    
    def update_candidate(self, candidate_id: int, **kwargs) -> bool:
        """
        Обновляет данные кандидата с валидацией.
        
        Args:
            candidate_id: ID кандидата для обновления
            **kwargs: Поля и значения для обновления
            
        Returns:
            True если обновление успешно, False если кандидат не найден или ошибка валидации
        """
        try:
            candidate = self.get_candidate_by_id(candidate_id)
            if not candidate:
                self._send_error_notification(f"Кандидат с ID {candidate_id} не найден")
                return False
            
            # Валидация только изменяемых полей
            validation_errors = {}
            
            if 'full_name' in kwargs:
                name_valid, name_errors = validator.validate_full_name(kwargs['full_name'])
                if not name_valid:
                    validation_errors['full_name'] = name_errors
            
            if 'age' in kwargs:
                age_valid, age_errors = validator.validate_age(kwargs['age'])
                if not age_valid:
                    validation_errors['age'] = age_errors
            
            if 'email' in kwargs:
                email_valid, email_errors = validator.validate_email(kwargs['email'])
                if not email_valid:
                    validation_errors['email'] = email_errors
                
                # Проверка уникальности email (исключая текущего кандидата)
                if email_valid:
                    existing_candidates = self.repository.search_candidates(kwargs['email'])
                    if existing_candidates and any(c.id != candidate_id for c in existing_candidates):
                        validation_errors['email'] = ["Кандидат с таким email уже существует"]
            
            if 'phone' in kwargs and kwargs['phone']:
                phone_valid, phone_errors = validator.validate_phone(kwargs['phone'])
                if not phone_valid:
                    validation_errors['phone'] = phone_errors
            
            if 'salary_expectation' in kwargs and kwargs['salary_expectation'] is not None:
                salary_valid, salary_errors = validator.validate_salary_expectation(kwargs['salary_expectation'])
                if not salary_valid:
                    validation_errors['salary_expectation'] = salary_errors
            
            if 'experience_years' in kwargs and kwargs['experience_years'] is not None:
                experience_valid, experience_errors = validator.validate_experience(kwargs['experience_years'])
                if not experience_valid:
                    validation_errors['experience_years'] = experience_errors
            
            if validation_errors:
                error_messages = []
                for field, errors in validation_errors.items():
                    field_errors = "; ".join(errors)
                    error_messages.append(f"{field}: {field_errors}")
                
                raise ValidationError(
                    "Ошибки валидации при обновлении",
                    " | ".join(error_messages)
                )
            
            # Очистка обновляемых данных
            if 'full_name' in kwargs:
                kwargs['full_name'] = validator.validate_and_clean_full_name(kwargs['full_name'])
            
            if 'email' in kwargs:
                kwargs['email'] = validator.validate_and_clean_email(kwargs['email'])
            
            success = self.repository.update_candidate(candidate_id, **kwargs)
            if success:
                self._send_success_notification(f"Данные кандидата ID: {candidate_id} успешно обновлены")
            else:
                self._send_error_notification(f"Не удалось обновить кандидата ID: {candidate_id}")
            
            return success
            
        except ValidationError as e:
            self._send_error_notification(f"Ошибка валидации: {e}")
            return False
        except Exception as e:
            self.logger.error(f"Error updating candidate {candidate_id}: {e}")
            self._send_error_notification(f"Ошибка при обновлении кандидата: {e}")
            return False
    
    def delete_candidate(self, candidate_id: int) -> bool:
        """
        Удаляет кандидата из системы.
        
        Args:
            candidate_id: ID кандидата для удаления
            
        Returns:
            True если удаление успешно, False если кандидат не найден
        """
        candidate = self.get_candidate_by_id(candidate_id)
        success = self.repository.delete_candidate(candidate_id)
        if success:
            if candidate:
                self._send_warning_notification(f"Кандидат {candidate.full_name} (ID: {candidate_id}) удален")
            else:
                self._send_warning_notification(f"Кандидат ID: {candidate_id} удален")
        else:
            self._send_error_notification(f"Не удалось удалить кандидата ID: {candidate_id}")
        return success
    
    def search_candidates(self, query: str) -> List[Candidate]:
        """
        Выполняет поиск кандидатов по запросу.
        
        Args:
            query: Строка для поиска (имя или ID)
            
        Returns:
            Список найденных кандидатов
        """
        candidates = self.repository.search_candidates(query)
        if candidates:
            self._send_info_notification(f"По запросу '{query}' найдено {len(candidates)} кандидатов")
        else:
            self._send_info_notification(f"По запросу '{query}' кандидаты не найдены")
        return candidates
    
    def filter_by_status(self, status: CandidateStatus) -> List[Candidate]:
        """
        Фильтрует кандидатов по статусу.
        
        Args:
            status: Статус для фильтрации
            
        Returns:
            Список кандидатов с указанным статусом
        """
        candidates = self.repository.filter_by_status(status)
        if candidates:
            self._send_info_notification(f"Со статусом '{status.value}' найдено {len(candidates)} кандидатов")
        else:
            self._send_info_notification(f"Кандидаты со статусом '{status.value}' не найдены")
        return candidates
    
    def save_data(self) -> bool:
        """
        Сохраняет все данные системы.
        
        Returns:
            True если сохранение успешно, False при ошибке
        """
        success = self.repository.save_to_file()
        if success:
            candidates_count = len(self.get_all_candidates())
            self._send_success_notification(f"Данные сохранены. Кандидатов в базе: {candidates_count}")
        else:
            self._send_error_notification("Ошибка при сохранении данных")
            self.logger.error("Failed to save data")
        return success
    
    def load_data(self) -> bool:
        """
        Загружает данные системы.
        
        Returns:
            True если загрузка успешна, False при ошибке
        """
        success = self.repository.load_from_file()
        if success:
            candidates_count = len(self.get_all_candidates())
            self._send_success_notification(f"Данные загружены. Кандидатов в базе: {candidates_count}")
        return success
    
    def _send_success_notification(self, message: str) -> None:
        """
        Отправляет уведомление об успехе.
        
        Args:
            message: Текст уведомления
        """
        print(f"🎉 {message}")
    
    def _send_error_notification(self, message: str) -> None:
        """
        Отправляет уведомление об ошибке.
        
        Args:
            message: Текст уведомления
        """
        print(f"💥 {message}")
    
    def _send_warning_notification(self, message: str) -> None:
        """
        Отправляет предупреждающее уведомление.
        
        Args:
            message: Текст уведомления
        """
        print(f"⚠️ {message}")
    
    def _send_info_notification(self, message: str) -> None:
        """
        Отправляет информационное уведомление.
        
        Args:
            message: Текст уведомления
        """
        print(f"ℹ️ {message}")