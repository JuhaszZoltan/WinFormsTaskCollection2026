# Változásnapló

A formátum a [Keep a Changelog](https://keepachangelog.com/) ajánlását követi, a verziószámok a [Semantic Versioning](https://semver.org/lang/hu/) szerint változnak.

## [Unreleased]

## [0.9.2] – 2026-12-29

### Hozzáadva

- 1. fejezet eleje: az ablak átnevezése (`Form1` → `FrmHello`), a vezérlők `(Name)` sora, a kód megnyitása (F7), és hogy egy kész feladat hogyan folytatható új projektben. Az 1.5, az 5.1 és a 9.4 erre hivatkozik.

### Módosítva

- 2.1: a nullával osztás üzenete az eredménymezőbe kerül. 4.4: a névben nem lehet vessző. 7.5: miért szabad itt sorszám a gombok nevében.

### Javítva

- 2.2: a *Jelentkezem* gombig négy Tab kell, nem öt.
- 2.5: a kijelölt elem törlése `RemoveAt`-tel, így nem ad figyelmeztetést a fordító.
- 4.2: az ellenőrző táblában is `kapott összeg` áll, mint az ablakon.

## [0.9.1] – 2026-12-29

### Hozzáadva

- 4.1–4.3, 4.6, 5.2, 6.1–6.5, 7.2, 7.5, 8.3, 8.5, 9.1, 9.2, 9.4 és a 9. fejezet bevezetője: az adatfájlok neve link a repó `data` mappájának fájljára. A PDF-ben a linkek ennek a kiadásnak a fájljaira mutatnak. A „Hogyan használd?” rész leírja, hogyan menthető le egy-egy fájl.

### Módosítva

- 1. fejezet, *Új projekt*: a projekt neve a témára és a projekt típusára utal (`HelloWorldGUI`), nem dátumos-sorszámos. A 4.4 példája is ezt követi.

## [0.9] – 2026-12-25

Kilenc fejezet. A 4.6 és a 06–09. fejezet feladatai mintaprogramokkal kipróbálva Windowson, 150%-os nagyítású kijelzőn, a 9.4 a XAMPP adatbázis-kiszolgálójával is.

### Hozzáadva

- 04 kitekintés: a programmal szállított és a felhasználói adatfájl (4.5 magyarázat, 4.6 Teendőlista); a 04. fejezet adatfájljainak útja átállítható saját projektben.
- 06 Táblázat: DataGridView (6.1–6.5) – lektorálásra vár
  - 6.1 Tanulók településenként, 6.2 Tanulói adatlap, 6.3 Tanulók adatainak kezelése (oszlopok és sorok, kijelölés, `Tag`, DateTimePicker, visszaírás fájlba).
  - 6.4 Fakultáció (szerkesztés a cellában, `CellValidating`), 6.5 Európa országai (adatkötés, `DataSource`, `DataError`).
- 07 Idő, csúszka, kép: Timer, TrackBar, PictureBox (7.1–7.5) – lektorálásra vár
  - 7.1 Színkeverő, 7.2 Smiley, 7.3 Stopper (`Stopwatch`), 7.4 Ugráló gomb (ProgressBar, két Timer), 7.5 Kvíz.
- 08 Menü, párbeszédablak, több Form (8.1–8.5) – lektorálásra vár
  - 8.1 Jegyzettömb (MenuStrip, kész párbeszédablakok), 8.2 Képnézegető (FolderBrowserDialog, `Dispose`), 8.3 Büfé (ListView, saját párbeszédablak), 8.4 Oszlopdiagram (`Paint`, `Show`), 8.5 Betűstatisztika.
- 09 Adatbázis ablakos programból (9.1–9.4) – lektorálásra vár
  - 9.1 keresés és szűrés paraméteres lekérdezéssel, `NULL` kezelése, 9.2 kezelések és kép a kijelölt sorhoz, 9.3 módosítás és beszúrás (SQLite), 9.4 átállás MySQL-re, a kapcsolat hibáinak kezelése.
- 2.0: új előtagok: `col` a DataGridView oszlopainak, `dlg` a párbeszédablakoknak.
- `data`: a 4.6 és a 06–09. fejezet adatfájljai. `tools/wfsvg.py`: táblázat, dátumválasztó, csúszka, folyamatjelző, menü és oszlopdiagram rajza.

### Módosítva

- Az *Előfeltétel* sorokban elöl a C# konzolos jegyzet megfelelő feladata áll, mellette a Microsoft Learn leírása.
- 2–4. fejezet: a kódmintákban az egysoros elágazások is kapcsos zárójelet kaptak; „elérési út” helyett „útvonal”.
- README: a verziószám második tagja az elkészült fejezetek száma.

## [0.5.1] – 2026-12-24

### Hozzáadva

- 5.2: *Háttér* doboz arról, hogyan kezeli a .NET a magyar kettős betűket keresésnél és rendezésnél.
- `tools/pdf`: a *Háttér* kezdetű doboz a PDF-ben más színű.
- A kiadás mellett külön zipben letölthetők a feladatok adatfájljai (`tools/release.sh`). A GitHub forráskód-csomagjába csak a README, a licenc, a változásnapló és a `data` mappa kerül (`.gitattributes`).

### Módosítva

- 5.1–5.3: a `MinimumSize` kódból áll be (`MinimumSize = Size;` a konstruktorban), nem a *Properties* ablakban megadott számokkal. Windowson, 150%-os nagyítású kijelzőn kipróbálva a designerben megadott érték kisebb volt a futó ablaknál (9 × 28 pixellel), így az ablak az alapméret alá volt húzható.
- README: állandó link a legfrissebb kiadásra (`/releases/latest`).
- 3.5: az italok és a hozzávalók ára két külön táblázatban van.
- 2.1: új ellenőrző sor a tizedespontról (magyar Windowson hibaüzenet).
- 2.7: az érdemjegyes továbbfejlesztés példája a szakmai vizsga skálája.
- 3.3, 3.7: a fél fölfelé kerekedik (`MidpointRounding.AwayFromZero`), új ellenőrző sorokkal; 3.7: az árfolyam két tizedessel jelenik meg.
- 4.1: mi a teendő, ha a program nem találja a `data` mappát; a `Load` időpontja pontosítva. A `data/students.txt` már nem ABC-sorrendű, így látszik a `Sorted` hatása.
- 5.1: a méret mentése teljes képernyőn bezárt ablaknál (`RestoreBounds`).

### Javítva

- 4.2: a „valuta nélkül OK” eset itt nem állítható elő, az Ellenőrizd ezt kivételként írja.
- 4.3: a válasz ellenőrzése előtt `null`-vizsgálat, így a kódrészlet nem ad fordítói figyelmeztetést.
- 5.2: a keresés `StringComparison.OrdinalIgnoreCase`-t használ. A `CurrentCultureIgnoreCase` a magyar kettős betűk miatt nem talált meg minden részletet (például a `kős`-t a `kőszívű` szóban).
- `tools/pdf/task_collection.css`: a PDF-ben csak a teljesen üres fejsor tűnik el. Eddig egyetlen üres fejléccella az egész fejsort elrejtette, ezért a 3.5 ártáblázatának nem látszott a fejléce. A fejsorba írt kód nem lesz nagybetűs.

## [0.5] – 2026-12-07

### Hozzáadva

- 05 Átméretezhető ablak: Anchor, Dock, TableLayoutPanel (5.1–5.3) – lektorálásra vár
  - 5.1 Nyújtható névsor: a 4.1 ablaka átméretezhető (`Anchor`, `MinimumSize`, `IntegralHeight`).
  - 5.2 Olvasmánylista: keresősáv, lista, állapotsor (`Dock`, Panel mint tároló, a dokkolás sorrendje, `Contains` kis- és nagybetűtől függetlenül).
  - 5.3 Hibabejelentő: kétoszlopos űrlap (`TableLayoutPanel`, `AutoSize` és `Percent` méretű sorok és oszlopok, több hiba egy üzenetben).
- `data/readings.txt`: az 5.2 adatfájlja (30 olvasmány).
- `img/`: 3 új UI-vázlat (`wf_resizable.svg`, `wf_docked.svg`, `wf_tableform.svg`).
- `tools/wfsvg.py`: rögzített kliensterületű ablak (`client`), dokkolt sáv (`strip`), állapotsor (`status`), cellarács (`grid`), megjegyzés az ablak mellett és alatt (`side`, `foot`).

### Módosítva

- 2.0: az előtag-táblázatban új sor: TableLayoutPanel, `tlp`.
- Fedőlap: Molnár Judit Zita neve félkövér, az intézmény neve az iskola honlapjára mutat.
- README: a verziószámozás szabályai (MAJOR, MINOR, PATCH); Molnár Judit Zita neve félkövér, az intézmény neve az iskola honlapjára mutat; a fejezettáblázatban külön sor a 05. fejezetnek.
- CHANGELOG: a Keep a Changelog link a főoldalra mutat (a magyar oldal nem létezik).
- `tools/pdf/test_sheet.css`: a fejléc-megjegyzés a repó saját build szkriptjére hivatkozik.

## [0.4.1] – 2026-12-05

### Módosítva

- 2.0: a fejezet eleji, a 2.0 1. szabályát ismétlő megjegyzés törölve. A 2.0 a PDF-ben a fejezet első oldalán kezdődik: a blokk a táblázat sorai között törhet (`<!-- pdf-breakable -->` jelölő, `tools/pdf`), így nem marad üres oldal.
- 04 „Hova kerüljön az adatfájl?”: az adatfájlok és a feladatleírás a projekt `data` mappájába kerülnek, a kód egy helyen megadott relatív úttal (`..\\..\\..\\data\\…`) éri el őket. Így a repóval együtt mentődnek, és a program által írt fájlok is ide kerülnek (a „Copy to Output Directory” megoldás helyett).
- 4.1: az elérési út konstansa és az Ellenőrizd-sorok a `data` mappához igazítva.
- 4.4: a kiírt fájlok a `data` mappába kerülnek.

### Javítva

- 4.4: a minta-üzenet darabszáma (angol: 3) egyezik az Ellenőrizd-táblával.

## [0.4] – 2026-12-04

Az első publikus változat.

### Hozzáadva

- `task_collection.md`: a feladatgyűjtemény első négy fejezete, 25 feladat és a 2.0 elnevezési szabályok.
  - 01 Alapok: Form, Label, Button, események (1.1–1.5) – lektorálásra vár
  - 02 Adatbevitel, ciklus, ListBox, állapot (2.0–2.9) – lektorálásra vár
  - 03 Választás: CheckBox, RadioButton, GroupBox, ComboBox (3.1–3.7) – másodvéleményre vár
  - 04 Adat fájlból: Load, FormClosing, class, List (4.1–4.4) – lektorálásra vár
- Fedőlap (iskola, címer, évszám, közreműködők, licenc) és „A gyűjteményről: célok és elvek” oldal.
- Egységes feladatszerkezet: Cél → UI-vázlat → Vezérlők → Új elem → Működés → Ellenőrizd → Továbbfejlesztési lehetőségek.
- `img/`: 24 UI-vázlat SVG-ben és az iskolai címer.
- `data/`: a 04. fejezet kitalált, generált adatfájljai.
- `tools/`: SVG-generátor és PDF-építő szkriptek.
- `LICENSE`: CC BY-NC-SA 4.0.

[Unreleased]: https://github.com/JuhaszZoltan/WinFormsTaskCollection2026/compare/v0.9.2...HEAD
[0.9.2]: https://github.com/JuhaszZoltan/WinFormsTaskCollection2026/compare/v0.9.1...v0.9.2
[0.9.1]: https://github.com/JuhaszZoltan/WinFormsTaskCollection2026/compare/v0.9...v0.9.1
[0.9]: https://github.com/JuhaszZoltan/WinFormsTaskCollection2026/compare/v0.5.1...v0.9
[0.5.1]: https://github.com/JuhaszZoltan/WinFormsTaskCollection2026/releases/tag/v0.5.1
[0.5]: https://github.com/JuhaszZoltan/WinFormsTaskCollection2026/releases/tag/v0.5
[0.4.1]: https://github.com/JuhaszZoltan/WinFormsTaskCollection2026/releases/tag/v0.4.1
[0.4]: https://github.com/JuhaszZoltan/WinFormsTaskCollection2026/releases/tag/v0.4
