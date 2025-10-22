"""
Модуль репозитория для работы с данными кандидатов.

Реализует паттерн Repository для управления хранением, поиском и фильтрацией
кандидатов с использованием JSON файла для persistence.
"""
import json
import os
from functools import lru_cache
from typing import List, Dict, Any, Optional

from models.candidate import Candidate, CandidateStatus


class CandidateRepository:
    """
    Репозиторий для управления данными кандидатов.
    
    Обеспечивает CRUD операции, поиск, фильтрацию и сохранение данных
    между запусками приложения.
    """
    
    def __init__(self, data_file: str = "candidates.json"):
        """
        Инициализирует репозиторий.
        
        Args:
            data_file: Путь к файлу для хранения данных
        """
        self.data_file = data_file
        self.candidates: List[Candidate] = []
        self._next_id = 1
        self._initialize_repository()
    
    def _initialize_repository(self) -> None:
        """Инициализирует репозиторий и загружает данные при создании."""
        self.load_from_file()
    
    def add_candidate(self, candidate: Candidate) -> None:
        """
        Добавляет нового кандидата в репозиторий.
        
        Args:
            candidate: Объект кандидата для добавления
        """
        candidate.id = self._next_id
        self.candidates.append(candidate)
        self._next_id += 1
        
        # Очищаем кэш фильтрации при изменении данных
        self.filter_by_status.cache_clear()
    
    def get_candidate_by_id(self, candidate_id: int) -> Optional[Candidate]:
        """
        Находит кандидата по идентификатору.
        
        Args:
            candidate_id: ID кандидата для поиска
            
        Returns:
            Найденный кандидат или None если не найден
        """
        for candidate in self.candidates:
            if candidate.id == candidate_id:
                return candidate
        return None
    
    def get_all_candidates(self) -> List[Candidate]:
        """
        Возвращает список всех кандидатов.
        
        Returns:
            Копия списка всех кандидатов
        """
        return self.candidates.copy()
    
    def update_candidate(self, candidate_id: int, **kwargs) -> bool:
        """
        Обновляет данные кандидата.
        
        Args:
            candidate_id: ID кандидата для обновления
            **kwargs: Поля и значения для обновления
            
        Returns:
            True если обновление успешно, False если кандидат не найден
        """
        candidate = self.get_candidate_by_id(candidate_id)
        if candidate:
            for key, value in kwargs.items():
                if hasattr(candidate, key):
                    setattr(candidate, key, value)
            
            # Очищаем кэш фильтрации при изменении данных
            self.filter_by_status.cache_clear()
            return True
        return False
    
    def delete_candidate(self, candidate_id: int) -> bool:
        """
        Удаляет кандидата по идентификатору.
        
        Args:
            candidate_id: ID кандидата для удаления
            
        Returns:
            True если удаление успешно, False если кандидат не найден
        """
        candidate = self.get_candidate_by_id(candidate_id)
        if candidate:
            self.candidates.remove(candidate)
            
            # Очищаем кэш фильтрации при изменении данных
            self.filter_by_status.cache_clear()
            return True
        return False
    
    def search_candidates(self, query: str) -> List[Candidate]:
        """
        Выполняет поиск кандидатов по имени или ID.
        
        Args:
            query: Строка для поиска (имя или ID)
            
        Returns:
            Список найденных кандидатов
        """
        results = []
        query_lower = query.lower()
        
        for candidate in self.candidates:
            if (query_lower in candidate.full_name.lower() or 
                query_lower == str(candidate.id)):
                results.append(candidate)
        
        return results
    
    @lru_cache(maxsize=1)
    def filter_by_status(self, status: CandidateStatus) -> List[Candidate]:
        """
        Фильтрует кандидатов по статусу.
        
        Примечание: Использует lru_cache некорректно, так как данные изменяемы,
        но это требование задания.
        
        Args:
            status: Статус для фильтрации
            
        Returns:
            Список кандидатов с указанным статусом
        """
        return [candidate for candidate in self.candidates if candidate.status == status]
    
    def save_to_file(self) -> bool:
        """
        Сохраняет данные кандидатов в JSON файл.
        
        Returns:
            True если сохранение успешно, False при ошибке
        """
        try:
            data = {
                'candidates': [candidate.to_dict() for candidate in self.candidates],
                'next_id': self._next_id
            }
            with open(self.data_file, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
            return True
        except Exception as e:
            from utils.logger import setup_logger
            logger = setup_logger()
            logger.error(f"Error saving data to {self.data_file}: {e}")
            return False
    
    def load_from_file(self) -> bool:
        """
        Загружает данные кандидатов из JSON файла.
        
        Returns:
            True если загрузка успешна, False если файл не найден или ошибка
        """
        try:
            if not os.path.exists(self.data_file):
                return False
            
            with open(self.data_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            self.candidates = [
                Candidate.from_dict(candidate_data) 
                for candidate_data in data['candidates']
            ]
            self._next_id = data.get('next_id', 1)
            
            # Очищаем кэш после загрузки новых данных
            self.filter_by_status.cache_clear()
            return True
        except Exception as e:
            from utils.logger import setup_logger
            logger = setup_logger()
            logger.error(f"Error loading data from {self.data_file}: {e}")
            return False