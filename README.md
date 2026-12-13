# World of Go

Онлайн-гра [го](https://uk.wikipedia.org/wiki/%D2%90%D0%BE_(%D0%B3%D1%80%D0%B0)).
## Запуск (python 3.14+)

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

Відкрийте http://127.0.0.1:5000

Або https://go.allrak.com/

## Структура

- `main.py` - Flask і сокет
- `lobby.py` - пошук суперника та партії
- `game.py`, `board.py`, `scoring.py` - правила гри, дошка та розрахунок результатів
- `static/` - сторінка, джаваскріпт, картинки

## Попередження / TODO

Гра не знає про фортеці, камені на території суперника і не рахує полонених.

