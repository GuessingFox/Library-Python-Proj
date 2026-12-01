# Author: Joann Baker
# GitHub username: GuessingFox
# Date: 04/22/2026
# Description: Creates a program to run a library, with classes catorgorizing methods for Library objects, patron objects
#items in the library, books, albums, and movies. Using polymorphism to apply attributes across multiple classes.

class Library:
    """Parent class to capture all objects and methods falling under 'library'"""

    def __init__(self):
        """Initialize library atrributes"""
        self._holdings = []     #Collectin of library items
        self._member = []       #list of library members/patrons
        self._current_date = 0 #days

    def add_library_item(self, item):
        """Adds a libraryItem to the holdings list"""
        self._holdings.append(item)

    def add_patron(self, patron):
        """Adds a patron to the list of members of library"""
        self._member.append(patron)

    def lookup_library_item_from_id(self, library_item_id):
        """Looks up a library item by its id"""

        for item in self._holdings:
            if item.get_library_item_id() == library_item_id:
                return item
            else:
                return None

    def lookup_patron_from_id(self, patron_id):
        """Looks up a patron by its id"""

        for member in self._member:
            if member.get_patron_id() == patron_id:
                return member
            else:
                return None

    def check_out_library_item(self, patron_id, library_item_id):
        member = self.lookup_patron_from_id(patron_id)
        item = self.lookup_library_item_from_id(library_item_id)

        if member is None:
            return "Patron not found."
        if item is None:
            return "Item not found."
        if item.get_location() == "CHECKED_OUT":
            return "item already checked out."
        if item.get_requested_by() is not None and item.get_requested_by() != member:
            return "item on hold by other patron"
        if member == item.get_requested_by():
            return item.set_requested_by(None)

        item.set_checked_out_by(member)
        item.set_date_check_out(self._current_date)
        item.set_location("CHECKED_OUT")

        member.add_library_item(item)
        return "Check out successful."

    def return_library_item(self, library_item_id):
        """Returns library item by its id, updating item holdings, patrons check out items, & item location"""

        item = self.lookup_library_item_from_id(library_item_id)

        if item not in self._holdings:
            return "item not found"
        if item.get_location() == "ON_SHELF":
            return "item already in library"

        patron = item.get_checked_out_by()
        if patron is not None:
            patron.remove_library_item(item)

        if item.get_requested_by() is not None:
            item.set_location("ON_HOLD_SHELF")
        else:
            item.set_location("ON_SHELF")

        item.set_checked_out_by(None)
        return "return successful."

    def request_library_item(self, patron_id, library_item_id):
        """Request library item for patron"""

        member = self.lookup_patron_from_id(patron_id)
        item = self.lookup_library_item_from_id(library_item_id)

        if member is None:
            return "Patron not found."
        if item is None:
            return "Item not found."
        if item.get_location() == "ON_HOLD":
            return "item already on hold."

        item.set_requested_by(member)
        if item.get_location() == "ON_SHELF":
            item.set_location("ON_HOLD_SHELF")

        return "request successful."

    def pay_fine(self, patron_id, fine_total):
        """Patron pays specified fine, updating their account"""

        member = self.lookup_patron_from_id(patron_id)

        if member is None:
            return "patron not found"

        member.amend_fine(fine_total)
        return "payment successful."

    def increment_current_date(self):
        """Increases current day count """

        self._current_date += 1

        for patron in self._member:
            for item in patron.get_checked_out_items():
                if self._current_date - item.get_date_checked_out() > item.get_check_out_length():
                    patron.amend_fine(0.10)


