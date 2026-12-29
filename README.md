# Windows Forms feladatgyűjtemény

Fejezetekre bontott feladatgyűjtemény grafikus felhasználói felület (GUI, graphical user interface) készítéséhez Windows Formsszal, .NET 10-ben és modern C#-pal (C# 14). Kezdőknek szól, akik a konzolos (CLI) C#-programozás alapjait már ismerik.

**Verzió:** [0.9.2](https://github.com/JuhaszZoltan/WinFormsTaskCollection2026/releases/tag/v0.9.2) (lásd [CHANGELOG.md](CHANGELOG.md)) · **Licenc:** [CC BY-NC-SA 4.0](LICENSE)

Legfrissebb verzió: <https://github.com/JuhaszZoltan/WinFormsTaskCollection2026/releases/latest>. Itt tölthető le a kész PDF, és külön zipben a feladatok adatfájljai. Az adatfájlok egyenként is letölthetők a [data](data) mappából; a feladatokban a fájl neve link.

| Fejezet | Téma | Állapot |
|---|---|---|
| 01 | Alapok: Form, Label, Button, események | lektorálásra vár |
| 02 | Adatbevitel, ciklus, ListBox, állapot | lektorálásra vár |
| 03 | Választás: CheckBox, RadioButton, GroupBox, ComboBox | másodvéleményre vár |
| 04 | Adat fájlból: Load, FormClosing, class, List | lektorálásra vár |
| 05 | Átméretezhető ablak: Anchor, Dock, TableLayoutPanel | lektorálásra vár |
| 06 | Táblázat: DataGridView | lektorálásra vár |
| 07 | Idő, csúszka, kép: Timer, TrackBar, PictureBox | lektorálásra vár |
| 08 | Menü, párbeszédablak, több Form | lektorálásra vár |
| 09 | Adatbázis ablakos programból | lektorálásra vár |

A célokat és az alapelveket (Clean Code, elnevezési konvenciók, miért .NET 10 LTS, felkészítés az xUnit-tesztelésre) a [task_collection.md](task_collection.md) elején, „A gyűjteményről: célok és elvek” rész foglalja össze.

## Mappaszerkezet

```text
WinFormsTaskCollection2026/
├── task_collection.md        a feladatgyűjtemény (a forrás, ebből készül a PDF)
├── img/
│   ├── wf_*.svg              UI-vázlatok a PDF-hez (generált, ne szerkeszd kézzel)
│   └── school_crest.png      iskolai címer a fedőlaphoz
├── data/                     a 04–09. fejezet adatfájljai (a szöveges fájlok UTF-8)
│   └── README.md             melyik fájl melyik feladathoz kell, és mit tesztel
├── tools/
│   ├── build.sh              a teljes PDF újraépítése egy lépésben
│   ├── release.sh            a kiadás letölthető fájljai: a PDF és az adatfájlok zipje
│   ├── wfsvg.py              az UI-vázlatok SVG-generátora (minden ábra egy @fig függvény)
│   └── pdf/
│       ├── build_collection.sh     Markdown → HTML (pandoc) → PDF (Chromium)
│       ├── collection_preprocess.py  PDF-előkészítés: vázlat → SVG, fedőlap, oldaltörések
│       ├── build_pdf.js            HTML → PDF Playwrighttal, lábléccel
│       ├── test_sheet.css          alapstílus
│       └── task_collection.css     a gyűjtemény saját stílusa (fedőlap, dobozok, tördelés)
├── CHANGELOG.md
├── LICENSE                   CC BY-NC-SA 4.0, teljes szöveg
└── README.md
```

A Markdownban a UI-vázlatok szöveges (ASCII) drótvázak, így a GitHubon is olvashatók. A PDF-ben ezek helyére az `img/` mappa SVG-ábrái kerülnek. A `<!-- pdf-… -->` megjegyzések csak a PDF-építést vezérlik, a Markdown nézetben nem látszanak.

## A PDF elkészítése

Kell hozzá: Python 3 és Pillow, [pandoc](https://pandoc.org/), Node.js és [Playwright](https://playwright.dev/) (Chromiummal), valamint az [Inter](https://rsms.me/inter/) betűtípus. A `wfsvg.py` a szövegszélességet az Inter fontból méri. Ha nem találja (a `FONTDIR` útvonal Linuxra van beállítva), becsléssel dolgozik, és az ábrák kissé eltérhetnek.

```sh
sh tools/build.sh
```

Az eredmény a `task_collection.pdf`, amit a `.gitignore` kihagy a repóból. A kiadás fájljait (a PDF-et és a `data` mappa zipjét) a `sh tools/release.sh 0.9.2` parancs teszi a `release` mappába.

## Verziószámozás

A verziószám a [Semantic Versioning](https://semver.org/lang/hu/) szerkezetét követi (MAJOR.MINOR.PATCH), egy feladatgyűjteményre alkalmazva:

- **MAJOR:** az 1.0 akkor jelenik meg, amikor minden fejezet elkészült és lektorált. Utána akkor nő, ha a gyűjtemény felépítése alapjaiban változik (például a fejezetek sorrendje vagy beosztása).
- **MINOR:** az 1.0-ig az elkészült fejezetek száma (a 0.9 kilenc fejezetet jelent). Az 1.0 után új fejezetnél vagy új feladatnál nő, és olyan átrendezésnél, amely megváltoztatja a feladatok számozását (a diákok repói és a dolgozatok a feladatszámokra hivatkoznak).
- **PATCH:** javítás, pontosítás, tördelés, illetve a meglévő feladatok módszerének igazítása, új feladat és átszámozás nélkül.

A változások részletei a [CHANGELOG.md](CHANGELOG.md) fájlban vannak.

## Közreműködők

Összeállította: [Juhász Zoltán](https://www.linkedin.com/in/juhaszzoltan/). **Molnár Judit Zita** feladatai és gyűjtései alapján; a 06. fejezet [Bende Attila](https://www.linkedin.com/in/bende-attila-32bb1a178/) feladatai alapján.

Készült a [BMSZC Verebélÿ László Technikum](https://www.verebelyszki.hu/) számára.

## Licenc

[Creative Commons Nevezd meg! – Ne add el! – Így add tovább! 4.0 Nemzetközi](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.hu) (CC BY-NC-SA 4.0). Szabadon felhasználható és átdolgozható nem kereskedelmi célra, a szerzők megnevezésével, és az átdolgozás is csak ugyanezzel a licenccel adható tovább. A teljes szöveg a [LICENSE](LICENSE) fájlban van.
