# Adatfájlok a 04. és a 05. fejezethez

Mind UTF-8, a CSV-k fejléccel és `,` elválasztóval. A tizedesjel pont (`CultureInfo.InvariantCulture`). A nevek és az árfolyamok kitalált, generált adatok; az országok, a fővárosok és az olvasmányok valódiak.

| Fájl | Feladat | Mit tesztel? |
|---|---|---|
| `students.txt` | 4.1 Osztálynévsor | 8 név, nem ABC-sorrendben (a lista `Sorted` beállítása rendezi), `Ö`, `Á`, `é` a nevekben (ékezet-ellenőrzés) |
| `currencies.csv` | 4.2 Valutaváltó fájlból | 6 valuta; az első négy árfolyam megegyezik a 3.7-tel, így annak tesztesetei érvényesek; szóközös név (`amerikai dollár`), `CZK` kis árfolyammal |
| `capitals.csv` | 4.3 Fővárosok | 25 ország; kötőjeles (`Bosznia-Hercegovina`, `Észak-Macedónia`), szóközös (`Egyesült Királyság`), ékezetes kezdőbetűs (`Írország`, `Észak-…`) név |
| `readings.txt` | 5.2 Olvasmánylista | 30 olvasmány `Szerző: Cím` alakban, szerző szerint rendezve; több mű ugyanattól a szerzőtől (`jókai`: 3 találat), a keresett szó a címben (`ember`: 4 találat), ékezetes nagybetű (`JÓKAI`, `Örkény`, `Édes Anna`) |