class Patron:
    """Class to capture all methods of library patrons"""

    def __init__(self, patron_id, name):
        """Initialize attributes"""
        self._patron_id = patron_id
        self._name = name
        self._checked_out_items = []
        self._fine_amount = 0

    def get_patron_id(self):
        """Return patron id"""
        return self._patron_id

    def get_name(self):
        """Return patron name"""
        return self._name

    def get_checked_out_items(self):
        """Return a list of Library Items patron check out"""
        return self._checked_out_items

    def get_fine_amount(self):
        """Return total amount patron owes in fines"""
        return self._fine_amount

    def amend_fine(self, amount):
        """Amend patron fines"""
        self._fine_amount += amount

    def pay_fine(self, amount):
        """Amount is applied to the fine amount"""
        self.amend_fine(-amount)

    def add_library_item(self, item):
        """Adds a LibraryItem to list patron has checked out"""

        if item not in self._checked_out_items:
            self._checked_out_items.append(item)

        else:
            return "You have already checked item out."

    def remove_library_item(self, item):
        """Removes LibraryItem from list patron has checked out"""

        if item in self._checked_out_items:
            self._checked_out_items.remove(item)

        else:
            return f'Thank you for returning {item}'

class LibraryItem:
    """Parent class to capture all item classes in library"""

    def __init__(self, library_item_id, title):
        """Initializing attributes"""

        self._library_item_id = library_item_id
        self._title = title
        self._location = "ON_SHELF"
        self._checked_out_by = None
        self._requested_by = None
        self._date_checked_out = None

    def get_library_item_id(self):
        """Return library item id"""

        return self._library_item_id

    def get_title(self):
        """Return library item title"""

        return self._title

    def get_location(self):
        """Return library item location"""

        return self._location

    def set_location(self):
        """Set library item location"""

        self._location = location

    def get_checked_out_by(self):
        """Return checked out by"""

        return self._checked_out_by

    def set_checked_out_by(self, patron):
        """Identifies patron who checked out library item and links them"""

        self._checked_out_by = patron

    def get_requested_by(self):
        """Return requested by"""

        return self._requested_by

    def set_requested_by(self, patron):
        """Set requested by inquiry"""

        self._requested_by = patron

    def get_date_checked_out(self):
        """Return date in days checked out on."""

        return self._date_checked_out

    def set_date_checked_out(self, date):
        """Set checked out date"""

        self._date_checked_out = date

class Book(LibraryItem):
    """Child class of Library Item parent class to capture all objects falling under 'book'"""

    def __init__(self, library_item_id_code, title, author):
        super().__init__(library_item_id_code, title)
        self._author = author

    def get_check_out_length(self):
        """Return length of time item can be 'checked out'"""

        return 21

    def get_author(self):
        """Return author name"""

        return self._author

class Album(LibraryItem):
    """Child class of LibraryItem to capture all objects falling under 'Album'"""

    def __init__(self, library_item_id_code, title, artist):
        super().__init__(library_item_id_code, title)
        self._artist = artist

    def get_check_out_length(self):
        """Return length of time item can be 'checked out'"""

        return 14

    def get_artist(self):
        """Return author name"""

        return self._artist

class Movie(LibraryItem):
    """Child class of LibraryItem to capture all objects falling under 'Movie"""

    def __init__(self, library_item_id_code, title, director):
        super().__init__(library_item_id_code, title)
        self._director = director

    def get_check_out_length(self):
        """Return length of time item can be 'checked out'"""

        return 7

    def get_director(self):
        """Return movie director name"""

        return self._director


b1 = Book("123", "War and Peace", "Tolstoy")
b2 = Book("234", "MobyDick", "Melville")
b3 = Book("345", "Phantom Tollbooth", "Juster")
p1 = Patron("abc", "Felicity")
p2 = Patron("bcd", "Waldo")
lib = Library()
lib.add_library_item(b1)
lib.add_library_item(b2)
lib.add_library_item(b3)
lib.add_patron(p1)
lib.add_patron(p2)
lib.check_out_library_item("bcd", "234")
for i in range(7):
    lib.increment_current_date()
lib.check_out_library_item("bcd", "123")
lib.check_out_library_item("abc", "345")
for i in range(24):
    lib.increment_current_date()
lib.pay_fine("bcd", 0.4)

# Get the fine amounts for patrons
p1Fine = p1.get_fine_amount()
p2Fine = p2.get_fine_amount()

# Display fine amounts
print(f"P1's Fine: {p1Fine:.2f}")
print(f"P2's Fine: {p2Fine:.2f}")