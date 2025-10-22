"""
Модуль настройки логирования.

Обеспечивает централизованную настройку логирования для всего приложения
с записью ошибок в файл errors.log.
"""
import logging


def setup_logger() -> logging.Logger:
    """
    Настраивает и возвращает логгер для приложения.
    
    Returns:
        Настроенный объект логгера
    """
    logger = logging.getLogger('hr_system')
    
    if not logger.handlers:
        logger.setLevel(logging.ERROR)
        
        # Создаем форматтер
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
        
        # Создаем файловый обработчик
        try:
            file_handler = logging.FileHandler('errors.log', encoding='utf-8')
            file_handler.setLevel(logging.ERROR)
            file_handler.setFormatter(formatter)
            logger.addHandler(file_handler)
        except Exception as e:
            print(f"⚠️ Не удалось настроить файловое логирование: {e}")
        
        # Опционально: добавляем консольный обработчик для debug
        console_handler = logging.StreamHandler()
        console_handler.setLevel(logging.WARNING)
        console_handler.setFormatter(formatter)
        logger.addHandler(console_handler)
    
    return logger