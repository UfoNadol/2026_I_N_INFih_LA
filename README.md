# Simple Flask App

Aplikacja Dydaktyczna wyświetlająca imię i wiadomość w różnych formatach dla zajęć
o Continuous Integration, Continuous Delivery i Continuous Deployment.

- W projekcie wykorzystujemy virtual environment, aby utworzyć hermetyczne środowisko dla aplikacji:

  ```
  # tworzymy hermetyczne środowisko dla bibliotek aplikacji:
  $ python -m venv .venv

  # aktywowanie hermetycznego środowiska
  $ source .venv/Scripts/activate
  $ pip install -r requirements.txt
  $ pip install -r test_requirements.txt

  # zobacz
  $ pip list
  ```

  Sprawdź: [tutorial venv](https://docs.python.org/3/tutorial/venv.html) oraz [biblioteki flask](https://flask.palletsprojects.com).

- Uruchamianie aplikacji:

  ```
  # jako zwykły program
  $ python main.py

  # albo:
  $ PYTHONPATH=. FLASK_APP=hello_world flask run
  ```

- Uruchamianie testów (zobacz: https://docs.pytest.org/en/latest/capture.html):

  ```
  $ PYTHONPATH=. py.test
  $ PYTHONPATH=. py.test --verbose -s
  ```

- Wyłączanie i ponowne włączanie środowiska wirtualnego:

  ```
  # deaktywacja
  $ deactivate
  ```

  ```
  # aktywacja
  $ source .venv/Scripts/activate
  ```

- Skrócone polecenia (Makefile):

  ```
  $ make deps          # instalacja pakietów
  $ make lint          # sprawdzenie stylu kodu
  $ make test          # testy
  $ make run           # uruchomienie aplikacji
  $ make test_smoke    # sprawdzenie, czy aplikacja odpowiada
  $ make docker_build  # budowanie obrazu Dockera
  $ make docker_run    # uruchomienie aplikacji w kontenerze
  $ make docker_push   # wysłanie obrazu do Docker Huba
  ```

- Przykładowe zapytania:

  ```
  $ curl "127.0.0.1:5000/outputs"
  $ curl "127.0.0.1:5000/?output=json"
  $ curl "127.0.0.1:5000/?output=xml"
  $ curl "127.0.0.1:5000/?name=apolonia&output=json"
  ```

- Integracja z CircleCI:

  Po każdym pushu na `master` CircleCI uruchamia testy i linter, buduje obraz
  Dockera, wysyła go do Docker Huba i wdraża do Azure Container Apps.
