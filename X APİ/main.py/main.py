from selenium import webdriver
from selenium.webdriver.common.keys import Keys
import time
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

username = "*******"
password = "*******"

class X:
    def __init__(self, username, password):
        self.options = Options()
        self.options.add_experimental_option('excludeSwitches', ['enable-logging'])
        self.options.add_experimental_option("prefs", {'intl.accept_languages': 'en,en_US'})
        self.service = Service(r"C:/Users/tunah/Desktop/chromedriver.exe")
        self.browser = webdriver.Chrome(service=self.service, options=self.options)
        self.username = username
        self.password = password

    def sign_in(self):
        self.browser.get("https://x.com/i/flow/login")
        self.browser.maximize_window()
        time.sleep(2)

        try:
            username_input = WebDriverWait(self.browser, 10).until(
                EC.presence_of_element_located((By.XPATH, "//input[@autocomplete='username']"))
            )
            username_input.send_keys(self.username)
            username_input.send_keys(Keys.ENTER)
        except Exception as hata:
            print("Kullanıcı adı hatası:", hata)
            return

        try:
            password_input = WebDriverWait(self.browser, 10).until(
                EC.presence_of_element_located((By.XPATH, "//input[@name='password']"))
            )
            password_input.send_keys(self.password)
            password_input.send_keys(Keys.ENTER)
        except Exception as hata:
            print("Şifre hatası:", hata)
            return

        time.sleep(5)

    def search(self, hashtag):
        try:
            search_input = WebDriverWait(self.browser, 10).until(
                EC.presence_of_element_located((By.XPATH, "//input[@data-testid='SearchBox_Search_Input']"))
            )
            search_input.send_keys(hashtag)
            time.sleep(2)
            search_input.send_keys(Keys.ENTER)
            time.sleep(2)
        except Exception as hata:
            print("Arama kutusu hatası:", hata)
            return

        loopcounter = 0
        last_height = self.browser.execute_script("return document.documentElement.scrollHeight")

        while loopcounter < 5:
            self.browser.execute_script("window.scrollTo(0, document.documentElement.scrollHeight);")
            time.sleep(2)
            new_height = self.browser.execute_script("return document.documentElement.scrollHeight")
            if new_height == last_height:
                break
            last_height = new_height
            loopcounter += 1

        try:
            tweet_list = WebDriverWait(self.browser, 10).until(
                EC.presence_of_all_elements_located((By.XPATH, "//article"))
            )

            with open("tweetler.txt", "w", encoding="utf-8") as dosya:
                for i, tweet in enumerate(tweet_list, start=1):
                    tweet_text = tweet.text.strip().replace('\n', ' ')
                    print(f"{i}. {tweet_text[:200]}...\n")
                    dosya.write(f"{i}. {tweet_text}\n\n")

        except Exception as hata:
            print("Tweetler alınamadı:", hata)


bot = X(username, password)
bot.sign_in()
bot.search("python") 

