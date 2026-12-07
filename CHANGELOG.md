# Változásnapló

A formátum a [Keep a Changelog](https://keepachangelog.com/) ajánlását követi, a verziószámok a [Semantic Versioning](https://semver.org/lang/hu/) szerint változnak.

## [Unreleased]

### Módosítva

- README: a verziószámozás szabályai (MAJOR, MINOR, PATCH); Molnár Judit Zita neve félkövér, az intézmény neve az iskola honlapjára mutat.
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

[0.4.1]: https://github.com/JuhaszZoltan/WinFormsTaskCollection2026/releases/tag/v0.4.1
[0.4]: https://github.com/JuhaszZoltan/WinFormsTaskCollection2026/releases/tag/v0.4
