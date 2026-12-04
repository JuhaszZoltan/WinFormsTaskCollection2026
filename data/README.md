# Adatfájlok a 04. fejezethez

Mind UTF-8, a CSV-k fejléccel és `,` elválasztóval. A tizedesjel pont (`CultureInfo.InvariantCulture`). Kitalált, generált adatok.

| Fájl | Feladat | Mit tesztel? |
|---|---|---|
| `students.txt` | 4.1 Osztálynévsor | 8 név ABC-sorrend nélkül is rendezhető alakban, `Ö`, `Á`, `é` a nevekben (ékezet-ellenőrzés) |
| `currencies.csv` | 4.2 Valutaváltó fájlból | 6 valuta; az első négy árfolyam megegyezik a 3.7-tel, így annak tesztesetei érvényesek; szóközös név (`amerikai dollár`), `CZK` kis árfolyammal |
| `capitals.csv` | 4.3 Fővárosok | 25 ország; kötőjeles (`Bosznia-Hercegovina`, `Észak-Macedónia`), szóközös (`Egyesült Királyság`), ékezetes kezdőbetűs (`Írország`, `Észak-…`) név |
