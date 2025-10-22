"""
Модуль определения модели кандидата.

Определяет класс Candidate и перечисление CandidateStatus для представления
данных кандидатов в HR-системе с расширенными полями.
"""
from enum import Enum
from typing import Dict, Any, Optional
from dataclasses import dataclass
from datetime import datetime


class CandidateStatus(Enum):
    """Перечисление возможных статусов кандидата в процессе найма."""
    
    NEW = "new"
    INTERVIEWED = "interviewed"
    REJECTED = "rejected"
    HIRED = "hired"
    OFFER_SENT = "offer_sent"
    OFFER_ACCEPTED = "offer_accepted"
    OFFER_DECLINED = "offer_declined"


@dataclass
class Candidate:
    """
    Класс, представляющий кандидата в HR-системе.
    
    Attributes:
        id: Уникальный идентификатор кандидата
        full_name: Полное имя кандидата
        age: Возраст кандидата
        email: Электронная почта для связи
        phone: Номер телефона (опционально)
        status: Текущий статус в процессе найма
        salary_expectation: Ожидания по зарплате (опционально)
        experience_years: Опыт работы в годах (опционально)
        created_at: Дата создания записи
        updated_at: Дата последнего обновления
    """
    
    id: int
    full_name: str
    age: int
    email: str
    status: CandidateStatus
    phone: Optional[str] = None
    salary_expectation: Optional[float] = None
    experience_years: Optional[int] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    
    def __post_init__(self):
        """Инициализирует временные метки при создании объекта."""
        if self.created_at is None:
            self.created_at = datetime.now()
        if self.updated_at is None:
            self.updated_at = datetime.now()
    
    def to_dict(self) -> Dict[str, Any]:
        """
        Преобразует объект кандидата в словарь для сериализации.
        
        Returns:
            Словарь с данными кандидата
        """
        data = {
            'id': self.id,
            'full_name': self.full_name,
            'age': self.age,
            'email': self.email,
            'status': self.status.value,
            'phone': self.phone,
            'salary_expectation': self.salary_expectation,
            'experience_years': self.experience_years,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None
        }
        return {k: v for k, v in data.items() if v is not None}
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Candidate':
        """
        Создает объект кандидата из словаря.
        
        Args:
            data: Словарь с данными кандидата
            
        Returns:
            Объект Candidate
        """
        # Преобразование строки даты в объект datetime
        created_at = None
        updated_at = None
        
        if data.get('created_at'):
            created_at = datetime.fromisoformat(data['created_at'])
        if data.get('updated_at'):
            updated_at = datetime.fromisoformat(data['updated_at'])
        
        return cls(
            id=data['id'],
            full_name=data['full_name'],
            age=data['age'],
            email=data['email'],
            status=CandidateStatus(data['status']),
            phone=data.get('phone'),
            salary_expectation=data.get('salary_expectation'),
            experience_years=data.get('experience_years'),
            created_at=created_at,
            updated_at=updated_at
        )
    
    def update_timestamp(self) -> None:
        """Обновляет временную метку изменения."""
        self.updated_at = datetime.now()
    
    def __str__(self) -> str:
        """Строковое представление кандидата для отображения."""
        base_info = (f"ID: {self.id} | ФИО: {self.full_name} | "
                    f"Возраст: {self.age} | E-mail: {self.email} | "
                    f"Статус: {self.status.value}")
        
        additional_info = []
        if self.phone:
            additional_info.append(f"Телефон: {self.phone}")
        if self.salary_expectation:
            additional_info.append(f"Зарплата: {self.salary_expectation:,.0f} руб.")
        if self.experience_years is not None:
            additional_info.append(f"Опыт: {self.experience_years} лет")
        
        if additional_info:
            return base_info + " | " + " | ".join(additional_info)
        return base_info