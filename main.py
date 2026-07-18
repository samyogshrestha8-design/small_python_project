import calculator
import weather_app
import contact
import sportsnews
def main():
    while True:
        print("Select this:")
        print(" 1.calculator\n 2. weather app \n 3. contact book \n 4. sports news \n 5. quit \n [Later(in progress)]LLM")
        try:
            user_input=input('Enter:')
        except TypeError:
            print("erro")
        if user_input == '1':
            calculator.main()
        elif user_input=='2':
            weather_app.main()
        elif user_input == '3':
            contact.main()
        elif user_input == '4':
            sportsnews.main()

        elif user_input=='5':
            print("bye")
            break

if __name__ == "__main__":
    main()