import requests
from bs4 import BeautifulSoup

def main():
    look()
    if look() is True:
        home_screen()

def look():
    seen = True
    return seen

def home_screen():
    import tkinter as tk
    flask = tk.Tk()
    flask.attributes('-fullscreen',True)
    flask.title("magicMirror")
    flask.configure(background = "black")
    flask.after(20000, flask.destroy)

    
    Font_tupleA = ("Monotype Corsiva", 28, "bold")
    Font_tupleB = ("Bookman Old", 18, "bold")
    Font_tupleC = ("Monotype Corsiva", 15, "italic")
    
    label1 = tk.Label(flask, text = f"{greeting}", bg="black", fg="white")
    label1.configure(font = Font_tupleA)
    label1.pack(side = 'top', fill='x')

    label2 = tk.Label(flask, text = f"\n{date}\t\t{day}\t\t{time}\n\nWeather: {weather}\t\tHumidity: {humidity}\t\tTemperature: {temp}\n\nGold price: {gold_price}\t\tSilver price: {silver_price}", bg="black", fg="white")
    label2.configure(font = Font_tupleB)
    label2.pack(side = 'top', fill='x')

    label3 = tk.Label(flask, text = f"\n{daily_verse}", bg="black", fg="grey")
    label3.configure(font = Font_tupleC)
    label3.pack(side = 'top', fill='x')

    label4 = tk.Label(flask, text = f"\nDaily Tasks: {daily_tasks}", bg="black", fg="white")
    label4.configure(font = Font_tupleB)
    label4.pack(side = 'top', fill='x')

    label5 = tk.Label(flask, text = f"Grounded News Headlines", bg="black", fg="white")
    label5.configure(font = Font_tupleB)
    label5.pack(side = 'left', fill='both')

    def update():
        label2['text'] = str(f"\n{date}\t\t{day}\t\t{time}\n\nWeather: {weather}\t\tHumidity: {humidity}\t\tTemperature: {temp}\n\nGold price: {gold_price}\t\tSilver price: {silver_price}")
        flask.after(60000, update)

    update()

    flask.mainloop()

 
def get_datetime():
    import datetime
    now = datetime.datetime.now()
    date = now.strftime('%B %d, %Y')
    day = now.strftime('%A')
    time = now.strftime('%I:%M%p')
    greeting = "Hello again, it appears somthing is wrong with my conditional statement. Anyways, I hope you have a nice day!"
    current_time = now.strftime('%H')
    if int(current_time) < 4 :
        greeting = "You're up early. Is everything alright?"
    elif int(current_time) < 12:
        greeting = "Good Morning!"
    elif int(current_time) < 17:
        greeting = "Good Afternoon."
    elif int(current_time) < 23:
        greeting = "Good Evening."
    else:
        greeting = "It's rather late. You should drink some water and get some rest."
    return date, day, time, greeting

def get_weather():
    page_to_scrape = requests.get("http://13wmaz.com/weather/")
    soup = BeautifulSoup(page_to_scrape.text, "html.parser")
    scraped_weather = str(soup.find("div", attrs={"class":"right-now-radar__condition"}))
    weather = scraped_weather.split('>')[1].lstrip().split('<')[0]
    scraped_humidity = str(soup.find("div", attrs={"class":"right-now-radar__humidity"}))
    humidity = scraped_humidity.split(' ')[3].lstrip().split('<')[0]
    scraped_temp = str(soup.find("div", attrs={"class":"right-now-radar__temp"}))
    temp = str(f"{scraped_temp.split('>')[1].lstrip().split('<')[0]}{chr(176)}F")
    return weather, humidity, temp

def get_values():
    import yfinance as yf
    silver = str(f"${yf.Ticker('SI=F').history()['Close'].iloc[-1]:.2f}")
    gold = str(f"${yf.Ticker('GC=F').history()['Close'].iloc[-1]:.2f}")
    return silver, gold

def get_dailyVerse():
    page_to_scrape = requests.get("https://www.verseoftheday.com")
    soup = BeautifulSoup(page_to_scrape.text, "html.parser")
    scraped_verse = str(soup.find("div", attrs={"class":"bilingual-left"}))
    scraped_book = str(soup.find("div", attrs={"class":"reference"}))
    verse = str(f"{scraped_verse.split('>')[1].lstrip().split('<')[0]}\n-{scraped_book.split('>')[2].lstrip().split('<')[0]}")
    return verse

def get_dailyTasks():
    if day == "Sunday":
        daily_tasks = str('Workout Arms, Homework, Cook')
    if day == "Monday":
        daily_tasks = str('Workout Chest, Homework, Shower')
    if day == "Tuesday":
        daily_tasks = str('Art, Homework, Read')
    if day == "Wednesday":
        daily_tasks = str('Workout Core, Homework, Shower')
    if day == "Thursday":
        daily_tasks = str('Cook, Homework, Music')
    if day == "Friday":
        daily_tasks = str('Workout Glutes, Homework, Shower')
    if day == "Saturday":
        daily_tasks = str('Workout Calves, Homework, Code')
    return daily_tasks

def headlines():
    pass

date, day, time, greeting = get_datetime()
weather, humidity, temp = get_weather()
silver_price, gold_price = get_values()
daily_verse = get_dailyVerse()
daily_tasks = get_dailyTasks()


if __name__ == '__main__':
    main()



# Sysco         Retailers/Staples                                             $0.62     Jan. Apr. Jul. Oct.
# Simon         REITs                                                         $1.92     Jan. Apr. Jul. Oct.
# Altria        Tobacco                                                       $1.43     Jan. Apr. Jul. Oct.
# PM            Tobacco                                                       $1.31     Jan. Apr. Jul. Oct.
# OP            Fossil Fuels                                                  $0.22     Jan. Apr. Jul. Oct.
# Coke          Beverages/Non-Alcoholic                                       $0.53          Apr. Jul. Oct.
#                                                                  Quarterly: $5.50 (No Coke)

# P&G           Consumer Products/Household&Personal                          $1.01     Feb. May. Aug. Nov.
# ONOK          Fossil Fuels                                                  $1.52     Feb. May. Aug. Nov.
# KM            Fossil Fuels                                                  $0.76     Feb. May. Aug. Nov.
# AT&T          Telecomunications                                             $0.68     Feb.  May. Aug. Nov.
#                                                                  Quarterly: $3.97

# IBM           Software                                                      $1.85     Mar. Jun. Sep. Dec.
# MCSFT         Software                                                      $0.28     Mar. Jun. Sep. Dec.
# EXON          Fossil Fuels                                                  $0.95     Mar. Jun. Sep. Dec.
# Coke          Beverages/Non-Alcoholic                                       $0.53                    Dec.
#                                                                  Quarterly: $3.08 (No Coke)

# RI            REITs                                                         $0.28     Every Month

