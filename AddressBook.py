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
    def add_phone(self, phone: object):
        try:
            if phone not in self.phones:
                self.phones.append(phone)
                # print(Record.__str__(self))
                return self
            else:
                # print(f"Number {phone} is in the list already. Provide another number.")
                return None
        except TypeError:
            print("Please provide a valid phone number of 10 digits.")


    # Remove Record instance from the list of objects 
    def remove_phone(self, phone: object):
        if phone in self.phones:
            self.phones.remove(phone)
            # print(f"Phone {phone} was removed successfully.")
            return None

    # Change phone number to the new one keeping rest of applicable numbers as is
    def edit_phone(self, old_phone: str, new_phone: str):
        try:
            for i, ph in enumerate([phone.value for phone in self.phones]):
                if ph == old_phone: 
                    ph = new_phone
                    # print(f"Phone number {old_phone} was changed to {new_phone} successfully")
                    return self.__str__()
        except ValueError:
            print("ValueError: please make sure phone numbers provided are correct.")

    # Search the User info by phone number(str)
    def find_phone(self, phone: str):
        if phone in [phone.value for phone in self.phones]:
            return self
        else:
            return None




class AddressBook(UserDict):
    def __str__(self):
        return f"AddressBook with records"

    # Adding Record object to the AddressBook dictionary
    def add_record(self, record: object):
        if record not in self.data:
            self.data[record.name.value] = record
            # print(self.data)
            return record.name.value
          
    # Search Record object by name in the AddressBook dictionary
    def find(self, name):
        for key, record in self.data.items():
            if record.name.value == name:
                return self.data.get(name)
            else: 
                return None

    # Remove Record found by name from the AddressBook dictionary
    def delete(self, name):
        for key, record in self.data.items():
            if record.name.value == name:
                del self.data[key]
                return name
            
          


		
a = AddressBook()
r1 = Record("John")
r2 = Record("Kate")
print("Record added: ", a.add_record(r1))
print("Record added: ", a.add_record(r2))
print("Record found: ", a.find("John"))
print("Record deleted: ", a.delete("John"))
print("Record found: ", a.find("John"))
print(AddressBook())

p1 = Phone("0987654321")
p2 = Phone("1234567890")
p3 = Phone("8907651234")
p4 = Phone("6789054321")
# print(p1)

print(r1.add_phone(p1))
print(r1.add_phone(p1))
print(r1.add_phone(p2))
print(r1.add_phone(p3))
print(r1.add_phone(p4))

print("Record removed: ", r1.remove_phone(p1))

print("Record changed: ", r1.edit_phone("1234567890", "1111111111"))
print("Phone found: ", r1.find_phone("8907651234"))


