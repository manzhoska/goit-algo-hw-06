from collections import UserDict

class Field:
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)

class Name(Field):
    pass
        # #Check Name is not empty 
        # def __init__(self, value):
        #     try:
        #         if not value or not value.strip():
        #             super().__init__(value)
        #     except ValueError:
        #         print("Name cannot be empty")
        

class Phone(Field):

    # Phone instance initialising
    def __init__(self, number):
        if number == '' or number is None or not number.isdigit() or len(number) != 10:
            raise ValueError("Please provide a valid phone number")
        else:
            self.value = number
            

class Record:

    # Record instance initialising
    def __init__(self, name):
        self.name = Name(name)
        self.phones = []

    # pretty representation of Record object data
    def __str__(self):
        return f"Contact name: {self.name.value}, phones: {'; '.join(p.value for p in self.phones)}"

    #Add Record object to the list of objects
    def add_phone(self, phone_val: str) -> object:
        for phone_obj in self.phones:
            if phone_obj.value == phone_val:
                raise ValueError("Phone already exists")

        self.phones.append(Phone(phone_val))
        return self
                
    # Remove Record instance from the list of objects 
    def remove_phone(self, phone_val: str) -> None:
        found_phone = Record.find_phone(self, phone_val)
        return self.phones.remove(found_phone)


    # Change phone number to the new one keeping rest of applicable numbers as is
    def edit_phone(self, old_phone: str, new_phone: str) -> str:
        found_phone = Record.find_phone(self, old_phone)
        if found_phone.value == old_phone:
            found_phone.value = new_phone
        return found_phone.value


    # Search the User info by phone number(str)
    def find_phone(self, phone_val: str) -> object:
        for phone in self.phones:
            if phone.value == phone_val:
                return phone
        raise ValueError(f"Phone number {phone_val} not found among phone numbers")




class AddressBook(UserDict):
    def __str__(self):
        return f"AddressBook with records"

    # Adding Record object to the AddressBook dictionary
    def add_record(self, name: str) -> str:
        record = Record(name)
        if record not in self.data:
            self.data[record.name.value] = record
        return record.name.value
          
    # Search Record object by name in the AddressBook dictionary
    def find(self, name: str) -> object:
        return self.data.get(name)


    # Remove Record found by name from the AddressBook dictionary
    def delete(self, name: str) -> str:
        record = self.find(name)
        if record.name.value == name:
            del record
        return name
            
          


		
a = AddressBook()
user1 = 'John'
user2 = 'Kate'
r1 = Record(user1)
r2 = Record(user2)
print(f"Record added to Adress Book: ", a.add_record(user1))
print(f"Record removed from Adress Book: ", a.delete(user1))
print(f"Record found to Adress Book: ", a.find(user1))
print(f"Record added to Adress Book: ", a.add_record(user1))
print(f"Record added to Adress Book: ", a.find(user1))
print(AddressBook())

phone1 = '0987654321'
phone2 = '1234567890' 
phone3 = '8907651234'
phone4 = '6789054321'
p1 = Phone(phone1)
p2 = Phone(phone2)
p3 = Phone(phone3)
p4 = Phone(phone4)
# print(p1)

print(r1.add_phone(phone1))
# print(r1.add_phone(phone1)). - duplicate adding check
print(r1.add_phone(phone2))
print(r1.add_phone(phone3))
print(r1.add_phone(phone4))
print("Phone found: ", r1.find_phone(phone2))
print("Record removed: ", r1.remove_phone(phone2))
# print("Phone found: ", r1.find_phone(phone2)) - check the number is removed

print("Record changed from 0987654321 to: ", r1.edit_phone("0987654321", "1111111111"))
print("Phone found: ", r1.find_phone("1111111111"))


