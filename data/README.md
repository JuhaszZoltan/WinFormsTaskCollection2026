# Adatfájlok a 04–09. fejezethez

A szöveges fájlok mind UTF-8 kódolásúak, a CSV-k fejléccel és `,` elválasztóval (a `quiz_questions.csv` `;`-vel). A tizedesjel pont (`CultureInfo.InvariantCulture`). A nevek és az árfolyamok kitalált, generált adatok; az országok, a fővárosok és az olvasmányok valódiak. Az országok területe és lakossága kerekített, tájékoztató érték (2022 és 2026 közötti hivatalos számokból); a két földrészen fekvő országok (például Oroszország, Törökország) nincsenek a listában.

| Fájl | Feladat | Mit tesztel? |
|---|---|---|
| `students.txt` | 4.1 Osztálynévsor | 8 név, nem ABC-sorrendben (a lista `Sorted` beállítása rendezi), `Ö`, `Á`, `é` a nevekben (ékezet-ellenőrzés) |
| `currencies.csv` | 4.2 Valutaváltó fájlból | 6 valuta; az első négy árfolyam megegyezik a 3.7-tel, így annak tesztesetei érvényesek; szóközös név (`amerikai dollár`), `CZK` kis árfolyammal |
| `capitals.csv` | 4.3 Fővárosok | 25 ország; kötőjeles (`Bosznia-Hercegovina`, `Észak-Macedónia`), szóközös (`Egyesült Királyság`), ékezetes kezdőbetűs (`Írország`, `Észak-…`) név |
| `default_tasks.txt` | 4.6 Teendőlista | a programmal szállított alaplista, 3 teendő; vessző, kettőspont és `/` a szövegben |
| `readings.txt` | 5.2 Olvasmánylista | 30 olvasmány `Szerző: Cím` alakban, szerző szerint rendezve; több mű ugyanattól a szerzőtől (`jókai`: 3 találat), a keresett szó a címben (`ember`: 4 találat), ékezetes nagybetű (`JÓKAI`, `Örkény`, `Édes Anna`) |
| `student_records.csv` | 6.1 Tanulók településenként, 6.2 Tanulói adatlap, 6.3 Tanulók adatainak kezelése | 36 kitalált tanuló; az azonosító `0`-val kezdődik (szövegként kell kezelni; valódi oktatási azonosító nem kezdődik nullával); 9 település, köztük ékezetes kezdőbetűs (`Érd`, `Őrbottyán`) és olyan is, ahol egyetlen tanuló lakik; Budapesten és Gödön több irányítószám |
| `electives.csv` | 6.4 Fakultáció | 25 jelentkezés, 14 tanuló (a `student_records.csv`-ből), 5 tantárgy; egy tanulónak 1–3 tantárgya van |
| `countries.csv` | 6.5 Európa országai | 45 ország, 27 EU-tag; tizedestört a területnél (`0.49`, Vatikán), `true`/`false` oszlop, szóközös és kötőjeles nevek |
| `smiley_open.png`, `smiley_wink.png` | 7.2 Smiley | két saját rajzolású, átlátszó hátterű kép, 200 × 200 pixel |
| `quiz_questions.csv` | 7.5 Kvíz | 20 kérdés; az elválasztó **pontosvessző**, a második oszlop a jó válasz |
| `buffet_sales.csv` | 8.3 Büfé, 8.4 Oszlopdiagram | 10 termék kitalált árral és darabszámmal; szóközös nevek; a legnagyobb darabszám 157, így a tengely 160-ig tart |
| `sample_text.txt` | 8.5 Betűstatisztika | rövid magyar szöveg, 505 betű, 33 féle; van benne egyszer előforduló betű (`q`, `w`, `x`, `ő`) és holtverseny is |
| `shelter.db` | 9.1–9.3 Állatmenhely | SQLite adatbázis: 16 állat, 26 kezelés. Két állat neve egyezik (`Bodri`); `NULL` a születési évnél (Morzsi, Mici), a képnél és a gazdához kerülésnél; ékezetes kezdőbetűk (`Árnyék`, `Ödön`) a rendezés, `Mázli` a keresés próbájához; három állatnak (Füles, Pamacs, Zokni) nincs kezelése |
| `shelter.sql` | 9.4 Állatmenhely: kiszolgálós adatbázis | ugyanez az adatbázis MySQL-re és MariaDB-re; újrafuttatható |
| `arnyek.png`, `bodri.png`, `cirmos.png`, `mazli.png`, `mici.png`, `tapsi.png`, `zsomle.png` | 9.2–9.4 | saját rajzolású képek, 320 × 240 pixel. A Szellőhöz tartozó `szello.png` **szándékosan hiányzik** |
