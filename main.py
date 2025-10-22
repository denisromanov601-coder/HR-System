"""
Главный модуль HR-системы.
"""
def main():
    try:
        from repositories import CandidateRepository
        from services import HRService
        from ui import HRConsoleUI
        
        
        print("🚀 Запуск HR-системы...")
        
        # Инициализация компонентов системы
        repository = CandidateRepository()
        hr_service = HRService(repository)
        ui = HRConsoleUI(hr_service)
        
        # Запуск приложения
        ui.run()

    except ImportError as e:
        print(f"❌ Ошибка импорта: {e}")
        input("Нажмите Enter для выхода...")

if __name__ == "__main__":
    main()
    
    