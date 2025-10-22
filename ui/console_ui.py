"""модуль консольного интерфейса HR-системы с улучшенным оформлением"""
import os
from models import CandidateStatus
from services import HRService
from utils import setup_logger, validator


class ConsoleColors:
    """класс с ANSI кодами для цветного вывода в консоль"""
    RESET = '\033[0m'
    BOLD = '\033[1m'
    RED = '\033[91m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    MAGENTA = '\033[95m'
    CYAN = '\033[96m'
    WHITE = '\033[97m'
    BG_BLUE = '\033[44m'
    BG_GREEN = '\033[42m'
    BG_RED = '\033[41m'
    BG_YELLOW = '\033[43m'


class HRConsoleUI:
    """йхонсольный интерфейс для HR-системы с улучшенным оформлением"""
    
    def __init__(self, hr_service: HRService):
        self.hr_service = hr_service
        self.logger = setup_logger()
        self.colors = ConsoleColors()
    
    def clear_screen(self):
        """очищает экран консоли"""
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def print_header(self, title: str):
        """выводит заголовок"""
        width = 70
        print(f"\n{self.colors.BG_BLUE}{self.colors.BOLD}{self.colors.WHITE}")
        print("╔" + "═" * (width - 2) + "╗")
        print(f"║{title:^{width - 3}}║")
        print("╚" + "═" * (width - 2) + "╝")
        print(f"{self.colors.RESET}")
    
    def print_success(self, message: str):
        """выводит сообщение об успехе"""
        print(f"\n{self.colors.GREEN}🎉 {message}{self.colors.RESET}")
    
    def print_error(self, message: str):
        """выводит сообщение об ошибке"""
        print(f"\n{self.colors.RED}💥 {message}{self.colors.RESET}")
    
    def print_warning(self, message: str):
        """выводит предупреждающее сообщение"""
        print(f"\n{self.colors.YELLOW}⚠️ {message}{self.colors.RESET}")
    
    def print_info(self, message: str):
        """выводит информационное сообщение"""
        print(f"\n{self.colors.CYAN}💡 {message}{self.colors.RESET}")
    
    def print_menu_item(self, number: str, text: str):
        """выводит пункт меню"""
        print(f"{self.colors.BOLD}{self.colors.BLUE}[{number}]{self.colors.RESET} {text}")
    
    def print_separator(self, char: str = "─", length: int = 70):
        """выводит разделительную линию"""
        print(f"{self.colors.MAGENTA}{char * length}{self.colors.RESET}")
    
    def get_user_input(self, prompt: str) -> str:
        """получает ввод от пользователя"""
        return input(f"\n{self.colors.BOLD}{self.colors.GREEN}👉 {prompt}: {self.colors.RESET}").strip()
    
    def display_menu(self):
        """отображает главное меню системы"""
        self.clear_screen()
        self.print_header("🎯 HR-СИСТЕМА: Управление кандидатами")
        
        print(f"\n{self.colors.BOLD}{self.colors.CYAN}📊 Основные операции:{self.colors.RESET}\n")
        self.print_menu_item("1", "👤 Добавить кандидата")
        self.print_menu_item("2", "👥 Просмотреть всех кандидатов")
        self.print_menu_item("3", "🔍 Найти кандидата (по ID или ФИО)")
        self.print_menu_item("4", "🎯 Фильтровать по статусу")
        
        print(f"\n{self.colors.BOLD}{self.colors.CYAN}⚙️ Управление данными:{self.colors.RESET}\n")
        self.print_menu_item("5", "✏️ Редактировать кандидата")
        self.print_menu_item("6", "🗑️ Удалить кандидата")
        self.print_menu_item("7", "💾 Сохранить данные")
        self.print_menu_item("8", "📂 Загрузить данные")
        
        print(f"\n{self.colors.BOLD}{self.colors.CYAN}🚪 Система:{self.colors.RESET}\n")
        self.print_menu_item("9", "🚪 Выход")
        
        self.print_separator("═")
    
    def display_candidate_card(self, candidate, index: int = None):
        """отображает карточку кандидата"""
        status_colors = {
            CandidateStatus.NEW: self.colors.BLUE,
            CandidateStatus.INTERVIEWED: self.colors.CYAN,
            CandidateStatus.REJECTED: self.colors.RED,
            CandidateStatus.HIRED: self.colors.GREEN,
            CandidateStatus.OFFER_SENT: self.colors.YELLOW,
            CandidateStatus.OFFER_ACCEPTED: self.colors.GREEN,
            CandidateStatus.OFFER_DECLINED: self.colors.RED
        }
        
        status_icons = {
            CandidateStatus.NEW: "🆕",
            CandidateStatus.INTERVIEWED: "🗣️",
            CandidateStatus.REJECTED: "❌",
            CandidateStatus.HIRED: "✅",
            CandidateStatus.OFFER_SENT: "📨",
            CandidateStatus.OFFER_ACCEPTED: "🤝",
            CandidateStatus.OFFER_DECLINED: "🙅"
        }
        
        status_color = status_colors.get(candidate.status, self.colors.WHITE)
        status_icon = status_icons.get(candidate.status, "📝")
        
        prefix = f"{index:2d}. " if index is not None else "   "
        
        print(f"{prefix}{self.colors.BOLD}┌─{self.colors.RESET}", end="")
        self.print_separator("─", 58)
        print(f"   {self.colors.BOLD} │ {self.colors.YELLOW}ID: {candidate.id}{self.colors.RESET}")
        print(f"   {self.colors.BOLD} │ {self.colors.WHITE}👤 {candidate.full_name}{self.colors.RESET}")
        print(f"   {self.colors.BOLD} │ {self.colors.WHITE}🎂 Возраст: {candidate.age}{self.colors.RESET}")
        print(f"   {self.colors.BOLD} │ {self.colors.WHITE}📧 E-mail: {candidate.email}{self.colors.RESET}")
        if candidate.phone:
            print(f"   {self.colors.BOLD} │ {self.colors.WHITE}📞 Телефон: {candidate.phone}{self.colors.RESET}")
        if candidate.salary_expectation:
            print(f"   {self.colors.BOLD} │ {self.colors.WHITE}💰 Зарплата: {candidate.salary_expectation:,.0f} руб.{self.colors.RESET}")
        if candidate.experience_years is not None:
            print(f"   {self.colors.BOLD} │ {self.colors.WHITE}💼 Опыт: {candidate.experience_years} лет{self.colors.RESET}")
        print(f"   {self.colors.BOLD} │ {status_color}{status_icon} Статус: {candidate.status.value}{self.colors.RESET}")
        print(f"   {self.colors.BOLD} └{self.colors.RESET}", end="")
        self.print_separator("─", 50)
    
    def add_candidate(self):
        """добавляет нового кандидата"""
        self.clear_screen()
        self.print_header("👤 Добавление нового кандидата")
        
        print(f"\n{self.colors.CYAN}Заполните информацию о кандидате:{self.colors.RESET}")
        self.print_separator()

        while True:
            full_name = self.get_user_input("Введите ФИО кандидата (Имя Фамилия)")
            try:
                cleaned_name = validator.validate_and_clean_full_name(full_name)
                break
            except Exception as e:
                self.print_error(f"Ошибка в ФИО: {e}")
                self.print_info("Пример: Иванов Иван Иванович")
                continue

        while True:
            age_input = self.get_user_input("Введите возраст кандидата")
            try:
                age = validator.validate_and_clean_age(age_input)
                break
            except Exception as e:
                self.print_error(f"Ошибка в возрасте: {e}")
                continue

        while True:
            email = self.get_user_input("Введите e-mail кандидата")
            try:
                cleaned_email = validator.validate_and_clean_email(email)
                break
            except Exception as e:
                self.print_error(f"Ошибка в email: {e}")
                self.print_info("Пример: ivanivanov@example.com")
                continue

        phone = self.get_user_input("Введите телефон кандидата")
        try:
            if phone:
                is_valid, phone_errors = validator.validate_phone(phone)
            if not is_valid:
                self.print_warning(f"Телефон не прошел валидацию: {'; '.join(phone_errors)}")
        except:
                self.print_error('Ошибка в указании Телефона')

        salary_input = self.get_user_input("Введите ожидаемую зарплату")
        salary = None
        if salary_input:
            try:
                salary = float(salary_input)
                is_valid, salary_errors = validator.validate_salary_expectation(salary)
                if not is_valid:
                    self.print_warning(f"Зарплата не прошла валидацию: {'; '.join(salary_errors)}")
            except ValueError:
                self.print_warning("Зарплата должна быть числом. Поле будет пропущено.")

        experience_input = self.get_user_input("Введите опыт работы в годах")
        experience_years = None
        if experience_input:
            try:
                experience_years = int(experience_input)
                is_valid, exp_errors = validator.validate_experience(experience_years)
                if not is_valid:
                    self.print_warning(f"Опыт не прошел валидацию: {'; '.join(exp_errors)}")
            except ValueError:
                self.print_warning("Опыт должен быть целым числом. Поле будет пропущено.")

        print(f"\n{self.colors.CYAN}Доступные статусы:{self.colors.RESET}")
        status_options = [
            f"  {self.colors.BLUE}• 1 - new{self.colors.RESET}           - 🆕 Новый кандидат",
            f"  {self.colors.CYAN}• 2 - interviewed{self.colors.RESET}     - 🗣️ Прошел собеседование",
            f"  {self.colors.RED}• 3 - rejected{self.colors.RESET}        - ❌ Отклонен",
            f"  {self.colors.GREEN}• 4 - hired{self.colors.RESET}          - ✅ Принят на работу",
            f"  {self.colors.YELLOW}• 5 - offer_sent{self.colors.RESET}     - 📨 Оффер отправлен",
            f"  {self.colors.GREEN}• 6 - offer_accepted{self.colors.RESET} - 🤝 Оффер принят",
            f"  {self.colors.RED}• 7 - offer_declined{self.colors.RESET}  - 🙅 Оффер отклонен"
        ]
        for option in status_options:
            print(option)
        
        while True:
            status_input = self.get_user_input("Введите статус кандидата").lower()
            try:
                status = CandidateStatus(status_input)
                break
            except ValueError:
                self.print_error("Неверный статус. Выберите из предложенных вариантов.")
                continue

        self.print_separator()
        print(f"\n{self.colors.CYAN}📋 Проверьте введенные данные:{self.colors.RESET}")
        print(f"  👤 ФИО: {self.colors.BOLD}{cleaned_name}{self.colors.RESET}")
        print(f"  🎂 Возраст: {self.colors.BOLD}{age}{self.colors.RESET}")
        print(f"  📧 Email: {self.colors.BOLD}{cleaned_email}{self.colors.RESET}")
        if phone:
            print(f"  📞 Телефон: {self.colors.BOLD}{phone}{self.colors.RESET}")
        if salary:
            print(f"  💰 Зарплата: {self.colors.BOLD}{salary:,.0f} руб.{self.colors.RESET}")
        if experience_years is not None:
            print(f"  💼 Опыт: {self.colors.BOLD}{experience_years} лет{self.colors.RESET}")
        print(f"  🎯 Статус: {self.colors.BOLD}{status.value}{self.colors.RESET}")
        
        confirm = self.get_user_input("Подтвердите добавление (введите 'ДА' для подтверждения)").upper()
        
        if confirm != 'ДА':
            self.print_info("Добавление кандидата отменено")
            return

        try:
            candidate = self.hr_service.validate_and_add_candidate(
                full_name=cleaned_name,
                age=age,
                email=cleaned_email,
                status=status,
                phone=phone,
                salary=salary,
                experience_years=experience_years
            )
            self.print_success(f"Кандидат успешно добавлен с ID: {candidate.id}")
            
            print(f"\n{self.colors.CYAN}📋 Карточка добавленного кандидата:{self.colors.RESET}")
            self.display_candidate_card(candidate)
            
        except Exception as e:
            self.print_error(f"Ошибка при добавлении кандидата: {e}")
    
    def view_all_candidates(self):
        """показывает всех кандидатов"""
        self.clear_screen()
        self.print_header("👥 Список всех кандидатов")
        
        candidates = self.hr_service.get_all_candidates()
        
        if not candidates:
            self.print_warning("📭 Список кандидатов пуст")
            return
        
        print(f"\n{self.colors.GREEN}📊 Найдено {len(candidates)} кандидатов:{self.colors.RESET}\n")
        
        for i, candidate in enumerate(candidates, 1):
            self.display_candidate_card(candidate, i)
        
        # Статистика
        print(f"\n{self.colors.CYAN}📈 Статистика по статусам:{self.colors.RESET}")
        status_count = {}
        for candidate in candidates:
            status_count[candidate.status] = status_count.get(candidate.status, 0) + 1
        
        for status in CandidateStatus:
            count = status_count.get(status, 0)
            status_icons = {
                CandidateStatus.NEW: "🆕",
                CandidateStatus.INTERVIEWED: "🗣️",
                CandidateStatus.REJECTED: "❌",
                CandidateStatus.HIRED: "✅",
                CandidateStatus.OFFER_SENT: "📨",
                CandidateStatus.OFFER_ACCEPTED: "🤝",
                CandidateStatus.OFFER_DECLINED: "🙅"
            }
            icon = status_icons.get(status, "📝")
            color = self.colors.GREEN if status in [CandidateStatus.HIRED, CandidateStatus.OFFER_ACCEPTED] else self.colors.WHITE
            print(f"  {icon} {status.value}: {color}{count} кандидатов{self.colors.RESET}")
    
    def search_candidate(self):
        """ищет кандидатов"""
        self.clear_screen()
        self.print_header("🔍 Поиск кандидата")
        
        print(f"\n{self.colors.CYAN}Вы можете искать по:{self.colors.RESET}")
        print(f"  • {self.colors.YELLOW}ID кандидата{self.colors.RESET}")
        print(f"  • {self.colors.YELLOW}Имени или фамилии{self.colors.RESET}")
        print(f"  • {self.colors.YELLOW}Части ФИО{self.colors.RESET}")
        
        self.print_separator()
        
        query = self.get_user_input("Введите имя или ID для поиска")
        
        if not query:
            self.print_error("Введите поисковый запрос")
            return
        
        candidates = self.hr_service.search_candidates(query)
        
        if not candidates:
            self.print_warning(f"🔍 Кандидаты по запросу '{query}' не найдены")
            return
        
        print(f"\n{self.colors.GREEN}🔍 Найдено {len(candidates)} кандидатов:{self.colors.RESET}\n")
        
        for i, candidate in enumerate(candidates, 1):
            self.display_candidate_card(candidate, i)
    
    def filter_by_status(self):
        """фильтрует кандидатов по статусу"""
        self.clear_screen()
        self.print_header("🎯 Фильтрация по статусу")
        
        print(f"\n{self.colors.CYAN}Доступные статусы:{self.colors.RESET}")
        status_options = [
            f"  {self.colors.BLUE}• 1 - new{self.colors.RESET}           - 🆕 Новые кандидаты",
            f"  {self.colors.CYAN}• 2 - interviewed{self.colors.RESET}     - 🗣️ Прошедшие собеседование",
            f"  {self.colors.RED}• 3 - rejected{self.colors.RESET}        - ❌ Отклоненные кандидаты",
            f"  {self.colors.GREEN}• 4 - hired{self.colors.RESET}          - ✅ Принятые на работу",
            f"  {self.colors.YELLOW}• 5 - offer_sent{self.colors.RESET}     - 📨 Оффер отправлен",
            f"  {self.colors.GREEN}• 6 - offer_accepted{self.colors.RESET} - 🤝 Оффер принят",
            f"  {self.colors.RED}• 7 - ffer_declined{self.colors.RESET}  - 🙅 Оффер отклонен"
        ]
        for option in status_options:
            print(option)
        
        self.print_separator()
        
        status_input = self.get_user_input("Введите статус для фильтрации").lower()
        try:
            status = CandidateStatus(status_input)
        except ValueError:
            self.print_error("Неверный статус")
            return
        
        candidates = self.hr_service.filter_by_status(status)
        
        if not candidates:
            self.print_warning(f"📭 Кандидаты со статусом '{status.value}' не найдены")
            return
        
        print(f"\n{self.colors.GREEN}🎯 Найдено {len(candidates)} кандидатов со статусом '{status.value}':{self.colors.RESET}\n")
        
        for i, candidate in enumerate(candidates, 1):
            self.display_candidate_card(candidate, i)
    
    def edit_candidate(self):
        """редактирует кандидата"""
        self.clear_screen()
        self.print_header("✏️ Редактирование кандидата")
        
        try:
            candidate_id = int(self.get_user_input("Введите ID кандидата для редактирования"))
        except ValueError:
            self.print_error("❌ ID должен быть числом")
            return
        
        candidate = self.hr_service.get_candidate_by_id(candidate_id)
        if not candidate:
            self.print_error("❌ Кандидат с указанным ID не найден")
            return
        
        print(f"\n{self.colors.CYAN}📋 Текущие данные кандидата:{self.colors.RESET}")
        self.display_candidate_card(candidate)
        
        print(f"\n{self.colors.CYAN}📝 Выберите поле для редактирования:{self.colors.RESET}")
        self.print_menu_item("1", "👤 ФИО")
        self.print_menu_item("2", "🎂 Возраст")
        self.print_menu_item("3", "📧 E-mail")
        self.print_menu_item("4", "📞 Телефон")
        self.print_menu_item("5", "💰 Зарплата")
        self.print_menu_item("6", "💼 Опыт работы")
        self.print_menu_item("7", "🎯 Статус")
        self.print_menu_item("0", "🔙 Отмена")
        
        choice = self.get_user_input("Выберите поле (1-7) или 0 для отмены")
        
        if choice == "0":
            self.print_info("Редактирование отменено")
            return
        
        update_data = {}
        
        if choice == "1":
            new_name = self.get_user_input("Введите новое ФИО")
            if new_name:
                try:
                    cleaned_name = validator.validate_and_clean_full_name(new_name)
                    update_data['full_name'] = cleaned_name
                except Exception as e:
                    self.print_error(f"Ошибка в ФИО: {e}")
                    return
        
        elif choice == "2":
            try:
                new_age = int(self.get_user_input("Введите новый возраст"))
                if 18 <= new_age <= 100:
                    update_data['age'] = new_age
                else:
                    self.print_error("❌ Возраст должен быть от 18 до 100 лет")
                    return
            except ValueError:
                self.print_error("❌ Возраст должен быть числом")
                return
        
        elif choice == "3":
            new_email = self.get_user_input("Введите новый e-mail")
            if new_email:
                try:
                    cleaned_email = validator.validate_and_clean_email(new_email)
                    update_data['email'] = cleaned_email
                except Exception as e:
                    self.print_error(f"Ошибка в email: {e}")
                    return
        
        elif choice == "4":
            new_phone = self.get_user_input("Введите новый телефон (оставьте пустым для удаления)")
            update_data['phone'] = new_phone if new_phone else None
        
        elif choice == "5":
            salary_input = self.get_user_input("Введите новую зарплату (оставьте пустым для удаления)")
            if salary_input:
                try:
                    new_salary = float(salary_input)
                    update_data['salary_expectation'] = new_salary
                except ValueError:
                    self.print_error("❌ Зарплата должна быть числом")
                    return
            else:
                update_data['salary_expectation'] = None
        
        elif choice == "6":
            exp_input = self.get_user_input("Введите новый опыт работы (оставьте пустым для удаления)")
            if exp_input:
                try:
                    new_exp = int(exp_input)
                    update_data['experience_years'] = new_exp
                except ValueError:
                    self.print_error("❌ Опыт работы должен быть целым числом")
                    return
            else:
                update_data['experience_years'] = None
        
        elif choice == "7":
            print(f"\n{self.colors.CYAN}Доступные статусы:{self.colors.RESET}")
            for status in CandidateStatus:
                status_icons = {
                    CandidateStatus.NEW: "🆕",
                    CandidateStatus.INTERVIEWED: "🗣️",
                    CandidateStatus.REJECTED: "❌",
                    CandidateStatus.HIRED: "✅",
                    CandidateStatus.OFFER_SENT: "📨",
                    CandidateStatus.OFFER_ACCEPTED: "🤝",
                    CandidateStatus.OFFER_DECLINED: "🙅"
                }
                icon = status_icons.get(status, "📝")
                print(f"  {icon} {status.value}")
            
            new_status_input = self.get_user_input("Введите новый статус").lower()
            try:
                new_status = CandidateStatus(new_status_input)
                update_data['status'] = new_status
            except ValueError:
                self.print_error("❌ Неверный статус")
                return
        
        else:
            self.print_error("❌ Неверный выбор")
            return
        
        if update_data and self.hr_service.update_candidate(candidate_id, **update_data):
            self.print_success("✅ Данные кандидата успешно обновлены")

            updated_candidate = self.hr_service.get_candidate_by_id(candidate_id)
            if updated_candidate:
                print(f"\n{self.colors.CYAN}📋 Обновленные данные:{self.colors.RESET}")
                self.display_candidate_card(updated_candidate)
        else:
            self.print_error("❌ Ошибка при обновлении данных кандидата")
    
    def delete_candidate(self):
        """удаляет кандидата"""
        self.clear_screen()
        self.print_header("🗑️ Удаление кандидата")
        
        try:
            candidate_id = int(self.get_user_input("Введите ID кандидата для удаления"))
        except ValueError:
            self.print_error("❌ ID должен быть числом")
            return
        
        candidate = self.hr_service.get_candidate_by_id(candidate_id)
        if not candidate:
            self.print_error("❌ Кандидат с указанным ID не найден")
            return
        
        print(f"\n{self.colors.RED}⚠️ Вы собираетесь удалить следующего кандидата:{self.colors.RESET}")
        self.display_candidate_card(candidate)
        
        self.print_separator()
        confirm = self.get_user_input("Подтвердите удаление (введите 'ДА' для подтверждения)").upper()
        
        if confirm == 'ДА':
            if self.hr_service.delete_candidate(candidate_id):
                self.print_success("✅ Кандидат успешно удален")
            else:
                self.print_error("❌ Ошибка при удалении кандидата")
        else:
            self.print_info("🗑️ Удаление отменено")
    
    def save_data(self):
        """сохраняет данные"""
        self.clear_screen()
        self.print_header("💾 Сохранение данных")
        
        print(f"\n{self.colors.CYAN}Сохранение данных кандидатов в файл...{self.colors.RESET}")
        
        if self.hr_service.save_data():
            candidates_count = len(self.hr_service.get_all_candidates())
            self.print_success(f"✅ Данные успешно сохранены! Сохранено {candidates_count} кандидатов")
        else:
            self.print_error("❌ Ошибка при сохранении данных")
    
    def load_data(self):
        """загружает данные"""
        self.clear_screen()
        self.print_header("📂 Загрузка данных")
        
        print(f"\n{self.colors.CYAN}Загрузка данных кандидатов из файла...{self.colors.RESET}")
        
        if self.hr_service.load_data():
            candidates_count = len(self.hr_service.get_all_candidates())
            self.print_success(f"✅ Данные успешно загружены! Загружено {candidates_count} кандидатов")
        else:
            self.print_warning("📭 Файл данных не найден или произошла ошибка при загрузке")
    
    def run(self):
        """запускает приложение"""
        self.clear_screen()
        self.print_header("🚀 Запуск HR-системы")

        print(f"\n{self.colors.CYAN}Инициализация системы...{self.colors.RESET}")
        if self.hr_service.load_data():
            candidates_count = len(self.hr_service.get_all_candidates())
            self.print_success(f"✅ Система готова к работе! Загружено {candidates_count} кандидатов")
        else:
            self.print_info("📭 База данных пуста. Начните с добавления кандидатов.")
        
        input(f"\n{self.colors.YELLOW}Нажмите Enter для продолжения...{self.colors.RESET}")
        
        while True:
            try:
                self.display_menu()
                choice = self.get_user_input("Выберите действие (1-9)")
                
                if choice == "1":
                    self.add_candidate()
                elif choice == "2":
                    self.view_all_candidates()
                elif choice == "3":
                    self.search_candidate()
                elif choice == "4":
                    self.filter_by_status()
                elif choice == "5":
                    self.edit_candidate()
                elif choice == "6":
                    self.delete_candidate()
                elif choice == "7":
                    self.save_data()
                elif choice == "8":
                    self.load_data()
                elif choice == "9":
                    self.clear_screen()
                    self.print_header("👋 Выход из HR-системы")
                    print(f"\n{self.colors.GREEN}Спасибо за использование HR-системы!{self.colors.RESET}")
                    print(f"{self.colors.CYAN}До свидания!{self.colors.RESET}\n")
                    break
                else:
                    self.print_error("❌ Неверный выбор. Попробуйте снова.")

                if choice in ["1", "2", "3", "4", "5", "6", "7", "8"]:
                    input(f"\n{self.colors.YELLOW}Нажмите Enter для возврата в меню...{self.colors.RESET}")
                    
            except KeyboardInterrupt:
                self.clear_screen()
                self.print_header("🛑 Принудительное завершение")
                print(f"\n{self.colors.YELLOW}Работа системы прервана пользователем.{self.colors.RESET}")
                break
            except Exception as e:
                self.print_error(f"💥 Произошла непредвиденная ошибка: {e}")
                if hasattr(self, 'logger') and self.logger:
                    try:
                        self.logger.error(f"UI runtime error: {e}")
                    except:
                        pass
                input(f"\n{self.colors.YELLOW}Нажмите Enter для продолжения...{self.colors.RESET}")