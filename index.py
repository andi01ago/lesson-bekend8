# Задача: Система авиабронирования
# Создай программу, используй классы, инкапсуляцию и взаимодействие объектов.
# Программа должна позволять: добавлять и удалять рейсы, покупать и отменять билеты, изменять параметры рейса, рассчитывать общую выручку, показывать статистику.
# Класс Flight: Отвечает за конкретный рейс. Содержит: направление (route), количество мест эконом и бизнес, цены,количество проданных билетов,методы для продажи, отмены и изменения данных.
# Класс Airline: Управляет всеми рейсами: список (или словарь) всех рейсов, методы добавления, удаления, поиска и статистики.
# Класс Client, Сохраняет данные клиента и купленного билета.

class Flight:
    """Отвечает за конкретный рейс и управление билетами на нем."""

    def __init__(self, flight_number, route, total_seats_economy, price_economy, total_seats_business, price_business):
        # Инкапсуляция: все данные защищены (доступ через методы)
        self._flight_number = flight_number
        self._route = route
        self._total_seats_economy = total_seats_economy
        self._price_economy = price_economy
        self._total_seats_business = total_seats_business
        self._price_business = price_business

        self._sold_economy = 0
        self._sold_business = 0
        self._tickets = {}  # {ticket_id: {'client_id': id, 'class': 'economy'/'business', 'price': price}}
        self._next_ticket_id = 1

    # Методы-геттеры для доступа к данным
    def get_flight_number(self):
        return self._flight_number

    def get_route(self):
        return self._route

    def get_available_seats(self):
        return {
            'economy': self._total_seats_economy - self._sold_economy,
            'business': self._total_seats_business - self._sold_business
        }

    def get_prices(self):
        return {
            'economy': self._price_economy,
            'business': self._price_business
        }

    def get_revenue(self):
        """Рассчитывает выручку от проданных билетов на этом рейсе."""
        revenue = (self._sold_economy * self._price_economy) + \
                  (self._sold_business * self._price_business)
        return revenue

    # ------------------- Методы для изменения -------------------

    def update_parameters(self, route=None, price_economy=None, price_business=None):
        """Изменяет параметры рейса (направление и цены)."""
        if route:
            self._route = route
        if price_economy is not None:
            self._price_economy = price_economy
        if price_business is not None:
            self._price_business = price_business
        return f"Параметры рейса {self._flight_number} обновлены."

    # ------------------- Методы для билетов -------------------

    def sell_ticket(self, client_id, seat_class):
        """Продает билет, если есть места."""
        seat_class = seat_class.lower()
        available = self.get_available_seats().get(seat_class, 0)
        
        if available > 0:
            price = self.get_prices()[seat_class]
            ticket_id = self._next_ticket_id
            
            # Обновление проданных мест
            if seat_class == 'economy':
                self._sold_economy += 1
            elif seat_class == 'business':
                self._sold_business += 1

            # Сохранение данных билета
            self._tickets[ticket_id] = {
                'client_id': client_id,
                'class': seat_class,
                'price': price,
                'flight_number': self._flight_number
            }
            self._next_ticket_id += 1
            
            return ticket_id, price
        else:
            return None, "Нет свободных мест в классе {}".format(seat_class)

    def cancel_ticket(self, ticket_id):
        """Отменяет билет и освобождает место."""
        if ticket_id in self._tickets:
            ticket = self._tickets.pop(ticket_id)
            seat_class = ticket['class']
            
            # Обновление проданных мест
            if seat_class == 'economy':
                self._sold_economy -= 1
            elif seat_class == 'business':
                self._sold_business -= 1
                
            return True, ticket  # Возврат информации о билете для Airline и Client
        else:
            return False, "Билет с ID {} не найден на рейсе {}".format(ticket_id, self._flight_number)
            
    def get_ticket_info(self, ticket_id):
        """Получает информацию о конкретном билете."""
        return self._tickets.get(ticket_id)
        
    def __str__(self):
        return f"Рейс {self._flight_number}: {self._route} | Эконом: {self.get_available_seats()['economy']}/{self._total_seats_economy} (Цена: {self._price_economy}) | Бизнес: {self.get_available_seats()['business']}/{self._total_seats_business} (Цена: {self._price_business})"
