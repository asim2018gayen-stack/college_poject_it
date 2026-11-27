contacts = {}

while True:
    print('\nContact Dictionary')
    print('1. Create Contact')
    print('2. View Contact')
    print('3. Edit Contact')
    print('4. Delete Contact')
    print('5. Search Contact')
    print('6. Count Contact')
    print('7. Exit')

    choice = input('Enter your choice = ')

    if choice == '1':
        name = input('Enter the Name = ')
        if name in contacts:
            print(f'Contact name {name} already exists!')
        else:
            email = input('Enter the email_id = ')
            mobile = input('Enter Mobile Number = ')
            contacts[name] = {'email':email, 'mobile':mobile}
            print(f'Contact name {name} has been created successfully!')
    elif choice == '2':
        name = input('Enter contact name to view = ')
        if name in contacts:
            contact = contacts[name]
            print(f'Name: {name}, Email_id: {email}, Mobile number: {mobile}')
        else:
            print('Contact not found')
    elif choice == '3':
        name = input('Enter name to update contact = ')
        if name in contacts:
            email = input('Enter Updated email_id = ')
            mobile = input('Enter Updated Mobile Number = ')
            contacts[name] = {'email':email, 'mobile':mobile}
        else:
            print('contact not found')

    elif choice == '4':
        name = input('Enter contact name to delete')
        if name in contacts:
            del contacts[name]
            print(f'Contact name {name} has been deleted successfully!')
        else:
            print('Contact not found')

    elif choice == '5':
        search_name = input('Enter contact name to search = ')
        found = False
        for name, contact in contacts.items():
            if search_name.lower() in name.lower():
                print(f'Found - Name : {name}, Email : {email}, Mobile Number: {mobile}')
                found = True
        if not found:
            print('No contact found')

    elif choice == '6':
        length = (len(contacts))
        print('Total number of contacts = ',length)

    elif choice == '7':
        print('Thank you!')
        break
    else:
        print('Invalid Input!')