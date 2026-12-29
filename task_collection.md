# Windows Forms feladatgyűjtemény

<!-- pdf-cover-begin -->
<!-- pdf-only
<div class="cover-school">
<img src="img/school_crest.png" alt="címer">
<p>Budapesti Műszaki Szakképzési Centrum<br><strong><a href="https://www.verebelyszki.hu/">Verebélÿ László Technikum</a></strong></p>
</div>
<p class="cover-title">Windows Forms feladatgyűjtemény</p>
<p class="cover-sub">Grafikus felhasználói felület (GUI) készítése · .NET 10</p>
-->

<div class="credits">

Összeállította: [Juhász Zoltán](https://www.linkedin.com/in/juhaszzoltan/)

**Molnár Judit Zita** feladatai és gyűjtései alapján; a 06. fejezet [Bende Attila](https://www.linkedin.com/in/bende-attila-32bb1a178/) feladatai alapján.

Licenc: [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.hu)

</div>

<!-- pdf-only
<p class="cover-year">2026</p>
-->
<!-- pdf-cover-end -->

## A gyűjteményről: célok és elvek

**Mi a cél?** Aki végigdolgozza, önállóan el tud készíteni egy kisebb, eseményvezérelt (event-driven) asztali alkalmazást (desktop application): megtervezi a felületet, ellenőrzi a bevitt adatokat, fájlból dolgozik, és a programja billentyűzettel is kényelmesen kezelhető. Ez a szakmai vizsga több részének is alapja: a helyszíni projektfeladat grafikus (GUI) részének, a vizsgaremek asztali kliensének, és azoknak a pontoknak, amelyek a kódminőséget és a tesztelést értékelik.

**Hogyan épül fel?**

- Minden feladat **egy-két új elemet** hoz, minden más már ismert. A fejezetek a vezérlők és a feladatok bonyolultsága szerint követik egymást: gomb és felirat → adatbevitel és lista → választás → fájl és osztály → átméretezhető ablak → táblázat → idő és kép → menü és több ablak → adatbázis.
- A cél a **gyors sikerélmény**: a feladatokban kevés a matematika, a hangsúly a felületen és a program működésén van.
- A Windows Forms a konzolos (CLI) programozásra épül. Minden fejezet elején az **Előfeltétel** sor megmondja, melyik CLI-s tudást használja, és hol olvashatsz utána: a C# konzolos jegyzetben és a Microsoft Learn oldalán.
- Mintamegoldás nincs. A leírás, a UI-vázlat és az **Ellenőrizd** táblázat együtt egyértelművé teszi, mikor jó a program.

**Elnevezés, tiszta kód.** A kódot elsősorban embereknek írjuk (Clean Code, „tiszta kód”, Robert C. Martin nyomán): beszédes nevek, sorszámozott név (`button1`, `lblText2`) nincs, és amire a kód hivatkozik, annak neve van. A nevek a [C# elnevezési konvenciókat](https://learn.microsoft.com/dotnet/csharp/fundamentals/coding-style/identifier-names) (naming conventions) követik: PascalCase az osztálynak, metódusnak és tulajdonságnak (property), camelCase a mezőnek (field) és a lokális változónak; a kód formája a [C# kódolási konvenciókat](https://learn.microsoft.com/dotnet/csharp/fundamentals/coding-style/coding-conventions) (coding conventions). **Egy tudatos eltérés van:** a vezérlők nevében típusra utaló előtag áll (`btnSave`, `txtName`). A Microsoft [általános irányelvei](https://learn.microsoft.com/dotnet/standard/design-guidelines/general-naming-conventions) ezt a [Hungarian notation](https://en.wikipedia.org/wiki/Hungarian_notation) néven ismert megoldást nem javasolják, a Windows Forms-os gyakorlatban viszont elterjedt: az IntelliSense egy helyre gyűjti az azonos típusú vezérlőket, és a névből látszik, melyik a mező és melyik a hozzá tartozó felirat (`txtName`, `lblName`). Az eseménykezelő nevét a Visual Studio generálja (`BtnSave_Click`), a feliratkozás a konstruktorban történik.

**Miért .NET 10?** A .NET 10 hosszú távú támogatású (LTS, long-term support) kiadás: 2025 novemberében jelent meg, és 2028 novemberéig kap biztonsági javításokat ([támogatási szabályzat](https://dotnet.microsoft.com/platform/support/policy/dotnet-core)). Minden évfolyam az indulásakor legfrissebb LTS-verzióval kezd, és azon marad a képzés végéig. Így a tananyag, a géptermi gépek és a vizsga ugyanarra a verzióra épül, és a diák végig támogatott keretrendszeren dolgozik. A rövidebb támogatású (STS, standard-term support) kiadásokat, például a .NET 11-et, kihagyjuk.

**Miért modern C# (C# 14)?** A Visual Studio mai sablonjai, a Microsoft Learn példái és a mai ipari kódbázisok ezt a stílust használják. Aki a régi, .NET Framework 4.x-es formát tanulja meg, annak a dokumentációt és a munkahelyi kódot is „fordítania” kell. A régi forma is lefut, de új kódban a modernt írjuk. Ebben a gyűjteményben például: string interpoláció (`$"Név: {name}"`) összefűzés helyett; `TryParse` a kivételt dobó `Convert` helyett; `List<T>` a tömb és a külön darabszám-számláló helyett; bekapcsolt nullable referencia-típusok (`object? sender`); mintaillesztés (pattern matching) castolás helyett (`if (sender is Label clickedLabel)`).

**Felkészítés a tesztelésre (xUnit).**

- Minden feladat végén az **Ellenőrizd** táblázat tesztesetek (test case) listája: mit csinálsz → mi az elvárt eredmény (expected result). Van köztük tipikus eset, határérték (boundary value) és hibás bemenet is. Ez kézi tesztelés, de a gondolkodás ugyanaz, mint egy egységtesztnél (unit test).
- A 04. fejezettől az adat saját osztályba (class) kerül, külön a Formtól. Ez az első lépés afelé, hogy a számoló logika is kikerüljön a felületről, mert ami nem a Formban van, azt automatikusan tesztelni lehet.
- A szoftvertesztelés tananyagrészben ezekből a programokból indulunk ki: a diákok kézzel tesztelik egymás WinForms-feladatait, a logikát kiszervezik egy osztályba, és **xUnit**-tesztet írnak hozzá. Az xUnit benne van a Visual Studio sablonjai között (*xUnit Test Project*), a .NET-es projektekben az egyik legelterjedtebb tesztkeretrendszer (test framework), és a vizsgán is használható.

**Milyen ipari gyakorlatra készít fel?** A C# elnevezési és kódolási konvencióira és a tiszta kódra; támogatott (LTS) keretrendszer és mai nyelvi stílus használatára; tesztesetekben gondolkodásra, ami az egységtesztelés alapja; a felhasználói élmény (UX, user experience) alapjaira: billentyűzettel kezelhető űrlap, rendezett és átméretezhető ablak; és az adatcserére UTF-8 kódolású, fejléces CSV-fájlokkal.

<!-- pdf-page-break -->

## Fejezetek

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
| Extra A | Játékok | tervezett |

## Hogyan használd?

Minden feladat **egy-két új dolgot** hoz. Ezeket az **„Új elem”** dobozban találod rövid magyarázattal és egy kis kódmintával, közvetlenül a kódolás (a Működés) előtt. Ha előrébb jársz, mint az óra, olvasd el ezt a részt, és már haladhatsz is. A **„Háttér”** doboz kitekintés: a feladathoz nem kell, de érdemes elolvasni.

A 04. fejezettől több feladathoz adatfájl kell. Ezeket egy zipben töltheted le a gyűjtemény [legfrissebb kiadásának oldaláról](https://github.com/JuhaszZoltan/WinFormsTaskCollection2026/releases/latest). Egyenként is elérheted őket: a feladatban a fájl neve link, a megnyíló GitHub-oldalon a letöltés gombja (*Download raw file*) menti le a fájlt.

A fejezetek elején az **Előfeltétel** sor azt sorolja fel, mit kell már tudnod a konzolos (CLI) programozásból. Ha valamit fel kell frissítened, minden fogalom után két linket találsz. A **C# 2.1** a [C# konzolos jegyzet](https://github.com/JuhaszZoltan/CSharpConsole2026/releases/latest) 2.1 feladatát jelenti: a link a jegyzet letöltési oldalára visz, a PDF-ben a szám alapján találod meg. A **Learn** a Microsoft Learn rövid, többnyire angol nyelvű leírása.

Egy feladat felépítése:

1. **Cél**: mit tud majd a program.
2. **UI-vázlat**: a felület elrendezése. **Nem kell pontosan így kinéznie!** A vázlat csak azt mutatja, mi legyen az ablakon és nagyjából hol.
3. **Vezérlők**: a vezérlők (control) típusa, egy példanév és a fontos beállítások a Properties ablakban. Ebből rakod fel a felületet.
4. **Új elem**: amit ebben a feladatban tanulsz, és a kódoláshoz kell.
5. **Működés**: lépésről lépésre, mit csináljon a program.
6. **Ellenőrizd**: próbáld ki ezeket az eseteket. Ha mind jól működik, kész vagy.
7. **Továbbfejlesztési lehetőségek**: ötletek a program bővítésére, ha maradt időd.

### A UI-vázlatok jelölései

<!-- pdf-svg-begin: img/wf_legend.svg -->
| Jelölés | Jelentés |
|---|---|
| sima szöveg | statikus felirat (Label, nem kell kódból változtatni) |
| `«valami»` | változó tartalmú Label (a program írja) |
| `[valami        ]` | TextBox |
| `[valami ▲▼]` | NumericUpDown |
| `[valami      ▼]` | ComboBox |
| `(Felirat)` | Button |
| `[ ]` / `[x]` | CheckBox (üres / bepipált) |
| `( )` / `(•)` | RadioButton (üres / kiválasztott) |
| `┌ Cím ─┐` | GroupBox |
| `← megjegyzés` | megjegyzés a vázlathoz, nem része a felületnek |
<!-- pdf-svg-end -->

A vázlatokon a mezőkben nem a vezérlő neve áll, hanem az, hogy mire való.

<!-- pdf-only
A szaggatott keretes, kékes elemek olyan Labelek, amelyeknek a szövegét a program írja. A szürke mező csak olvasható, a szaggatott keretes gomb le van tiltva. A kék dőlt betűs megjegyzések nem részei a felületnek.
-->

### Elnevezés

- **Amire a kódod hivatkozik, annak legyen beszédes neve**, ami megmondja, mire való. Ha a kódban `button2` vagy `textBox3` szerepel, az hiba. **Sorszámozott nevet se adj** (`lblText1`, `lblText2`), mert a sorszámból nem derül ki, melyik mire való. Azokat a feliratokat, amelyekre a kód sosem hivatkozik, nem kötelező átnevezni, de szebb (lásd a 2.0 pontot).
- Az **első fejezetben (01)** a saját elnevezési rendszeredet használod. Ha a kivetítőn más nevet látsz, az nem hiba: a te kódodban a te neveid kellenek.
- A **második fejezettől (02)** a név elején kötelező a típusra utaló előtag (`btnCalculate`, `txtName`). A szabályokat lásd a 2.0 pontban.
- Az eseménykezelő (event handler) nevét ne te írd: a konstruktorban írd be, hogy `btnCalculate.Click +=`, majd nyomj **Tab**-ot, és a Visual Studio legenerálja (`BtnCalculate_Click`).

---

# 01 – Alapok: Form, Label, Button, események

| | |
|---|---|
| **Témakör** | az első ablakos programok: az ablak (Form), a felirat (Label) és a gomb (Button); tulajdonságok (property) és események (event); rendezett ablak |
| **Előfeltétel** | CLI-ben: elágazás (`if`) [C# 2.1](https://github.com/JuhaszZoltan/CSharpConsole2026/releases/latest) · [Learn](https://learn.microsoft.com/dotnet/csharp/fundamentals/statements/selection); szövegek kezelése (`ToUpper()`, `ToLower()`) [C# 4.1](https://github.com/JuhaszZoltan/CSharpConsole2026/releases/latest) · [Learn](https://learn.microsoft.com/dotnet/csharp/programming-guide/strings/); szöveg összerakása változókból (`$"…"`) [C# 1.2](https://github.com/JuhaszZoltan/CSharpConsole2026/releases/latest) · [Learn](https://learn.microsoft.com/dotnet/csharp/language-reference/tokens/interpolated) |
| **Becsült idő** | kb. 5 tanóra |

> Ebben a fejezetben **te találod ki a vezérlők nevét**, ezért a „Vezérlők” táblázatokban név helyett az áll, hogy mire való a vezérlő. A kódmintákban szereplő nevek (`greetButton`, `sampleLabel`…) csak minták, a saját kódodban a saját neveidet használd. Egy szabály már most is él: **amire a kód hivatkozik, annak beszédes neve legyen, sorszám nélkül.**

Eddig a programjaid a konzolban (CLI, command-line interface) futottak: a program kérdezett, te válaszoltál, és a program haladt tovább a következő sorra. Egy ablakos programban (GUI, graphical user interface) a felhasználó dönti el, mikor mit csinál: gépel, kattint, mozgatja az egeret. A program **eseményekre** (event) reagál.

**Új projekt:** Visual Studio → *Create a new project* → **Windows Forms App** (C#) → keretrendszer: **.NET 10**. A projekt neve utaljon a témára és a projekt típusára, sorszám és dátum nélkül (például `HelloWorldGUI`).

A képernyőn három dolgot használsz a legtöbbet:

- a **Designer**: itt látod az ablakot, ide húzod a vezérlőket (control);
- a **Toolbox** (*View → Toolbox*): innen húzod a vezérlőket az ablakra;
- a **Properties** ablak (**F4**): a kijelölt vezérlő tulajdonságai (property), például a felirata (`Text`), a színe, a betűmérete.

**Az első lépések minden új projektben:**

1. **Az ablak átnevezése.** Az új projekt ablaka `Form1`. A *Solution Explorer*ben jelöld ki a `Form1.cs` fájlt, nyomj **F2**-t, és írd be az új nevet, például `FrmHello.cs`. Ha a Visual Studio megkérdezi, hogy a kódban is átnevezze-e, válaszd a *Yes* gombot: így az osztály neve is `FrmHello` lesz.
2. **A vezérlők neve.** Jelöld ki a vezérlőt a designerben, és a Properties ablak **`(Name)`** sorába írd be a nevét. Ezt a nevet használod majd a kódban. Ne keverd össze a `Text`-tel: azt a felhasználó látja, a `(Name)`-et csak te.
3. **A kód megnyitása.** A designerből **F7**-tel jutsz a Form kódjához, ahol a konstruktor van; **Shift+F7** visz vissza.

**Kész feladat folytatása új projektben:** néhány feladat egy korábbira épül. Folytathatod a régi projektet is, de ha azt meg akarod tartani, vidd át a fájljait egy újba:

1. Hozz létre új projektet új névvel, és a *Solution Explorer*ben töröld belőle a `Form1.cs` fájlt.
2. Jobb kattintás a projekten, *Add → Existing Item…*, és válaszd ki a régi projektből a Form fájljait (`FrmHello.cs`, `FrmHello.Designer.cs`, `FrmHello.resx`), valamint a saját osztályaid fájljait. A Visual Studio másolatot készít róluk.
3. Minden átvett `.cs` fájlban írd át a `namespace` nevét az új projektére, a `Program.cs` utolsó utasításában pedig a Form nevét: `Application.Run(new FrmHello());`.
4. A `data` mappát és a NuGet-csomagokat (a későbbi fejezetekben) külön kell hozzáadni.

Ne a teljes mappát másold le a Fájlkezelőben: a rejtett `.git` mappa is vele menne, és a másolat a régi repóba töltené fel a munkádat.

---

## 1.1 Helló Világ!

**Cél:** az első ablakos program: a „Helló Világ!” háromféleképpen jelenik meg: az ablak címsorában, magán az ablakon és egy felugró üzenetablakban.

**UI-vázlat:**

<!-- pdf-svg-begin: img/wf_hello.svg -->
```text
┌─ Helló Világ! ─────────────────────────────┐
│                                            │
│   Helló Világ!        ← nagy betűkkel      │
│                                            │
│         (Köszönj!)                         │
│                                            │
└────────────────────────────────────────────┘
```
<!-- pdf-svg-end -->

**Vezérlők:**

| Mire való? | Típus | Beállítás (Properties) |
|---|---|---|
| az ablak | Form | Text: `Helló Világ!` |
| a felirat | Label | Text: `Helló Világ!`, Font: 20-as méret |
| a gomb | Button | Text: `Köszönj!` |

> **Új elem: tulajdonságok, a `Click` esemény és a MessageBox**
>
> - Az **ablak** neve WinForms-ban **Form**. A Form `Text` tulajdonsága a címsor szövege.
> - A **Label** felirat: a `Text` tulajdonsága a szövege. A **Button** gomb: a `Text` a gomb felirata.
> - Az **esemény** (event) egy történés, amire a program reagálhat, például a gombra kattintás (`Click`). Az **eseménykezelő** (event handler) az a metódus, ami ilyenkor lefut.
> - Az eseményre a Form **konstruktorában** iratkozol fel: írd be, hogy `greetButton.Click +=`, majd nyomj **Tab**-ot. A Visual Studio megírja az eseménykezelő vázát.
> - A `MessageBox.Show(…)` egy kis üzenetablakot dob fel, ami addig marad, amíg az *OK*-ra nem kattintasz.
>
> ```csharp
> public FrmHello()                          // a konstruktor: a Form létrejöttekor fut le
> {
>     InitializeComponent();                 // ez rakja ki a designerben felrakott vezérlőket
>     greetButton.Click += GreetButton_Click; // a += után Tab
> }
>
> private void GreetButton_Click(object? sender, EventArgs e)
> {
>     MessageBox.Show("Helló Világ!");
> }
> ```

**Működés:**

1. A címsor és a felirat szövegét a Properties ablakban állítod be, ehhez nem kell kód.
2. A *Köszönj!* gombra kattintva felugrik egy üzenetablak: `Helló Világ!`

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Elindítod a programot (**F5**) | a címsorban és az ablakon is `Helló Világ!` áll |
| Rákattintasz a gombra | felugrik az üzenetablak `Helló Világ!` szöveggel |
| Az üzenetablakban *OK* | az üzenetablak bezárul, a fő ablak megmarad |

**Továbbfejlesztési lehetőségek:**

- Az üzenetablaknak legyen címe és ikonja is: `MessageBox.Show("Helló Világ!", "Köszöntés", MessageBoxButtons.OK, MessageBoxIcon.Information);`
- Egy második gomb kódból írja át a címsort: `this.Text = "Viszlát!";` (a `this` maga a Form).

---

## 1.2 Gomb-események

**Cél:** egy gomb, ami nemcsak a kattintásra, hanem az egérre is reagál: amikor ráviszed, amikor mozgatod rajta, és amikor elviszed róla.

**UI-vázlat:**

<!-- pdf-svg-begin: img/wf_mouse.svg -->
```text
┌─ Gomb-események ───────────────────────────┐
│                                            │
│                                            │
│         (     Kattints rám!     )          │
│                                            │
│                                            │
└────────────────────────────────────────────┘
```
<!-- pdf-svg-end -->

**Vezérlők:**

| Mire való? | Típus | Beállítás (Properties) |
|---|---|---|
| az ablak | Form | Text: `Gomb-események` |
| a gomb | Button | Text: `Kattints rám!`, legyen nagy (pl. 200 × 60 pixel) |

> **Új elem: több esemény egy vezérlőn, színek, az egér helye**
>
> - Egy vezérlőnek sok eseménye van. A gombnál most ezeket használod: `Click` (kattintás), `MouseEnter` (az egér ráér), `MouseMove` (az egér mozog rajta), `MouseLeave` (az egér elhagyja).
> - A színeket a `Color` adja: `Color.LightYellow`, `Color.Red` stb. Az ablak alapszíne `SystemColors.Control`.
> - A `MouseMove` eseménykezelő második paramétere (`e`) **MouseEventArgs** típusú: `e.X` és `e.Y` az egér helye a gombon belül, pixelben.
>
> ```csharp
> private void SampleButton_MouseEnter(object? sender, EventArgs e)
> {
>     this.BackColor = Color.LightYellow;            // a Form háttérszíne
> }
>
> private void SampleButton_MouseMove(object? sender, MouseEventArgs e)
> {
>     this.Text = $"Egér: {e.X}; {e.Y}";             // a címsorba írjuk
> }
> ```

**Működés:**

1. Ha az egér **ráér** a gombra, a Form háttere legyen világossárga.
2. Ha az egér **mozog** a gombon, a címsorban jelenjen meg a helye: `Egér: 57; 23`.
3. **Kattintásra** a gomb felirata legyen nagybetűs (`ToUpper()`).
4. Ha az egér **elhagyja** a gombot: a háttér legyen újra az alapszín, a felirat kisbetűs (`ToLower()`), a címsor pedig újra `Gomb-események`.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Ráviszed az egeret a gombra | a háttér világossárga lesz |
| Mozgatod az egeret a gombon | a címsorban változnak a számok |
| A gomb bal felső sarkához közel mozgatod | kis számok (pl. `Egér: 2; 3`) |
| Rákattintasz | `KATTINTS RÁM!` |
| Elviszed az egeret | alapszín, `kattints rám!`, a címsor `Gomb-események` |

**Továbbfejlesztési lehetőségek:**

- A címsor akkor is mutassa az egér helyét, ha az egér a Formon mozog (a Formnak is van `MouseMove` eseménye). Figyeld meg, hogy a Form és a gomb más-más pontot tekint 0; 0-nak!
- A gomb is váltson színt, amíg az egér rajta van (`BackColor`).

---

## 1.3 Színező

**Cél:** négy színes téglalap. Amelyikre kattintasz, annak a színét veszi fel az ablak háttere. Az *Alaphelyzet* gomb visszaállítja az eredeti színt, a *Kilép* bezárja a programot.

**UI-vázlat:**

<!-- pdf-svg-begin: img/wf_colors.svg -->
```text
┌─ Színező ──────────────────────────────────┐
│                                            │
│  Kattints valamelyik színes téglalapra!    │
│                                            │
│          ▓▓▓▓▓▓▓▓▓▓▓▓▓▓  ← világoskék      │
│          ▓▓▓▓▓▓▓▓▓▓▓▓▓▓  ← zöld            │
│          ▓▓▓▓▓▓▓▓▓▓▓▓▓▓  ← kékeszöld       │
│          ▓▓▓▓▓▓▓▓▓▓▓▓▓▓  ← lila            │
│                                            │
│     (Alaphelyzet)        (Kilép)           │
│                                            │
└────────────────────────────────────────────┘
```
<!-- pdf-svg-end -->

**Vezérlők:**

| Mire való? | Típus | Beállítás (Properties) |
|---|---|---|
| az ablak | Form | Text: `Színező` |
| a felirat | Label | Text: `Kattints valamelyik színes téglalapra!` |
| négy színes téglalap | Label | Text: üres, **AutoSize: `False`**, méret pl. 140 × 25; BackColor: `PaleTurquoise`, `SpringGreen`, `Teal`, `Violet` |
| alaphelyzet | Button | Text: `Alaphelyzet` |
| kilépés | Button | Text: `Kilép` |

> **Új elem: egy eseménykezelő több vezérlőhöz, a `sender` paraméter**
>
> Négy majdnem egyforma eseménykezelő helyett elég **egy**: mind a négy Label `Click` eseménye ugyanarra a metódusra iratkozik fel. Hogy éppen melyikre kattintottak, azt az eseménykezelő első paramétere, a **`sender`** („küldő”) mondja meg.
>
> ```csharp
> cyanLabel.Click += ColorLabel_Click;      // mind a négy színes Label
> greenLabel.Click += ColorLabel_Click;     // ugyanarra a metódusra
> // … a másik kettő is …
>
> private void ColorLabel_Click(object? sender, EventArgs e)
> {
>     if (sender is Label clickedLabel)      // ha a küldő egy Label, clickedLabel néven elérjük
>     {
>         this.BackColor = clickedLabel.BackColor;
>     }
> }
> ```
>
> A `Close()` bezárja az ablakot. Ha ez a program egyetlen ablaka, a program is leáll.

**Működés:**

1. Bármelyik színes téglalapra kattintva a Form háttere a téglalap színére vált (egy közös eseménykezelő, `sender`).
2. Az *Alaphelyzet* gomb az ablak alapszínét állítja vissza (`SystemColors.Control`).
3. A *Kilép* gomb bezárja a programot (`Close()`).

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Mind a négy téglalapra kattintasz egymás után | a háttér mindig a megfelelő színre vált |
| A felirat szövegére kattintasz | nem történik semmi |
| *Alaphelyzet* | az eredeti szürke háttér |
| *Kilép* | a program bezárul |

**Továbbfejlesztési lehetőségek:**

- A címsor mutassa a kiválasztott szín nevét: `clickedLabel.BackColor.Name` (például `Teal`).
- Egy ötödik, *Véletlen szín* gomb: `Color.FromArgb(Random.Shared.Next(256), Random.Shared.Next(256), Random.Shared.Next(256))`.

---

## 1.4 Szöveg formázás

**Cél:** egy feliratot gombokkal lehet formázni: színezni, igazítani, nagyítani, kicsinyíteni. Minden gomb azt csinálja a szöveggel, ami a feliratán áll.

**UI-vázlat:**

<!-- pdf-svg-begin: img/wf_format.svg -->
```text
┌─ Szöveg formázás ──────────────────────────────────┐
│                                                    │
│  «Helló világ!                                  »  │
│                                                    │
│   (Kék betű)      (Fehér háttér)    (Töröl)        │
│   (Balra)         (Középre)         (Jobbra)       │
│   (Nagybetűs)     (Nagyít)          (Kicsinyít)    │
│                                                    │
│   (Alaphelyzet)                     (Kilép)        │
│                                                    │
└────────────────────────────────────────────────────┘
```
<!-- pdf-svg-end -->

**Vezérlők:**

| Mire való? | Típus | Beállítás (Properties) |
|---|---|---|
| az ablak | Form | Text: `Szöveg formázás` |
| a formázott szöveg | Label | Text: `Helló világ!`, **AutoSize: `False`**, széles (pl. 420 × 50), Font: 12-es méret, BorderStyle: `FixedSingle` |
| kilenc formázó gomb | Button | a feliratuk a vázlat szerint |
| alaphelyzet, kilépés | Button | Text: `Alaphelyzet`, `Kilép` |

> **Új elem: a Label tulajdonságai kódból**
>
> Amit a Properties ablakban beállítasz, azt kódból is megváltoztathatod futás közben:
>
> ```csharp
> sampleLabel.ForeColor = Color.Blue;                       // betűszín
> sampleLabel.BackColor = Color.White;                      // háttérszín
> sampleLabel.TextAlign = ContentAlignment.MiddleCenter;    // középre igazítás
> sampleLabel.Font = new Font(sampleLabel.Font.FontFamily, sampleLabel.Font.Size + 2);  // 2-vel nagyobb betű
> ```
>
> Az igazítás csak akkor látszik, ha a Label szélesebb a szövegnél: ehhez az **`AutoSize`** legyen `False`, és húzd szélesre a Labelt.

**Működés:**

1. *Kék betű*: a szöveg kék lesz. *Fehér háttér*: a felirat háttere fehér lesz. *Töröl*: a szöveg eltűnik.
2. *Balra*, *Középre*, *Jobbra*: a szöveget a felirat bal szélére, közepére, jobb szélére igazítja (`MiddleLeft`, `MiddleCenter`, `MiddleRight`).
3. *Nagybetűs*: csupa nagybetűs lesz a szöveg.
4. *Nagyít*: 2-vel nagyobb betűméret. *Kicsinyít*: 2-vel kisebb, de **6 alá nem mehet**.
5. *Alaphelyzet*: minden visszaáll úgy, ahogy induláskor volt (szöveg, színek, igazítás, 12-es méret). *Kilép*: a program bezárul.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| *Kék betű*, majd *Fehér háttér* | kék szöveg fehér alapon |
| *Jobbra*, majd *Középre* | a szöveg előbb a jobb szélre, aztán középre kerül |
| *Nagyít* háromszor | a betűméret 18 |
| *Kicsinyít* tízszer | a betűméret 6-nál megáll, nem lesz kisebb |
| *Töröl*, majd *Alaphelyzet* | újra `Helló világ!`, alap színekkel, 12-es mérettel |

**Továbbfejlesztési lehetőségek:**

- A *Nagybetűs* gomb váltson: ha a szöveg már nagybetűs, legyen kisbetűs, és a gomb felirata is cserélődjön (`Nagybetűs` ↔ `Kisbetűs`).
- A címsor mindig mutassa az aktuális betűméretet: `Szöveg formázás – 14 pt`.

---

## 1.5 Rendezett ablak

**Cél:** az előző feladat (1.4) ablakát rendbe teszed: a gombok egyforma méretűek, pontosan egy vonalban vannak, egyenlő a távolság köztük, és az ablakot nem lehet összevissza húzni. Ez a feladat **kódolás nélküli**: mindent a designerben csinálsz.

**UI-vázlat:**

<!-- pdf-svg-begin: img/wf_tidy.svg -->
```text
┌─ Szöveg formázás ──────────────────────── _  × ┐   ← nincs teljes képernyő gomb
│                                                │
│  «Helló világ!                              »  │
│                                                │
│   (Kék betű   ) (Fehér háttér) (Töröl     )    │   ← egyforma méret,
│   (Balra      ) (Középre     ) (Jobbra    )    │     egyenlő távolság
│   (Nagybetűs  ) (Nagyít      ) (Kicsinyít )    │
│                                                │
│   (Alaphelyzet)                (Kilép     )    │
│                                                │
└────────────────────────────────────────────────┘
```
<!-- pdf-svg-end -->

> **Új elem: fix méretű ablak és a Layout eszköztár**
>
> **Fix ablak.** A kis, „űrlapszerű” programok ablakát nem érdemes átméretezni, mert attól semmi nem lesz jobb rajta, csak szétesik. A Form beállításai:
>
> - `FormBorderStyle = FixedSingle`: az ablak szélét nem lehet húzni;
> - `MaximizeBox = False`: nincs teljes képernyő gomb;
> - `StartPosition = CenterScreen`: a képernyő közepén nyílik meg.
>
> **Layout eszköztár** (*View → Toolbars → Layout*; ugyanezek a parancsok a *Format* menüben is megvannak):
>
> - Több vezérlőt egyszerre a **Ctrl** nyomva tartásával kattintva, vagy egérrel keretet húzva jelölsz ki.
> - **Az elsőként kijelölt vezérlő a viszonyítási alap:** a többi ehhez igazodik. A Visual Studio fehér fogantyúkkal jelöli, a többit feketével.
> - A legfontosabb parancsok: **Align Lefts / Tops** (bal szélre / tetejére igazítás), **Make Same Size** (azonos méret), **Make Horizontal / Vertical Spacing Equal** (egyenlő vízszintes / függőleges távolság), **Center Horizontally** (vízszintesen középre az ablakban).

**Működés (lépésről lépésre):**

1. Nyisd meg az 1.4 megoldását (vagy vidd át egy új projektbe, a fejezet elején leírt módon).
2. Jelöld ki mind a 11 gombot, és tedd őket **azonos méretűre** (*Make Same Size*). Előbb azt a gombot jelöld ki, amelyiknek a mérete jó.
3. Az első oszlop gombjait igazítsd **bal szélre** (*Align Lefts*), és állíts be köztük **egyenlő függőleges távolságot** (*Make Vertical Spacing Equal*). Ugyanígy a második és a harmadik oszlopot.
4. A sorokat igazítsd a **tetejükre** (*Align Tops*), és állíts be egyenlő vízszintes távolságot.
5. A formázott szöveg Labeljét igazítsd vízszintesen középre (*Center Horizontally*).
6. A Formon: `FormBorderStyle = FixedSingle`, `MaximizeBox = False`, `StartPosition = CenterScreen`. Végül állítsd be a Form méretét úgy, hogy körben nagyjából egyforma margó maradjon.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Elindítod a programot | az ablak a képernyő közepén jelenik meg |
| Megpróbálod az ablak szélét húzni | nem változik a mérete |
| Megnézed a címsor gombjait | nincs teljes képernyő gomb, a kis méret és a bezárás működik |
| Megnézed a gombokat | egyforma méretűek, sorban és oszlopban egy vonalban állnak |
| Kipróbálod a gombokat | minden ugyanúgy működik, mint az 1.4-ben |

**Továbbfejlesztési lehetőségek:**

- Rendezd el ugyanígy a Színező (1.3) ablakát is: a négy színes téglalap legyen egyforma, egy oszlopban, egyenlő távolságra.
- Próbáld ki a `FormBorderStyle = FixedDialog` beállítást is, és nézd meg, miben más (nincs ikon a címsorban, a kis méret gomb is eltűnhet: `MinimizeBox = False`).

---

# 02 – Adatbevitel, ciklus, ListBox, állapot

| | |
|---|---|
| **Témakör** | adatbevitel szövegmezővel (TextBox) és számmezővel (NumericUpDown), lista (ListBox), billentyűzettel kezelhető űrlap, a program állapota mezőben (field) |
| **Előfeltétel** | CLI-ben: változók és adattípusok (`int`, `double`, `string`) [C# 1.3](https://github.com/JuhaszZoltan/CSharpConsole2026/releases/latest) · [Learn](https://learn.microsoft.com/dotnet/csharp/fundamentals/types/built-in-types); szöveg számmá alakítása hibakezeléssel (`double.TryParse`) [C# 1.6](https://github.com/JuhaszZoltan/CSharpConsole2026/releases/latest) · [Learn](https://learn.microsoft.com/dotnet/csharp/programming-guide/types/how-to-convert-a-string-to-a-number); elágazások (`if`–`else if`) [C# 2.1](https://github.com/JuhaszZoltan/CSharpConsole2026/releases/latest) · [Learn](https://learn.microsoft.com/dotnet/csharp/fundamentals/statements/selection); ciklusok (`for`, `foreach`) [C# 2.3, 3.1](https://github.com/JuhaszZoltan/CSharpConsole2026/releases/latest) · [Learn](https://learn.microsoft.com/dotnet/csharp/fundamentals/statements/iteration); véletlenszám (`Random`) [C# 2.5](https://github.com/JuhaszZoltan/CSharpConsole2026/releases/latest) · [Learn](https://learn.microsoft.com/dotnet/fundamentals/runtime-libraries/system-random); típuskonverzió (`(double)`, `(int)`) [C# 1.5](https://github.com/JuhaszZoltan/CSharpConsole2026/releases/latest) · [Learn](https://learn.microsoft.com/dotnet/csharp/programming-guide/types/casting-and-type-conversions) |
| **Becsült idő** | kb. 10 tanóra |

## 2.0 Elnevezési szabályok

<!-- pdf-breakable -->

Eddig mindenki a saját rendszerével nevezte el a vezérlőit. Innentől egy **közös, elterjedt szabályt** követünk, mert így más is (és pár hét múlva te is) első ránézésre érti a kódot.

A név két részből áll: **előtag** (kisbetűvel, a vezérlő típusa) + **angol szó vagy szavak** (nagy kezdőbetűvel, mire való). Például: `txtName`, `btnCalculate`, `lblResult`.

| Vezérlő | Előtag | Példa |
|---|---|---|
| Button | `btn` | `btnCalculate` |
| CheckBox | `chk` | `chkBold` |
| ComboBox | `cmb` | `cmbCurrency` |
| DataGridView | `dgv` | `dgvStudents` |
| DataGridView oszlopa | `col` | `colName` |
| DateTimePicker | `dtp` | `dtpBirthDate` |
| Form | `Frm` | `FrmMain`¹ |
| GroupBox | `grp` | `grpDrinks` |
| Label | `lbl` | `lblResult`² |
| ListBox | `lst` | `lstItems` |
| ListView | `lvw` | `lvwSales` |
| MenuStrip és a menüpontjai | `mnu` | `mnuMain`, `mnuFileOpen` |
| NumericUpDown | `nud` | `nudAge` |
| Panel | `pnl` | `pnlGame` |
| Párbeszédablakok (OpenFileDialog, …) | `dlg` | `dlgOpen` |
| PictureBox | `pic` | `picSmiley` |
| ProgressBar | `prg` | `prgTimeLeft` |
| RadioButton | `rdb` | `rdbCoffee` |
| TableLayoutPanel | `tlp` | `tlpForm` |
| TextBox | `txt` | `txtName` |
| Timer | `tmr` | `tmrGame` |
| TrackBar | `trk` | `trkRed` |

¹ A Form egy osztály (class), az osztályok neve pedig C#-ban nagy kezdőbetűs (PascalCase). Ezért itt az előtag is nagybetűvel kezdődik.

² A statikus feliratokat (amiket kódból sosem változtatsz) nem kötelező elnevezni. Ha mégis elnevezed őket:

   - **ugyanaz a név, más előtag**, ha a felirat egy mezőhöz tartozik: a „Név:” felirat `lblName`, mellette a mező `txtName`;
   - **`Caption` utótag**, ha a Labelnek is van változó tartalmú párja: `lblResultCaption` („Eredmény:”) és mellette `lblResult` (amibe a program ír);
   - ami nem tartozik semmihez: `lblTitle`, `lblInstructions`, `lblHint`.

A szabályok:

1. Az előtag kötelező, a név többi részét te választod. A feladatokban szereplő nevek **csak példák**.
2. Sorszám nem lehet a névben: `lblText1` helyett `lblTitle`, `lblQuestion`.
3. Kötelező elnevezni mindent, amire a kód hivatkozik. A statikus feliratokat nem kötelező (lásd ²).

---

## 2.1 Műveletek

**Cél:** két számmal a négy alapművelet. Az eredmény egy csak olvasható mezőbe kerül, a fölötte álló felirat pedig megmondja, melyik művelet eredménye. Ha a felhasználó átírja valamelyik számot, a régi eredmény eltűnik.

**UI-vázlat:**

<!-- pdf-svg-begin: img/wf_operations.svg -->
```text
┌─ Alapműveletek ──────────────────────────────────┐
│                                                  │
│  1. adat:                2. adat:                │
│  [első szám        ]     [második szám      ]    │
│                                                  │
│            «Művelet eredménye:»                  │
│            [eredmény          ]  ← csak olvasható│
│                                                  │
│  (Összeadás)                     (Kivonás)       │
│  (Szorzás)                       (Osztás)        │
│                                                  │
│                  (Kilépés)                       │
│                                                  │
└──────────────────────────────────────────────────┘
```
<!-- pdf-svg-end -->

**Vezérlők:**

| Példanév | Típus | Beállítás |
|---|---|---|
| `FrmOperations` | Form | Text: `Alapműveletek` |
| `txtFirst`, `txtSecond` | TextBox | |
| `lblResultCaption` | Label | Text: `Művelet eredménye:` |
| `txtResult` | TextBox | ReadOnly: `True` |
| `btnAdd`, `btnSubtract`, `btnMultiply`, `btnDivide` | Button | Text: `Összeadás`, `Kivonás`, `Szorzás`, `Osztás` |
| `btnExit` | Button | Text: `Kilépés` |

> **Új elem: TextBox, beolvasás `double.TryParse`-szal, a `TextChanged` esemény**
>
> - A **TextBox** szövegmező: a `Text` tulajdonsága az, amit a felhasználó beírt. Ez mindig **szöveg** (`string`), még akkor is, ha számot írtak bele.
> - A számmá alakítást a CLI-ből ismert `TryParse` végzi. Ha nem sikerül, ne számolj, hanem szólj a felhasználónak:
>
> ```csharp
> if (!double.TryParse(txtFirst.Text, out double first))
> {
>     MessageBox.Show("Az első adat nem szám!", "Hiba", MessageBoxButtons.OK, MessageBoxIcon.Error);
>     txtFirst.Focus();        // a kurzor a hibás mezőbe ugrik
>     return;
> }
> ```
>
> - A `TextChanged` esemény a TextBox szövegének **minden** változásakor lefut (minden leütésnél).
> - `ReadOnly = True`: a mezőt a program írja, a felhasználó nem gépelhet bele.

**Működés:**

1. Bármelyik műveleti gombra: ha valamelyik adat nem szám, hibaüzenet, és a kurzor a hibás mezőbe kerül.
2. Ha mindkettő szám, az eredmény a `txtResult`-ba kerül, a felirat pedig a művelet nevét mutatja: `Összeg:`, `Különbség:`, `Szorzat:`, `Hányados:`.
3. Osztásnál, ha a második adat 0, ne számolj: az eredménymezőbe kerüljön ez: `Nullával nem lehet osztani!`, a felirat pedig legyen `Művelet eredménye:`
4. Ha bármelyik adatmező szövege megváltozik (`TextChanged`), az eredménymező ürüljön ki, a felirat pedig legyen újra `Művelet eredménye:`. Elég erre **egy** közös eseménykezelő (lásd 1.3).

**Ellenőrizd:**

| 1. adat | 2. adat | Gomb | Elvárt felirat és eredmény |
|---|---|---|---|
| `7` | `1` | Összeadás | `Összeg:` 8 |
| `7` | `1` | Kivonás | `Különbség:` 6 |
| `2,5` | `4` | Szorzás | `Szorzat:` 10 |
| `7` | `2` | Osztás | `Hányados:` 3,5 |
| `7` | `0` | Osztás | `Művelet eredménye:` Nullával nem lehet osztani! |
| `hét` | `1` | bármelyik | hibaüzenet, a kurzor az 1. adat mezőjében |
| `2.5` | `4` | bármelyik | hibaüzenet: a magyar Windowson a tizedesjel vessző, nem pont |
| eredmény után átírod az 1. adatot | | | az eredmény és a felirat törlődik |

**Továbbfejlesztési lehetőségek:**

- A négy műveleti gomb is használjon egy közös eseménykezelőt: a `sender`-ből derüljön ki, melyik műveletet kell elvégezni.
- Az eredmény legfeljebb 4 tizedesjegyre kerekítve jelenjen meg (`Math.Round(result, 4)`).

---

## 2.2 Űrlap billentyűzettel

**Cél:** egy jelentkezési űrlap, amit **egér nélkül** is kényelmesen ki lehet tölteni: a **Tab** a következő mezőre ugrik, mindig a logikus sorrendben, az **Enter** elküldi az űrlapot, az **Esc** pedig törli.

**UI-vázlat:**

<!-- pdf-svg-begin: img/wf_form_keys.svg -->
```text
┌─ Jelentkezés ────────────────────────────────────┐
│                                                  │
│  Név:            [név                     ]  ①   │
│  E-mail:         [e-mail                  ]  ②   │
│  Telefon:        [telefon                 ]  ③   │
│  Születési év:   [év      ]                  ④   │
│                                                  │
│        (Jelentkezem) ⑤      (Törlés) ⑥           │
│         ← Enter              ← Esc               │
│                                                  │
└──────────────────────────────────────────────────┘
```
<!-- pdf-svg-end -->

**Vezérlők:**

| Példanév | Típus | Beállítás |
|---|---|---|
| `FrmApplication` | Form | Text: `Jelentkezés`; **AcceptButton: `btnApply`**, **CancelButton: `btnClear`** |
| `txtName`, `txtEmail`, `txtPhone` | TextBox | |
| `nudBirthYear` | NumericUpDown | Minimum: `1950`, Maximum: `2015`, Value: `2008` |
| `btnApply` | Button | Text: `Jelentkezem` |
| `btnClear` | Button | Text: `Törlés` |

> **Új elem: a Tab-sorrend és az alapértelmezett gombok**
>
> - A **Tab** billentyű a vezérlők között a `TabIndex` tulajdonság sorrendjében lép (0, 1, 2…). A Visual Studio a felrakás sorrendjében számozza őket, ezért ez gyakran rossz.
> - Legkényelmesebb a *View → Tab Order* nézetben beállítani: ilyenkor minden vezérlőn ott a sorszáma, és **a kívánt sorrendben rájuk kattintva** átszámozod őket. A végén nyomj **Esc**-et.
> - `TabStop = False`: erre a vezérlőre a Tab nem áll rá (például egy csak olvasható mezőre).
> - A Form **`AcceptButton`** tulajdonságában megadott gomb az **Enter**re, a **`CancelButton`** gomb az **Esc**-re „nyomódik meg”. Mindkettőt a Form Properties ablakában, legördülő listából választod ki.

**Működés:**

1. Rakd fel a vezérlőket **szándékosan összevissza sorrendben** (például előbb a gombokat), és indítsd el a programot. Nyomkodd a Tab-ot: figyeld meg, milyen sorrendben ugrál.
2. Állítsd be a Tab-sorrendet a *View → Tab Order* nézetben: név, e-mail, telefon, születési év, *Jelentkezem*, *Törlés*. A feliratok sorszáma nem számít, rájuk a Tab úgysem áll rá.
3. *Jelentkezem* (vagy Enter): ha a név vagy az e-mail üres, hibaüzenet, és a kurzor az első üres mezőbe kerül. Különben üzenetablakban jelenjen meg az összefoglaló: `Kiss Anna (2008) jelentkezése rögzítve.`
4. *Törlés* (vagy Esc): minden szövegmező kiürül, a születési év visszaáll 2008-ra, a kurzor a névmezőbe kerül.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Elindítod | a kurzor a névmezőben villog |
| Tab-ot nyomsz négyszer | név → e-mail → telefon → év → *Jelentkezem* |
| Kitöltöd a nevet és az e-mailt, aztán Enter | megjelenik az összefoglaló |
| Csak a nevet töltöd ki, Enter | hibaüzenet, a kurzor az e-mail mezőben |
| Kitöltesz mindent, aztán Esc | minden mező üres, az év 2008 |
| Shift+Tab | visszafelé lépked |

**Továbbfejlesztési lehetőségek:**

- Gyorsbillentyűk: ha a gomb felirata `&Jelentkezem`, akkor az **Alt+J** is megnyomja (a J alá kis vonal kerül). Ugyanígy egy Label `&Név:` felirata az Alt+N-re a **következő Tab-sorszámú** mezőbe ugrik, ezért ott is számít a jó sorrend!
- Nézd vissza a 2.1 ablakát: állítsd be ott is a Tab-sorrendet, a csak olvasható eredménymezőnek pedig `TabStop = False` legyen.

---

## 2.3 Intervallum

**Cél:** a program megmondja, hogy egy szám benne van-e egy megadott zárt intervallumban (a határok is beletartoznak). Számokat most nem gépelünk, hanem számmezőben állítunk be, így hibás bevitel nem is lehetséges.

**UI-vázlat:**

<!-- pdf-svg-begin: img/wf_interval.svg -->
```text
┌─ Intervallum ────────────────────────────────────┐
│                                                  │
│  Alsó határ:        Felső határ:                 │
│  [ -2       ▲▼]     [ 12       ▲▼]               │
│                                                  │
│  A vizsgált szám:                                │
│  [ 8        ▲▼]     (Megállapít)                 │
│                                                  │
│  «Benne van az intervallumban.»                  │
│                                                  │
└──────────────────────────────────────────────────┘
```
<!-- pdf-svg-end -->

**Vezérlők:**

| Példanév | Típus | Beállítás |
|---|---|---|
| `FrmInterval` | Form | Text: `Intervallum` |
| `nudLower`, `nudUpper`, `nudNumber` | NumericUpDown | Minimum: `-1000`, Maximum: `1000` |
| `btnCheck` | Button | Text: `Megállapít` |
| `lblResult` | Label | Text: üres, Font: félkövér |

> **Új elem: NumericUpDown**
>
> - A **NumericUpDown** számbeviteli mező kis fel-le nyilakkal. Csak számot fogad el, és csak a `Minimum` és `Maximum` közötti értéket.
> - Az értéke a `Value` tulajdonság, **`decimal`** típusú. Ha egész számként kell: `int lower = (int)nudLower.Value;`
> - Alapértelmezés szerint 0 és 100 között enged értéket: negatív számokhoz a `Minimum`-ot is át kell állítani!

**Működés:**

1. A *Megállapít* gombra:
   - ha az alsó határ nagyobb a felsőnél, a `lblResult` piros betűvel írja: `Az alsó határ nem lehet nagyobb a felsőnél!`
   - különben írja ki zölddel: `Benne van az intervallumban.`, vagy pirossal: `Nincs benne az intervallumban.`
2. Ha bármelyik számmező értéke változik (`ValueChanged`), az eredmény Label ürüljön ki.

**Ellenőrizd:**

| Alsó | Felső | Szám | Elvárt eredmény |
|---|---|---|---|
| -2 | 12 | 8 | `Benne van az intervallumban.` (zöld) |
| -2 | 12 | -3 | `Nincs benne az intervallumban.` (piros) |
| -2 | 12 | 12 | benne van (a határ is beletartozik) |
| -2 | 12 | -2 | benne van |
| 5 | 1 | 3 | `Az alsó határ nem lehet nagyobb a felsőnél!` |

**Továbbfejlesztési lehetőségek:**

- Ne kelljen gomb: a `ValueChanged` eseményre azonnal frissüljön az eredmény.
- Egy második Label azt is írja ki, hogy a szám a nyílt intervallumban (a határok nélkül) benne van-e.

---

## 2.4 Kockadobások

**Cél:** a felhasználó megadja, hányszor dobjunk egy dobókockával, a program pedig kiírja az összes dobást egy többsoros szövegmezőbe.

**UI-vázlat:**

<!-- pdf-svg-begin: img/wf_dice.svg -->
```text
┌─ Kockadobások ───────────────────────────────────┐
│                                                  │
│  Hány kockadobást kérsz?  [ 78     ▲▼]           │
│                                                  │
│  ┌────────────────────────────────────────┐      │
│  │ 5 6 4 3 6 1 2 5 5 5 2 4 3 1 6 5 4 ...  │      │
│  │ 1 1 4 6 3 2 1 2 1 3 4 3 4 5 3 6 ...    │      │
│  │                                        │      │
│  └────────────────────────────────────────┘      │
│     ↑ többsoros, görgethető, csak olvasható      │
│                                                  │
│  «Összeg: 263, átlag: 3,37»      (Dobás)         │
│                                                  │
└──────────────────────────────────────────────────┘
```
<!-- pdf-svg-end -->

**Vezérlők:**

| Példanév | Típus | Beállítás |
|---|---|---|
| `FrmDice` | Form | Text: `Kockadobások` |
| `nudCount` | NumericUpDown | Minimum: `1`, Maximum: `1000`, Value: `10` |
| `txtRolls` | TextBox | **Multiline: `True`**, ScrollBars: `Vertical`, ReadOnly: `True`, pl. 400 × 150 |
| `btnRoll` | Button | Text: `Dobás` |
| `lblSum` | Label | Text: üres |

> **Új elem: többsoros TextBox, ciklus eredménye egy mezőben**
>
> - Ha a TextBox `Multiline = True`, több sort is mutat. `ScrollBars = Vertical` mellett görgethető is, ha nem fér ki a szöveg.
> - A ciklusban **ne** írd felül minden lépésben a `Text`-et, hanem **fűzd hozzá** az új dobást az `AppendText` metódussal:
>
> ```csharp
> txtRolls.Clear();                                   // előbb kiürítjük
> for (int i = 0; i < count; i++)
> {
>     int roll = Random.Shared.Next(1, 7);            // 1 és 6 között
>     txtRolls.AppendText($"{roll} ");
> }
> ```

**Működés:**

1. A *Dobás* gombra a program annyi véletlen dobást ír a többsoros mezőbe, amennyit a `nudCount` mutat, szóközzel elválasztva.
2. Minden új dobássorozat előtt a mező kiürül.
3. Egy Label (`lblSum`) írja ki a dobások összegét és átlagát, két tizedesjegyre: `Összeg: 263, átlag: 3,37`.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| 10 dobást kérsz | pontosan 10 szám, mind 1 és 6 között |
| Ugyanezt még egyszer | 10 **új** szám, nem 20 |
| 1000 dobást kérsz | a mező görgethető, az átlag 3,5 körüli |
| 1 dobást kérsz | egy szám; az összeg és az átlag megegyezik vele |

**Továbbfejlesztési lehetőségek:**

- Számold meg, hány hatost dobott a gép, és írd ki: `Hatosok száma: 13`.
- Két kockával dobj: egy dobás két szám összege legyen (2 és 12 között).

---

## 2.5 Bevásárlólista

**Cél:** egy bevásárlólista, amihez tételeket lehet hozzáadni, a kijelölt tételt törölni, vagy az egészet egyszerre üríteni.

**UI-vázlat:**

<!-- pdf-svg-begin: img/wf_shopping.svg -->
```text
┌─ Bevásárlólista ─────────────────────────────────┐
│                                                  │
│  [új tétel neve            ]   (Hozzáad)         │
│                                                  │
│  ┌──────────────────────────┐  (Kijelölt törlése)│
│  │ alma                     │                    │
│  │ kenyér                   │  (Összes törlése)  │
│  │ tej                      │                    │
│  │ ...                      │                    │
│  └──────────────────────────┘                    │
│  «3 tétel»                                       │
│                                                  │
└──────────────────────────────────────────────────┘
```
<!-- pdf-svg-end -->

**Vezérlők:**

| Példanév | Típus | Beállítás |
|---|---|---|
| `FrmShoppingList` | Form | Text: `Bevásárlólista`; AcceptButton: `btnAdd` |
| `txtNewItem` | TextBox | PlaceholderText: `új tétel neve` |
| `btnAdd` | Button | Text: `Hozzáad` |
| `lstItems` | ListBox | |
| `btnRemoveSelected`, `btnClear` | Button | Text: `Kijelölt törlése`, `Összes törlése` |
| `lblCount` | Label | Text: `0 tétel` |

> **Új elem: ListBox**
>
> - A **ListBox** egy lista, ami több elemet mutat egymás alatt. Az elemei az `Items` gyűjteményben vannak.
> - `lstItems.Items.Add("tej")`: új elem a lista végére; `Items.RemoveAt(…)`: adott sorszámú elem törlése; `Items.Clear()`: minden elem törlése; `Items.Count`: hány elem van benne.
> - A kijelölt elem a `SelectedItem` (ha nincs kijelölés: `null`), a sorszáma a `SelectedIndex` (ha nincs kijelölés: `-1`).
>
> ```csharp
> if (lstItems.SelectedIndex == -1)
> {
>     MessageBox.Show("Előbb jelölj ki egy tételt!");
>     return;
> }
> lstItems.Items.RemoveAt(lstItems.SelectedIndex);
> ```

**Működés:**

1. *Hozzáad* (vagy Enter): ha a mező üres (vagy csak szóköz van benne), ne történjen semmi. Különben a tétel bekerül a listába, a mező kiürül, és a kurzor visszakerül bele, hogy rögtön jöhessen a következő tétel.
2. *Kijelölt törlése*: ha nincs kijelölt tétel, üzenet; különben a kijelölt tétel törlődik.
3. *Összes törlése*: a lista kiürül.
4. A `lblCount` minden változás után mutassa, hány tétel van a listában.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Beírod: `alma`, Enter, `kenyér`, Enter | két tétel a listában, `2 tétel`, a mező üres |
| Üres mezővel *Hozzáad* | nem kerül be üres sor |
| Csak szóközöket írsz be, *Hozzáad* | nem kerül be semmi |
| Kijelölöd a `kenyér`-t, *Kijelölt törlése* | csak a `kenyér` tűnik el |
| Kijelölés nélkül *Kijelölt törlése* | üzenet, a lista nem változik |
| *Összes törlése* | üres lista, `0 tétel` |

**Továbbfejlesztési lehetőségek:**

- Dupla kattintás egy tételen (`DoubleClick` esemény) is törölje azt.
- A *Kijelölt törlése* gomb csak akkor legyen aktív, ha van kijelölés (`SelectedIndexChanged` esemény, `Enabled`).

---

## 2.6 Biztos vagy benne?

**Cél:** a Bevásárlólista (2.5) folytatása. Az *Összes törlése* előtt a program rákérdez, hogy biztosan törölni akarod-e az egész listát, és csak akkor töröl, ha *Igen*-t választasz.

> **Új elem: MessageBox Igen/Nem gombokkal, `DialogResult`**
>
> A `MessageBox.Show` visszaadja, melyik gombbal zárták be az üzenetablakot. Ezt egy `DialogResult` típusú változóban kapod meg:
>
> ```csharp
> DialogResult answer = MessageBox.Show(
>     "Biztosan törlöd az egész listát?", "Megerősítés",
>     MessageBoxButtons.YesNo, MessageBoxIcon.Question);
>
> if (answer == DialogResult.Yes)
> {
>     lstItems.Items.Clear();
> }
> ```

**Működés:**

1. *Összes törlése*: ha a lista üres, ne kérdezzen semmit. Különben kérdezzen rá (Igen/Nem), és csak *Igen* esetén töröljön.
2. *Kijelölt törlése*: a kérdésben szerepeljen a tétel neve is: `Biztosan törlöd: kenyér?`
3. Az üzenetablakban **a Nem legyen az alapértelmezett gomb**, hogy egy véletlen Enter ne töröljön: ehhez a `MessageBox.Show` ötödik paramétere `MessageBoxDefaultButton.Button2`.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| 3 tétel, *Összes törlése*, *Nem* | a lista változatlan |
| 3 tétel, *Összes törlése*, *Igen* | a lista üres |
| Üres lista, *Összes törlése* | nincs kérdés |
| `kenyér` kijelölve, *Kijelölt törlése* | `Biztosan törlöd: kenyér?` |
| A kérdésnél rögtön Entert nyomsz | nem töröl (a *Nem* az alapértelmezett) |

**Továbbfejlesztési lehetőségek:**

- A *Kilépés* gomb is kérdezzen rá: `Biztosan kilépsz? A lista elvész.` (Az ablak X gombjára ez még nem működik; azt a 04. fejezetben oldjuk meg.)

---

## 2.7 Dolgozatpontok

**Cél:** egy dolgozat pontszámait rögzítjük: név és pontszám kerül a listába, a program pedig bármikor megmondja az eddigi átlagot és a legjobb eredményt.

**UI-vázlat:**

<!-- pdf-svg-begin: img/wf_scores.svg -->
```text
┌─ Dolgozatpontok ─────────────────────────────────┐
│                                                  │
│  Név:        [név                     ]          │
│  Pontszám:   [ 0      ▲▼]   (Rögzít)             │
│                                                  │
│  ┌──────────────────────────────────┐            │
│  │ Kiss Anna – 78 pont              │            │
│  │ Nagy Bence – 64 pont             │            │
│  │ ...                              │            │
│  └──────────────────────────────────┘            │
│                                                  │
│  (Statisztika)   «Átlag: 71,00 · legjobb: 78»    │
│                                                  │
└──────────────────────────────────────────────────┘
```
<!-- pdf-svg-end -->

**Vezérlők:**

| Példanév | Típus | Beállítás |
|---|---|---|
| `FrmTestScores` | Form | Text: `Dolgozatpontok` |
| `txtName` | TextBox | |
| `nudScore` | NumericUpDown | Minimum: `0`, Maximum: `100` |
| `btnRecord` | Button | Text: `Rögzít` |
| `lstScores` | ListBox | |
| `btnStatistics` | Button | Text: `Statisztika` |
| `lblStatistics` | Label | Text: üres |

> **Új elem: mező (field) a Form osztályban, a program állapota**
>
> Egy metóduson belül létrehozott változó a metódus végén megszűnik. Ha valamire **két kattintás között** is emlékezni kell (például az eddigi pontok összegére), azt a Form osztály **mezőjében** (field) tárold: a metódusokon kívül, az osztályban deklaráld.
>
> ```csharp
> public partial class FrmTestScores : Form
> {
>     private int scoreSum = 0;      // mezők: amíg az ablak él, megőrzik az értéküket
>     private int scoreCount = 0;
>
>     // … konstruktor, eseménykezelők: itt használod és módosítod őket …
> }
> ```

**Működés:**

1. *Rögzít*: ha a név üres, hibaüzenet. Különben a listába kerül: `Kiss Anna – 78 pont`, és a pontszám hozzáadódik az összeghez, a darabszám nő eggyel, a legjobb pontszám pedig frissül, ha kell (ezek **mezők**). A névmező kiürül, a pontszám 0 lesz.
2. *Statisztika*: ha még nincs rögzített pontszám, üzenet. Különben a `lblStatistics` írja ki az átlagot két tizedesjegyre és a legjobb pontszámot: `Átlag: 71,00 · legjobb: 78`.

Vigyázz: két `int` hányadosa egész szám lenne (`142 / 2` → `71`, de `143 / 2` → `71` is). Az átlaghoz előbb alakítsd valamelyiket `double`-lé: `(double)scoreSum / scoreCount`.

**Ellenőrizd:**

| Rögzített adatok | *Statisztika* után |
|---|---|
| (még semmi) | üzenet: nincs még adat |
| Kiss Anna 78, Nagy Bence 64 | `Átlag: 71,00 · legjobb: 78` |
| + Tóth Csaba 65 | `Átlag: 69,00 · legjobb: 78` |
| + Szabó Dóra 100 | `Átlag: 76,75 · legjobb: 100` |
| üres névvel *Rögzít* | hibaüzenet, semmi nem változik |

**Továbbfejlesztési lehetőségek:**

- A pontszám mellé kerüljön az érdemjegy is a listába (például a szakmai vizsga skálájával, 0–39: elégtelen, 40–49: elégséges, 50–59: közepes, 60–79: jó, 80–100: jeles).
- *Új dolgozat* gomb: kiüríti a listát **és** visszaállítja a mezőket. (Mi történne, ha csak a listát ürítenéd?)

---

## 2.8 Kő-papír-olló

**Cél:** kő-papír-olló a gép ellen. A játékos a saját gombjaival választ, a gép véletlenszerűen. Mindkét választás színes gombbal látszik, az eredmény üzenetablakban jelenik meg, a pontállás pedig folyamatosan látszik.

**UI-vázlat:**

<!-- pdf-svg-begin: img/wf_rps.svg -->
```text
┌─ Kő-papír-olló ──────────────────────────────────┐
│                                                  │
│   Játékos:   (Kő)    (Papír)    (Olló)           │
│                                                  │
│   Gép:       (Kő)    (Papír)    (Olló)  ← tiltva │
│                                                  │
│   «Játékos: 2 – Gép: 1»                          │
│                                                  │
└──────────────────────────────────────────────────┘
```
<!-- pdf-svg-end -->

**Vezérlők:**

| Példanév | Típus | Beállítás |
|---|---|---|
| `FrmRockPaperScissors` | Form | Text: `Kő-papír-olló` |
| `btnPlayerRock`, `btnPlayerPaper`, `btnPlayerScissors` | Button | Text: `Kő`, `Papír`, `Olló` |
| `btnComputerRock`, `btnComputerPaper`, `btnComputerScissors` | Button | Text: `Kő`, `Papír`, `Olló`; **Enabled: `False`** |
| `lblScore` | Label | Text: `Játékos: 0 – Gép: 0` |

> **Új elem: letiltott gomb mint kijelző, a gomb színének visszaállítása**
>
> - A gép gombjai `Enabled = False` beállítással „kijelzők”: látszanak, színt kaphatnak, de a felhasználó nem kattinthat rájuk.
> - A kiválasztott gombot színezd ki (`BackColor`). Az eredeti kinézetet így kapod vissza:
>
> ```csharp
> btnPlayerRock.BackColor = SystemColors.Control;
> btnPlayerRock.UseVisualStyleBackColor = true;      // újra a rendszer szerinti gomb
> ```
>
> - A pontállás két **mezőben** van (lásd 2.7), mert a játékok között is meg kell maradnia.

**Működés:**

1. A játékos rákattint valamelyik gombjára: az a gomb legyen **zöld**.
2. A gép véletlenszerűen választ (0, 1 vagy 2), és a választott gépi gomb legyen **narancssárga**.
3. Üzenetablak írja ki az eredményt: `Te nyertél!`, `A gép nyert!` vagy `Döntetlen!`. A szabály: a kő üti az ollót, az olló a papírt, a papír a követ.
4. A nyertes pontja nő, a `lblScore` frissül.
5. Az üzenetablak bezárása után minden gomb visszakapja az eredeti színét, és jöhet a következő kör.

**Ellenőrizd:**

| Játékos | Gép | Elvárt üzenet |
|---|---|---|
| Kő | Olló | `Te nyertél!` |
| Kő | Papír | `A gép nyert!` |
| Papír | Kő | `Te nyertél!` |
| Olló | Olló | `Döntetlen!` (pont nem változik) |
| (bármi) | (bármi) | a gép gombjaira kattintva nem történik semmi |
| több kör után | | a pontállás a nyert körök számát mutatja |

A gép választását nem tudod előre, ezért játssz addig, amíg minden fenti esetet láttál. (Tesztelés idejére a gép választását átmenetileg beégetheted a kódba is.)

**Továbbfejlesztési lehetőségek:**

- A játékos három gombja egy közös eseménykezelőt használjon (`sender`).
- Aki előbb eléri a 3 pontot, megnyeri a meccset: ekkor üzenet, és a pontállás nullázódik.

---

## 2.9 Számkitaláló

**Cél:** a gép gondol egy számra 1 és 20 között, a játékos pedig a számgombokra kattintva tippel. Minden tipp után a gép megmondja, hogy a tipp kicsi vagy nagy, egy már kipróbált számra pedig nem lehet újra tippelni. A végén kiderül, hányadik tippre sikerült.

**UI-vázlat:**

<!-- pdf-svg-begin: img/wf_guess.svg -->
```text
┌─ Számkitaláló ───────────────────────────────────┐
│                                                  │
│  Gondoltam egy számra 1 és 20 között. Tippelj!   │
│                                                  │
│  (1) (2) (3) (4) (5) (6) (7) (8) (9) (10)        │
│  (11)(12)(13)(14)(15)(16)(17)(18)(19)(20)        │
│                                                  │
│  «Tippek száma: 3»                               │
│                                                  │
└──────────────────────────────────────────────────┘
```
<!-- pdf-svg-end -->

**Vezérlők:**

| Példanév | Típus | Beállítás |
|---|---|---|
| `FrmGuessNumber` | Form | Text: `Számkitaláló` |
| `pnlNumbers` | Panel | ezen van a 20 számgomb |
| (nem kell név) | Button | 20 gomb a `pnlNumbers`-en, Text: `1` … `20`; egyforma méret (Layout eszköztár, 1.5) |
| `lblGuessCount` | Label | Text: `Tippek száma: 0` |

A 20 számgombot **nem kell elnevezni**: a kód sosem hivatkozik rájuk egyenként, csak a Panelen keresztül (lásd 2.0, 3. szabály). Így a `button17`-féle automatikus nevek itt nem hibák.

> **Új elem: Panel, feliratkozás ciklusban, a gomb felirata mint adat**
>
> - A 20 gombot egy **Panel**re (tároló vezérlő) rakod. A Panel `Controls` gyűjteménye a rajta lévő vezérlőket tartalmazza, így egy `foreach` ciklussal mind a 20-at feliratkoztathatod **egy** eseménykezelőre (mint a Színezőben, 1.3, csak nem 20 sorban):
>
> ```csharp
> foreach (Control control in pnlNumbers.Controls)   // a konstruktorban
> {
>     control.Click += NumberButton_Click;
> }
> ```
>
> - A tipp maga a gomb felirata:
>
> ```csharp
> private void NumberButton_Click(object? sender, EventArgs e)
> {
>     if (sender is not Button clickedButton)
>     {
>         return;                                       // ha nem gomb küldte, nincs teendő
>     }
>
>     int guess = int.Parse(clickedButton.Text);        // a felirat itt biztosan szám
>     clickedButton.Enabled = false;                    // erre nem lehet többet tippelni
>     // … összehasonlítás a gondolt számmal …
> }
> ```
>
> A gondolt szám és a tippek száma **mező** (lásd 2.7).

**Működés:**

1. Induláskor a gép kisorsol egy számot 1 és 20 között (a konstruktorban, mezőbe).
2. Tippnél: a megnyomott gomb letiltódik, a tippek száma nő, és üzenetablak jelenik meg: `Kicsi!`, `Nagy!`, vagy `Eltaláltad, 4. tippre!`
3. Ha eltalálta, a többi gomb is tiltódjon le, hogy a játék véget érjen: a `pnlNumbers.Enabled = false` a Panel összes gombját letiltja.

**Ellenőrizd:**

A gondolt szám véletlen, ezért teszteléskor írd ki átmenetileg a címsorba (`this.Text = $"Számkitaláló ({secret})";`), aztán vedd ki.

| Gondolt szám | Tippek | Elvárt |
|---|---|---|
| 13 | 10 | `Kicsi!`, a 10-es gomb szürke |
| 13 | 10, 15 | `Kicsi!`, `Nagy!`, a tippek száma 2 |
| 13 | 10, 15, 13 | `Eltaláltad, 3. tippre!`, minden gomb tiltva |
| bármi | egy már megnyomott gomb | nem kattintható |

**Továbbfejlesztési lehetőségek:**

- *Új játék* gomb: új szám, nulla tipp, a Panel és minden számgomb újra aktív (`foreach` a `pnlNumbers.Controls`-on, `control.Enabled = true`).
- A kicsi tippek gombja legyen kék, a nagyoké piros, így a játékos látja, merre keressen.

---

# 03 – Választás: CheckBox, RadioButton, GroupBox, ComboBox

| | |
|---|---|
| **Témakör** | választási lehetőségek a felületen: jelölőnégyzet (CheckBox), választógomb (RadioButton), csoportdoboz (GroupBox), legördülő lista (ComboBox) |
| **Előfeltétel** | CLI-ben: többirányú elágazás (`if`–`else if`) [C# 2.1](https://github.com/JuhaszZoltan/CSharpConsole2026/releases/latest) · [Learn](https://learn.microsoft.com/dotnet/csharp/fundamentals/statements/selection); elöltesztelő ciklus (`while`) [C# 2.4](https://github.com/JuhaszZoltan/CSharpConsole2026/releases/latest) · [Learn](https://learn.microsoft.com/dotnet/csharp/fundamentals/statements/iteration); véletlenszám (`Random`) [C# 2.5](https://github.com/JuhaszZoltan/CSharpConsole2026/releases/latest) · [Learn](https://learn.microsoft.com/dotnet/fundamentals/runtime-libraries/system-random); kerekítés (`Math.Round`) [C# 1.5](https://github.com/JuhaszZoltan/CSharpConsole2026/releases/latest) · [Learn](https://learn.microsoft.com/dotnet/api/system.math.round) |
| **Becsült idő** | kb. 6 tanóra |

> A „Vezérlők” táblázatokban lévő nevek **példák**: az előtag kötelező (2.0), a név többi részét te választod. A szöveg ezekkel a példanevekkel hivatkozik a vezérlőkre.

Ebben a fejezetben a felhasználó nem gépel, hanem **választ**: bepipál, kiválaszt egy lehetőséget, vagy választ egy listából. Kétféle választás van:

- **több is választható** (pl. „cukor” és „tej” is kell): erre a **CheckBox** való;
- **csak egy választható** (pl. a kávé, a kakaó és a tea közül egy): erre a **RadioButton** vagy a **ComboBox** való.

---

## 3.1 Feltételek elfogadása

**Cél:** egy regisztrációs ablak, ahol a *Regisztrálok* gomb csak akkor nyomható meg, ha a felhasználó bepipálta, hogy elfogadja a házirendet.

**UI-vázlat:**

<!-- pdf-svg-begin: img/wf_terms.svg -->
```text
┌─ Regisztráció ────────────────────────────────────────────┐
│                                                           │
│ Név:  [név                            ]                   │
│                                                           │
│ [ ] Elolvastam és elfogadom a házirendet.                 │
│                                                           │
│              (Regisztrálok)    ← induláskor tiltva        │
│                                                           │
└───────────────────────────────────────────────────────────┘
```
<!-- pdf-svg-end -->

**Vezérlők:**

| Példanév | Típus | Beállítás |
|---|---|---|
| `FrmTerms` | Form | Text: `Regisztráció` |
| `txtName` | TextBox | |
| `chkAccept` | CheckBox | Text: `Elolvastam és elfogadom a házirendet.` |
| `btnRegister` | Button | Text: `Regisztrálok`, **Enabled: `False`** |

> **Új elem: CheckBox és az `Enabled` tulajdonság**
>
> - A **CheckBox** egy kis négyzet felirattal, amit be lehet pipálni. Hogy be van-e pipálva, azt a `Checked` tulajdonság (property) mondja meg: `true` vagy `false`.
> - Amikor a pipa megváltozik, a CheckBox `CheckedChanged` eseménye (event) fut le.
> - Minden vezérlőnek van `Enabled` tulajdonsága. Ha `false`, a vezérlő szürke, és nem lehet használni.
>
> ```csharp
> chkAccept.CheckedChanged += ChkAccept_CheckedChanged;   // a konstruktorban
>
> private void ChkAccept_CheckedChanged(object? sender, EventArgs e)
> {
>     btnRegister.Enabled = chkAccept.Checked;   // pipa van → gomb aktív
> }
> ```

**Működés:**

1. Induláskor a *Regisztrálok* gomb le van tiltva (ezt a Properties ablakban állítsd be).
2. Ha a felhasználó bepipálja a `chkAccept`-et, a gomb használható lesz. Ha kiveszi a pipát, a gomb újra letiltódik.
3. A gombra kattintva:
   - ha a név üres, jelenjen meg hibaüzenet (MessageBox), és a kurzor kerüljön a névmezőbe;
   - különben jelenjen meg: `Sikeres regisztráció, <név>!`

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Elindítod a programot | a gomb szürke, nem kattintható |
| Bepipálod a négyzetet | a gomb aktív lesz |
| Kiveszed a pipát | a gomb újra szürke |
| Pipa van, a név üres, kattintasz | hibaüzenet, a kurzor a névmezőben |
| Név: `Kiss Anna`, pipa van, kattintasz | `Sikeres regisztráció, Kiss Anna!` |

**Továbbfejlesztési lehetőségek:** a gomb csak akkor legyen aktív, ha be van pipálva a négyzet **és** a név sem üres. (Tipp: a `txtName.TextChanged` és a `chkAccept.CheckedChanged` hívja ugyanazt a metódust, és az döntse el, mi legyen a gombbal.) Így a hibaüzenetre sincs szükség.

---

## 3.2 Betűstílusok

**Cél:** egy mondat, aminek a stílusát (félkövér, dőlt, aláhúzott) három jelölőnégyzettel lehet kapcsolgatni. Bármelyik kombináció működjön, akár mindhárom egyszerre.

**UI-vázlat:**

<!-- pdf-svg-begin: img/wf_fonts.svg -->
```text
┌─ Betűstílusok ────────────────────────────────────────────┐
│                                                           │
│   «A szó elszáll, az írás megmarad.»                      │
│                                                           │
│   [ ] Félkövér                                            │
│   [ ] Dőlt                                                │
│   [ ] Aláhúzott                                           │
│                                                           │
└───────────────────────────────────────────────────────────┘
```
<!-- pdf-svg-end -->

**Vezérlők:**

| Példanév | Típus | Beállítás |
|---|---|---|
| `FrmFontStyles` | Form | Text: `Betűstílusok` |
| `lblSample` | Label | Text: `A szó elszáll, az írás megmarad.`, Font: 16-os méret, AutoSize: `False`, TextAlign: `MiddleCenter` |
| `chkBold` | CheckBox | Text: `Félkövér` |
| `chkItalic` | CheckBox | Text: `Dőlt` |
| `chkUnderline` | CheckBox | Text: `Aláhúzott` |

> **Új elem: betűstílusok összerakása**
>
> A Label betűtípusát a `Font` tulajdonság írja le. A stílus (`FontStyle`) több dolgot is tartalmazhat egyszerre. Ezeket a `|` jellel „tesszük össze”: `FontStyle.Bold | FontStyle.Italic` jelentése: félkövér **és** dőlt.
>
> A módszer: normál stílusból indulunk, és hozzáadjuk, ami be van pipálva.
>
> ```csharp
> FontStyle style = FontStyle.Regular;               // normál, semmi extra
> if (chkBold.Checked)
> {
>     style = style | FontStyle.Bold;                // + félkövér
> }
> // … ugyanígy a többi …
> lblSample.Font = new Font(lblSample.Font, style);  // betűtípus és méret marad, a stílus új
> ```

**Működés:**

1. Bármelyik jelölőnégyzet változik, a mondat stílusa azonnal frissül (nincs gomb).
2. Mindhárom CheckBox **ugyanazt az eseménykezelőt** használja (ezt a Színező feladatban már csináltad), neve legyen `FontStyle_CheckedChanged`.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Bepipálod: Félkövér | a mondat félkövér |
| Bepipálod: Dőlt is | félkövér **és** dőlt |
| Kiveszed: Félkövér | már csak dőlt |
| Mindhármat bepipálod | félkövér, dőlt és aláhúzott |
| Mindhármat kiveszed | normál szöveg |

**Továbbfejlesztési lehetőségek:**

- Legyen egy negyedik CheckBox is: *Áthúzott* (`FontStyle.Strikeout`).
- Egy NumericUpDown-nal (10–40) lehessen a betűméretet is állítani. Tipp: `new Font(lblSample.Font.FontFamily, (float)nudSize.Value, style)`.

---

## 3.3 Áfás számla

**Cél:** a felhasználó megadja a nettó árat, kiválasztja az áfakulcsot, a program pedig kiszámolja az áfát és a bruttó árat.

**UI-vázlat:**

<!-- pdf-svg-begin: img/wf_vat.svg -->
```text
┌─ Áfás számla ─────────────────────────────────────────────┐
│                                                           │
│   ┌ Áfakulcs ────────────────────────────────┐            │
│   │ (•) 27%   ( ) 18%   ( ) 5%   ( ) 0%      │            │
│   └──────────────────────────────────────────┘            │
│                                                           │
│   Nettó ár:    [nettó ár        ] Ft                      │
│   Áfa érték:   [áfa érték       ] Ft   (csak olvasható)   │
│   Bruttó ár:   [bruttó ár       ] Ft   (csak olvasható)   │
│                                                           │
│                (Számol)                                   │
│                                                           │
└───────────────────────────────────────────────────────────┘
```
<!-- pdf-svg-end -->

**Vezérlők:**

| Példanév | Típus | Beállítás |
|---|---|---|
| `FrmInvoice` | Form | Text: `Áfás számla` |
| `grpVatRate` | GroupBox | Text: `Áfakulcs` |
| `rdbVat27`, `rdbVat18`, `rdbVat5`, `rdbVat0` | RadioButton | a `grpVatRate`-en **belül**; Text: `27%`, `18%`, `5%`, `0%`; a `rdbVat27` Checked: `True` |
| `txtNet` | TextBox | |
| `txtVat`, `txtGross` | TextBox | ReadOnly: `True` |
| `btnCalculate` | Button | Text: `Számol` |

Fontos: a RadioButtonokat a GroupBoxra húzd rá, ne mellé! Ha jól csináltad, a GroupBox mozgatásakor velük együtt mozognak.

> **Új elem: RadioButton és GroupBox**
>
> - A **RadioButton** (választógomb) olyan, mint a CheckBox, de **egy csoportban egyszerre csak egy lehet kiválasztva**. Ha kiválasztasz egyet, a többiből automatikusan eltűnik a pötty. Hogy melyik van kiválasztva, azt itt is a `Checked` mondja meg.
> - Egy csoportot a **GroupBox** (keretes doboz címmel) jelöl ki: az egy GroupBoxban lévő RadioButtonok tartoznak össze.
> - Hogy melyik van kiválasztva, azt `if`–`else if` lánccal döntjük el:
>
> ```csharp
> double rate;
> if (rdbVat27.Checked)
> {
>     rate = 0.27;
> }
> else if (rdbVat18.Checked)
> {
>     rate = 0.18;
> }
> // …
> ```
>
> Apró új tulajdonság: a TextBox `ReadOnly = True` beállítással csak olvasható lesz. Ide a program ír, a felhasználó nem.

**Működés:**

1. A *Számol* gombra:
   - ha a nettó ár üres, figyelmeztessen a program MessageBoxban;
   - ha nem nemnegatív egész szám, hibaüzenet;
   - különben: `áfa = nettó × áfakulcs` (egészre kerekítve), `bruttó = nettó + áfa`, és ezek kerüljenek a két csak olvasható mezőbe.

   A kerekítésnél add meg, hogy a fél fölfelé kerekedjen: `Math.Round(net * rate, MidpointRounding.AwayFromZero)`. E nélkül a `Math.Round` a pontosan félre végződő számot a **páros** szomszédjára kerekíti: a 0,5-ből 0, a 2,5-ből 2 lesz.
2. Ha a felhasználó **másik áfakulcsot választ**, vagy **átírja a nettó árat**, a két eredménymező ürüljön ki (mert már nem igaz, ami benne van). Ehhez az összes RadioButton `CheckedChanged` eseménye és a `txtNet` `TextChanged` eseménye ugyanazt a kezelőt hívja: `Input_Changed`.

**Ellenőrizd:**

| Nettó ár | Áfakulcs | Áfa érték | Bruttó ár |
|---|---|---|---|
| `10000` | 27% | 2700 | 12700 |
| `10000` | 18% | 1800 | 11800 |
| `10000` | 5% | 500 | 10500 |
| `10000` | 0% | 0 | 10000 |
| `333` | 27% | 90 | 423 |
| `10` | 5% | 1 | 11 |
| *(üres)* | bármelyik | figyelmeztetés | |
| `abc` vagy `-5` | bármelyik | hibaüzenet | |

Számolás után válts áfakulcsot: a két eredménymező ürüljön ki.

**Továbbfejlesztési lehetőségek:** legyen *Számol* gomb nélküli változat: minden változáskor (`Input_Changed`) azonnal számoljon, és ha a nettó ár hibás, egyszerűen maradjanak üresen az eredménymezők (ilyenkor ne jelenjen meg MessageBox, mert gépelés közben idegesítő lenne).

---

## 3.4 Sportolás

**Cél:** a program kiszámolja, mennyi energiát égetünk el egy edzéssel a terep, a sportág és az időtartam alapján.

**UI-vázlat:**

<!-- pdf-svg-begin: img/wf_sport.svg -->
```text
┌─ Sportolás ───────────────────────────────────────────────┐
│                                                           │
│ ┌ Terep ─────────────────┐  ┌ Sportág ───────────────┐    │
│ │ (•) sík                │  │ (•) gyaloglás          │    │
│ │ ( ) emelkedő           │  │ ( ) biciklizés         │    │
│ │                        │  │ ( ) kocogás            │    │
│ └────────────────────────┘  └────────────────────────┘    │
│                                                           │
│ Időtartam: [időtartam ▲▼] perc                            │
│                                                           │
│            (Számol)                                       │
│                                                           │
│ Elégetett energia: «eredmény»                             │
│                                                           │
└───────────────────────────────────────────────────────────┘
```
<!-- pdf-svg-end -->

**Vezérlők:**

| Példanév | Típus | Beállítás |
|---|---|---|
| `FrmSport` | Form | Text: `Sportolás` |
| `grpTerrain` | GroupBox | Text: `Terep` |
| `rdbFlat`, `rdbUphill` | RadioButton | a `grpTerrain`-ben; `rdbFlat` Checked: `True` |
| `grpSport` | GroupBox | Text: `Sportág` |
| `rdbWalking`, `rdbCycling`, `rdbJogging` | RadioButton | a `grpSport`-ban; `rdbWalking` Checked: `True` |
| `nudMinutes` | NumericUpDown | Minimum: `1`, Maximum: `600`, Value: `30` |
| `btnCalculate` | Button | Text: `Számol` |
| `lblEnergy` | Label | Text: üres |

> **Új elem: két független RadioButton-csoport, alapértelmezett választás**
>
> - Ha két GroupBoxban vannak RadioButtonok, a két csoport **egymástól független**: mindkettőben lehet egy-egy kiválasztva. (Ha GroupBox nélkül tennéd őket a Formra, mind az öt egy csoport lenne, és csak egyet választhatnál!)
> - Az alapértelmezett választást a designerben állítod be: a kezdetben kiválasztott RadioButton `Checked` tulajdonsága legyen `True`.

**Működés:** a *Számol* gombra a program:

1. a sportág alapján meghatározza a **sportágtényezőt**: gyaloglás 20, biciklizés 24, kocogás 33;
2. a terep alapján kiszámolja az energiát:
   - sík terepen: `energia = idő × (1,5 + sportágtényező) × 1,2`
   - emelkedőn: `energia = idő × (2 + sportágtényező) × 1,7`
3. kiírja az eredményt egy tizedesjegyre, mértékegységgel: pl. `774,0 kJ`.

(A képlet kitalált, a valóságban ennél bonyolultabb.)

Tipp: a `NumericUpDown.Value` típusa `decimal`, számoláshoz alakítsd át: `double minutes = (double)nudMinutes.Value;`

**Ellenőrizd:**

| Terep | Sportág | Idő (perc) | Energia |
|---|---|---|---|
| sík | gyaloglás | 30 | 774,0 kJ |
| emelkedő | kocogás | 30 | 1785,0 kJ |
| sík | biciklizés | 45 | 1377,0 kJ |
| emelkedő | gyaloglás | 60 | 2244,0 kJ |

Próbáld ki azt is, hogy a terep váltása nem veszi ki a pöttyöt a sportágból.

**Továbbfejlesztési lehetőségek:** ne kelljen gomb: bármelyik RadioButton `CheckedChanged` vagy a `nudMinutes` `ValueChanged` eseménye azonnal számoljon újra. 1500 kJ fölött legyen zöld az eredmény.

---

## 3.5 Kávéautomata

**Cél:** egy italautomata, ahol egy italt és tetszőleges hozzávalókat lehet választani. Citromot csak teához lehet kérni.

| Ital | Ár |
|---|---|
| Kávé | 300 Ft |
| Kakaó | 350 Ft |
| Tea | 250 Ft |

| Hozzávaló | Ár |
|---|---|
| Cukor | 50 Ft |
| Tej | 50 Ft |
| Citrom (csak teához) | 50 Ft |

**UI-vázlat:**

<!-- pdf-svg-begin: img/wf_coffee.svg -->
```text
┌─ Kávéautomata ────────────────────────────────────────────┐
│                                                           │
│ ┌ Italok ──────────────┐  ┌ Hozzávalók ───────────────┐   │
│ │ (•) Kávé             │  │ [ ] Cukor                 │   │
│ │ ( ) Kakaó            │  │ [ ] Tej                   │   │
│ │ ( ) Tea              │  │ [ ] Citrom (csak teához)  │   │
│ └──────────────────────┘  └───────────────────────────┘   │
│                                                           │
│ Fizetendő: [összeg        ] Ft   (csak olvasható)         │
│                                                           │
│            (OK)                                           │
│                                                           │
└───────────────────────────────────────────────────────────┘
```
<!-- pdf-svg-end -->

**Vezérlők:**

| Példanév | Típus | Beállítás |
|---|---|---|
| `FrmCoffee` | Form | Text: `Kávéautomata` |
| `grpDrinks` | GroupBox | Text: `Italok` |
| `rdbCoffee`, `rdbCocoa`, `rdbTea` | RadioButton | a `grpDrinks`-ben; `rdbCoffee` Checked: `True` |
| `grpExtras` | GroupBox | Text: `Hozzávalók` |
| `chkSugar`, `chkMilk`, `chkLemon` | CheckBox | a `grpExtras`-ban; **`chkLemon` Enabled: `False`** (mert induláskor kávé van kiválasztva) |
| `txtTotal` | TextBox | ReadOnly: `True` |
| `btnOk` | Button | Text: `OK` |

> **Új elem: egymástól függő vezérlők**
>
> Itt a RadioButton és a CheckBox együtt dolgozik: az ital (RadioButton) dönti el, hogy a *Citrom* (CheckBox) egyáltalán választható-e. Ezt a teás RadioButton `CheckedChanged` eseményében intézzük:
>
> ```csharp
> chkLemon.Enabled = rdbTea.Checked;               // csak teánál aktív
> if (!rdbTea.Checked)
> {
>     chkLemon.Checked = false;                    // ha nem tea, a pipát is levesszük
> }
> ```
>
> Figyeld meg: az elágazás **kódból** veszi ki a pipát. A `Checked` tulajdonságot nemcsak olvasni, hanem írni is lehet.
>
> Az árakat érdemes konstansként (`const`) a Form osztály elejére írni. Így ha változik az ár, csak egy helyen kell átírni:
>
> ```csharp
> const int CoffeePrice = 300;
> ```

**Működés:**

1. Ha a tea van kiválasztva, a *Citrom* választható; különben szürke, és pipa sincs benne.
2. Az *OK* gombra a program kiszámolja a fizetendő összeget: az ital ára + 50 Ft minden bepipált hozzávalóért.
3. Ha bármelyik választás változik, a *Fizetendő* mező ürüljön ki.

**Ellenőrizd:**

| Választás | Fizetendő |
|---|---|
| Kávé | 300 |
| Kávé + Cukor + Tej | 400 |
| Tea + Citrom | 300 |
| Kakaó + Cukor + Tej | 450 |

És ez a sorrend: *Tea* → bepipálod a *Citromot* → átváltasz *Kakaóra*. Ekkor a *Citrom* szürke lesz, kikerül belőle a pipa, és az OK után 350 Ft jön ki (nem 400).

**Továbbfejlesztési lehetőségek:**

- Egy NumericUpDown-nal (1–5) lehessen több adagot kérni; a fizetendő összeg ennek megfelelően szorzódjon.
- Tejet és citromot ne lehessen egyszerre kérni. (Ha az egyiket bepipálják, a másik tiltódjon le.)

---

## 3.6 Lottósorsolás

**Cél:** egy legördülő listából kiválasztható, melyik lottót sorsoljuk, a program pedig kihúzza a számokat. Egy szám nem jöhet ki kétszer, és a számok növekvő sorrendben jelenjenek meg.

| Játék | Hány szám? | Honnan? |
|---|---|---|
| Ötöslottó | 5 | 1–90 |
| Hatoslottó | 6 | 1–45 |
| Skandináv lottó | 7 | 1–35 |

**UI-vázlat:**

<!-- pdf-svg-begin: img/wf_lottery.svg -->
```text
┌─ Lottósorsolás ───────────────────────────────────────────┐
│                                                           │
│   Játék: [játéktípus                  ▼]                  │
│                                                           │
│          (Sorsolás)    ← amíg nincs játék, tiltva         │
│                                                           │
│   ┌ kihúzott számok ┐                                     │
│   │ 05              │                                     │
│   │ 12              │                                     │
│   │ ...             │                                     │
│   └─────────────────┘                                     │
│                                                           │
└───────────────────────────────────────────────────────────┘
```
<!-- pdf-svg-end -->

**Vezérlők:**

| Példanév | Típus | Beállítás |
|---|---|---|
| `FrmLottery` | Form | Text: `Lottósorsolás` |
| `cmbGameType` | ComboBox | DropDownStyle: `DropDownList`; Items: `Ötöslottó (5 szám, 1–90)`, `Hatoslottó (6 szám, 1–45)`, `Skandináv lottó (7 szám, 1–35)` |
| `btnDraw` | Button | Text: `Sorsolás`, **Enabled: `False`** |
| `lstNumbers` | ListBox | **Sorted: `True`** |

> **Új elem: ComboBox**
>
> - A **ComboBox** legördülő lista: a felhasználó a lenyíló elemek közül választ egyet. Az elemeket a designerben, az `Items` tulajdonságnál veheted fel (soronként egy elem).
> - Ha `DropDownStyle = DropDownList`, a felhasználó nem gépelhet bele, csak választhat.
> - A `SelectedIndex` megmondja, hányadik elem van kiválasztva (**0-tól számolva**). Ha semmi nincs kiválasztva: `-1`.
> - Ha a választás megváltozik, a `SelectedIndexChanged` esemény fut le.
>
> **Új elem: ListBox rendezve és ismétlés nélkül**
>
> - A ListBox `Sorted = True` beállítással magától sorba rendezi az elemeit.
> - Az `Items.Contains(…)` megmondja, benne van-e már egy elem a listában:
>
> ```csharp
> if (!lstNumbers.Items.Contains(number))
> {
>     lstNumbers.Items.Add(number);
> }
> ```
>
> **Figyelj!** A `Sorted` **szövegként** rendez, ezért a `9` a `10` után kerülne (mert a `"9"` első karaktere nagyobb, mint az `"1"`). Megoldás: a számokat két számjegyre igazítva tedd a listába, így `"09"` < `"10"`:
>
> ```csharp
> string number = $"{Random.Shared.Next(1, max + 1):00}";   // pl. "07"
> ```

**Működés:**

1. Induláskor nincs kiválasztott játék, és a *Sorsolás* gomb le van tiltva.
2. Ha a felhasználó játékot választ (vagy másikat választ), a lista ürüljön ki, és a gomb legyen aktív.
3. A *Sorsolás* gombra:
   - a kiválasztott játék alapján döntsd el, hány számot és milyen tartományból kell húzni (`SelectedIndex` 0, 1 vagy 2);
   - ürítsd ki a listát;
   - **addig húzz** véletlen számot, amíg a listában nincs meg a kellő darabszám (`while` ciklus, feltétel: `lstNumbers.Items.Count < count`); egy számot csak akkor tegyél be, ha még nincs benne.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Elindítod | a gomb szürke |
| Ötöslottót választasz, sorsolsz | 5 különböző szám 1 és 90 között, növekvő sorrendben |
| Ugyanezt többször megnyomod | mindig pontosan 5 szám, sosem 6 vagy 4 |
| Skandináv lottóra váltasz | a lista kiürül |
| Skandinávot sorsolsz sokszor egymás után | 7 különböző szám, egyik sem nagyobb 35-nél |
| Figyeld a sorrendet | a `09` (ha kijön) a `10` előtt van |

**Továbbfejlesztési lehetőségek:**

- Egy Label mutassa a kihúzott számok összegét. (Tipp: a ListBox elemei szövegek, összeadás előtt `int.Parse` kell.)
- Számold, hányadik sorsolás volt, mióta fut a program (mező a Form osztályban), és írd ki a címsorba.

---

## 3.7 Valutaváltó

**Cél:** a program kiszámolja, mennyibe kerül valutát venni, vagy mennyit kapunk, ha eladjuk. Választani lehet az irányt (vétel/eladás) és a valutát; a feliratok az iránynak megfelelően változnak.

Az árfolyamok (kitalált adatok, forint / 1 egység):

| Valuta | Vétel (te veszel valutát) | Eladás (te adsz el valutát) |
|---|---|---|
| EUR | 402,50 | 388,20 |
| USD | 371,80 | 358,40 |
| GBP | 468,90 | 452,10 |
| CHF | 428,30 | 412,60 |

**UI-vázlat:**

<!-- pdf-svg-begin: img/wf_exchange.svg -->
```text
┌─ Valutaváltó ─────────────────────────────────────────────┐
│                                                           │
│ ┌ Irány ───────────────────────────────────────┐          │
│ │ (•) Vétel              ( ) Eladás            │          │
│ └──────────────────────────────────────────────┘          │
│                                                           │
│           Valuta:  [valuta     ▼]                         │
│         Árfolyam:  [árfolyam    ] Ft   (csak olvasható)   │
│ «összeg felirat»:  [összeg      ] «valutakód»             │
│ «eredm. felirat»:  [eredmény    ] Ft   (csak olvasható)   │
│                                                           │
│                    (OK)                                   │
│                                                           │
└───────────────────────────────────────────────────────────┘
```
<!-- pdf-svg-end -->

**Vezérlők:**

| Példanév | Típus | Beállítás |
|---|---|---|
| `FrmExchange` | Form | Text: `Valutaváltó` |
| `grpDirection` | GroupBox | Text: `Irány` |
| `rdbBuy`, `rdbSell` | RadioButton | Text: `Vétel`, `Eladás`; `rdbBuy` Checked: `True` |
| `cmbCurrency` | ComboBox | DropDownStyle: `DropDownList`; Items: `EUR`, `USD`, `GBP`, `CHF` |
| `txtRate` | TextBox | ReadOnly: `True` |
| `lblAmountCaption` | Label | Text: `Vásárolt összeg:` |
| `txtAmount` | TextBox | |
| `lblCurrencyCode` | Label | Text: üres |
| `lblResultCaption` | Label | Text: `Fizetendő:` |
| `txtResult` | TextBox | ReadOnly: `True` |
| `btnOk` | Button | Text: `OK` |

> **Új elem: `switch` kifejezés (switch expression) a ComboBox kiválasztására, feliratok kódból**
>
> Ha a ComboBox minden eleméhez más érték tartozik, a `switch` kifejezés rövidebb és olvashatóbb, mint egy hosszú `if`-lánc. Úgy olvasd: „ha az index 0, akkor 402.50; ha 1, akkor 371.80; …”. Az `_` (alulvonás) jelentése: „minden más esetben”.
>
> ```csharp
> double buyRate = cmbCurrency.SelectedIndex switch
> {
>     0 => 402.50,   // EUR
>     1 => 371.80,   // USD
>     2 => 468.90,   // GBP
>     _ => 428.30,   // CHF
> };
> ```
>
> Az eladási árfolyamhoz ugyanígy írj egy második `switch` kifejezést (`sellRate`). A végén pontosvessző kell, mert ez egyetlen utasítás: egy értékadás.
>
> A Labelek szövegét nemcsak a designerben, hanem **kódból** is lehet változtatni, így ugyanaz az ablak kétféle helyzetben is értelmes feliratokat mutat:
>
> ```csharp
> lblAmountCaption.Text = "Eladott összeg:";
> ```

**Működés:**

1. **Valuta kiválasztásakor:** az *Árfolyam* mezőben jelenjen meg a valuta vételi vagy eladási árfolyama (attól függően, melyik irány van kiválasztva), két tizedessel (`$"{rate:0.00}"`, különben `402,50` helyett `402,5` látszana), az összeg mező mellett pedig a valuta kódja (pl. `EUR`).
2. **Irányváltáskor:**
   - *Vétel* esetén a feliratok: `Vásárolt összeg:` és `Fizetendő:`
   - *Eladás* esetén: `Eladott összeg:` és `Kapott összeg:`
   - ha már van kiválasztott valuta, frissüljön az árfolyam is.
3. **Az OK gombra:** ha nincs kiválasztott valuta, vagy az összeg nem pozitív szám, figyelmeztessen a program. Különben: `eredmény = összeg × árfolyam`, egészre kerekítve (mint a 3.3-ban), forintban.
4. Ha az irány, a valuta vagy az összeg változik, az eredménymező ürüljön ki.

Tipp: az árfolyamot több helyen is használod (kiírás, számolás). Írj rá egy saját metódust, pl. `double GetRate()`, ami a kiválasztott valuta és irány alapján visszaadja az árfolyamot.

**Ellenőrizd:**

| Irány | Valuta | Összeg | Árfolyam | Eredmény |
|---|---|---|---|---|
| Vétel | EUR | 100 | 402,50 | 40250 Ft |
| Vétel | EUR | 1 | 402,50 | 403 Ft |
| Eladás | USD | 50 | 358,40 | 17920 Ft |
| Vétel | GBP | 20 | 468,90 | 9378 Ft |
| Eladás | CHF | 75 | 412,60 | 30945 Ft |

És még:

- valuta nélkül OK → figyelmeztetés;
- összeg `abc`, `0` vagy `-10` → figyelmeztetés;
- EUR, Vétel, kiszámolod, majd átváltasz *Eladásra* → a feliratok átváltanak, az árfolyam 388,20 lesz, az eredmény kiürül.

**Továbbfejlesztési lehetőségek:** legyen egy harmadik irány is, *Forintból*: forintot írsz be, és a program megmondja, hány egység valutát kapsz érte (a vételi árfolyammal osztva, két tizedesjegyre).

---

# 04 – Adat fájlból: Load, FormClosing, class, List

| | |
|---|---|
| **Témakör** | adatok fájlból és fájlba: a Form `Load` és `FormClosing` eseménye; vezérlők feltöltése listából; az adat osztályban (class) tárolva; kitekintés: a programmal szállított és a felhasználói adatfájl |
| **Előfeltétel** | CLI-ben: szövegfájl olvasása és írása (`StreamReader`, `StreamWriter`, `using`) [C# 9.1, 9.6](https://github.com/JuhaszZoltan/CSharpConsole2026/releases/latest) · [Learn](https://learn.microsoft.com/troubleshoot/developer/visualstudio/csharp/language-compilers/read-write-text-file); sor feldarabolása (`Split`) [C# 9.3](https://github.com/JuhaszZoltan/CSharpConsole2026/releases/latest) · [Learn](https://learn.microsoft.com/dotnet/csharp/how-to/parse-strings-using-split); osztály (`class`, konstruktor, tulajdonságok) [C# 8.1–8.3](https://github.com/JuhaszZoltan/CSharpConsole2026/releases/latest) · [Learn](https://learn.microsoft.com/dotnet/csharp/fundamentals/types/classes); lista (`List<T>`) [C# 3.2, 8.5](https://github.com/JuhaszZoltan/CSharpConsole2026/releases/latest) · [Learn](https://learn.microsoft.com/dotnet/csharp/tour-of-csharp/tutorials/list-collection); bejárás (`foreach`) [C# 3.1](https://github.com/JuhaszZoltan/CSharpConsole2026/releases/latest) · [Learn](https://learn.microsoft.com/dotnet/csharp/fundamentals/statements/iteration); logikai típus (`bool`) [C# 2.2](https://github.com/JuhaszZoltan/CSharpConsole2026/releases/latest) · [Learn](https://learn.microsoft.com/dotnet/csharp/language-reference/builtin-types/bool) |
| **Becsült idő** | kb. 8 tanóra, a kitekintés (4.5, 4.6) további 2 |

Eddig a programjaid mindent elfelejtettek, amikor bezártad őket. Ebben a fejezetben az adatok **fájlból** jönnek, és fájlba mentődnek. A fájlkezelés ugyanaz, mint a konzolban; az új az, hogy **mikor** olvasunk és írunk: amikor az ablak megnyílik, és amikor bezárul.

### Hova kerüljön az adatfájl?

Hozz létre a projektben egy `data` nevű mappát (jobb klikk a projekten a **Solution Explorer**ben → *Add → New Folder*), és másolj bele mindent, amit a feladat használ: az adatfájlokat **és a feladat leírását is**.

A fájl útvonalát **egy helyen**, a Form osztály elején add meg, a projekt mappájához viszonyítva (relatívan):

```csharp
private const string FileName = "..\\..\\..\\data\\students.txt";
```

- **Miért `..\..\..\`?** A program futtatáskor a `bin\Debug\net10.0-windows` mappában indul, és a relatív utat innen számolja. Három szintet kell feljebb lépni (`net10.0-windows` → `Debug` → `bin`), hogy a projekt mappájába jussunk; onnan jön a `data` mappa. (A stringben a `\` jelet duplázni kell: `\\`.)
- **Miért nem a `bin` mappába tesszük a fájlt?** A Visual Studio `.gitignore` sablonja a `bin` és az `obj` mappát kihagyja a repóból, mert ezek fordításkor újra előállnak. Ami csak ott van, az nem kerül fel a repóba: otthon klónozod a repót, és a program nem találja a fájlt. A `data` mappa viszont a projekt mappájában van, ezért commitnál a forráskóddal együtt bekerül a repóba.
- **Amit a program ment, az is ide kerül.** Ha a programod fájlt ír ugyanígy, `..\..\..\data\…` úttal, a fájl a `data` mappában jelenik meg: rögtön megnézheted, és a következő commitban benne lesz.

Figyelj: ez az út akkor helyes, ha a programot a Visual Studióból indítod (Debug és Release módban is), vagy a `bin\…` mappában lévő `.exe`-re kattintasz. Más módon indítva (például `dotnet run` a projekt mappájából) a relatív út máshová mutat.

---

## 4.1 Osztálynévsor

**Cél:** egy névsor, amit a program induláskor betölt egy fájlból, bezáráskor pedig visszament. Így amit hozzáadsz vagy törölsz, az a következő indításkor is megvan.

**UI-vázlat:**

<!-- pdf-svg-begin: img/wf_classlist.svg -->
```text
┌─ Osztálynévsor ──────────────────────────────────┐
│                                                  │
│  [új tanuló neve           ]   (Hozzáad)         │
│                                                  │
│  ┌──────────────────────────┐  (Kijelölt törlése)│
│  │ Balogh Réka              │                    │
│  │ Fekete Márton            │                    │
│  │ ...                      │                    │
│  └──────────────────────────┘                    │
│  «8 tanuló»                                      │
│                                                  │
└──────────────────────────────────────────────────┘
```
<!-- pdf-svg-end -->

**Vezérlők:**

| Példanév | Típus | Beállítás |
|---|---|---|
| `FrmClassList` | Form | Text: `Osztálynévsor`; AcceptButton: `btnAdd` |
| `txtName` | TextBox | PlaceholderText: `új tanuló neve` |
| `btnAdd` | Button | Text: `Hozzáad` |
| `lstStudents` | ListBox | **Sorted: `True`** |
| `btnRemoveSelected` | Button | Text: `Kijelölt törlése` |
| `lblCount` | Label | |

**Adatfájl:** [`students.txt`](data/students.txt) (UTF-8, soronként egy név, fejléc nélkül). Másold a projekt `data` mappájába a fenti módon.

> **Új elem: a Form `Load` és `FormClosing` eseménye**
>
> - A **`Load`** esemény közvetlenül az ablak első megjelenése előtt fut le: ide kerül a betöltés.
> - A **`FormClosing`** esemény az ablak bezárása **előtt** fut le, bármivel zárják be (X gomb, Alt+F4, `Close()`): ide kerül a mentés.
> - Mindkettő a Form saját eseménye, ugyanúgy iratkozol fel rájuk a konstruktorban:
>
> ```csharp
> this.Load += FrmClassList_Load;
> this.FormClosing += FrmClassList_FormClosing;
>
> private void FrmClassList_Load(object? sender, EventArgs e)
> {
>     if (!File.Exists(FileName))
>     {
>         return;                                  // ha nincs fájl, üres listával indul
>     }
>     using StreamReader reader = new(FileName);
>     while (!reader.EndOfStream)
>     {
>         lstStudents.Items.Add(reader.ReadLine()!);
>     }
> }
> ```
>
> A fájl útvonalát egy **konstansban** tárold a Form osztályban, hogy egy helyen legyen: `private const string FileName = "..\\..\\..\\data\\students.txt";`

**Működés:**

1. Induláskor (`Load`) a névsor betöltődik a fájlból. Ha a fájl nem létezik, a lista üres marad, és nincs hibaüzenet.
2. *Hozzáad* és *Kijelölt törlése*: mint a Bevásárlólistában (2.5). Üres nevet ne vegyen fel.
3. A `lblCount` mutassa, hány tanuló van a listában.
4. Bezáráskor (`FormClosing`) a lista összes eleme visszaíródik a fájlba, soronként egy (a régi tartalom helyére).

Ha induláskor üres a lista, bezáráskor pedig `DirectoryNotFoundException` hibát kapsz, a program nem találja a `data` mappát: nézd meg, hogy a projekt mappájában van-e, és hogy jó-e a `FileName` értéke.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Elindítod | 8 név ABC-sorrendben, `8 tanuló` |
| Felveszed: `Antal Zoltán`, majd bezárod és újraindítod | a név megmaradt, a lista elején van |
| Megnyitod a `data\students.txt` fájlt | benne van az `Antal Zoltán` |
| Törlöd a `Fekete Márton`-t, újraindítod | már nincs a listában |
| Az X gombbal zárod be (nem gombbal) | a mentés így is megtörténik |
| A `data` mappában átnevezed a `students.txt`-t `students_old.txt`-re, és elindítod | üres lista, nincs hibaüzenet (bezáráskor új, üres `students.txt` jön létre: töröld, és nevezd vissza a régit) |

**Továbbfejlesztési lehetőségek:**

- Bezáráskor kérdezzen rá: `Mented a változásokat?` Igen: ment és bezár; Nem: nem ment, de bezár; Mégse: az ablak nyitva marad. (A `FormClosing` paramétere `FormClosingEventArgs`: az `e.Cancel = true;` megakadályozza a bezárást. Az üzenetablak gombjai: `MessageBoxButtons.YesNoCancel`.)
- Csak akkor kérdezzen, ha tényleg változott valami (egy `bool` mező jegyezze meg).

---

## 4.2 Valutaváltó fájlból

**Cél:** a 3.7 Valutaváltó továbbfejlesztése. A valuták és az árfolyamok most nem a designerben vannak, hanem egy fájlban, így új valutához vagy új árfolyamhoz nem kell a programot átírni.

**Adatfájl:** [`currencies.csv`](data/currencies.csv) (UTF-8, fejléccel, `,` elválasztóval). Oszlopok: `code` (kód), `name` (név), `buy` (vételi árfolyam), `sell` (eladási árfolyam), forintban.

```text
code,name,buy,sell
EUR,euró,402.50,388.20
USD,amerikai dollár,371.80,358.40
…
```

**UI-vázlat:** ugyanaz, mint a 3.7-ben, csak a valuta mellett egy Label a valuta teljes nevét is kiírja (például `svájci frank`).

**Vezérlők:** mint a 3.7-ben, plusz:

| Példanév | Típus | Beállítás |
|---|---|---|
| `cmbCurrency` | ComboBox | DropDownStyle: `DropDownList`; **Items: üres** (a program tölti fel) |
| `lblCurrencyName` | Label | Text: üres |

> **Új elem: ComboBox feltöltése listából, tizedes pont a fájlban**
>
> - A fájl minden sorából egy `Currency` objektum lesz, és ezek egy `List<Currency>` mezőbe kerülnek. A ComboBoxba ugyanabban a sorrendben a valuták kódja kerül, így **a ComboBox `SelectedIndex`-e egyben a lista indexe is**:
>
> ```csharp
> Currency selected = currencies[cmbCurrency.SelectedIndex];
> ```
>
> - A fájlban a tizedesjel **pont** (`402.50`), a magyar Windows viszont vesszőt vár. Ezért a számmá alakításnál meg kell mondani, hogy a pontos formátumot kérjük:
>
> ```csharp
> using System.Globalization;   // a fájl legelejére
>
> double buy = double.Parse(parts[2], CultureInfo.InvariantCulture);
> ```

**Működés:**

1. Írj egy `Currency` osztályt (külön fájlba: *Add → Class…*) a négy adattal, és egy konstruktort, ami egy fájlsorból (`string`) hozza létre az objektumot.
2. Induláskor (`Load`) olvasd be a fájlt (a fejlécsort hagyd ki), töltsd fel a listát és a ComboBoxot, és válaszd ki az első valutát (`SelectedIndex = 0`).
3. Minden más úgy működik, mint a 3.7-ben, csak az árfolyamot most a kiválasztott `Currency` objektumtól kérdezed, nem `switch`-csel.

**Ellenőrizd:** a 3.7 ellenőrző esetei ugyanazt az eredményt adják (kivéve a „valuta nélkül OK” esetet, mert itt mindig van kiválasztott valuta), plusz:

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Lenyitod a ComboBoxot | 6 valuta, a fájl sorrendjében |
| `CZK`-t választasz, Vétel, 1000 | árfolyam `16,20`, fizetendő `16200` Ft, a név: `cseh korona` |
| `PLN`, Eladás, 250 | árfolyam `90,10`, kapott összeg `22525` Ft |
| A fájlban átírod az EUR vételi árfolyamát `410.00`-ra, újraindítod | Vétel, EUR, 100: `41000` Ft |

**Továbbfejlesztési lehetőségek:**

- Ha a fájl nem létezik, a program hibaüzenet után záródjon be (`Close()`), mert fájl nélkül nem tud működni.
- A ComboBoxban a kód mellett a név is látsszon: `CHF – svájci frank`.

---

## 4.3 Fővárosok

**Cél:** fővároskvíz. A program a fájlból betöltött országok közül véletlenszerűen kérdez, a felhasználó beírja a fővárost, a program pedig megmondja, jó-e, és számolja a pontokat.

**UI-vázlat:**

<!-- pdf-svg-begin: img/wf_capitals.svg -->
```text
┌─ Fővárosok ──────────────────────────────────────┐
│                                                  │
│  «Mi Szlovákia fővárosa?»                        │
│                                                  │
│  [válasz                   ]   (Ellenőriz)       │
│                                                  │
│  «Helyes!»                     (Következő)       │
│                                                  │
│  «Pontszám: 3 / 4»                               │
│                                                  │
└──────────────────────────────────────────────────┘
```
<!-- pdf-svg-end -->

**Vezérlők:**

| Példanév | Típus | Beállítás |
|---|---|---|
| `FrmCapitals` | Form | Text: `Fővárosok`; AcceptButton: `btnCheck` |
| `lblQuestion` | Label | Font: nagyobb, félkövér |
| `txtAnswer` | TextBox | |
| `btnCheck` | Button | Text: `Ellenőriz` |
| `lblFeedback` | Label | Text: üres |
| `btnNext` | Button | Text: `Következő`, Enabled: `False` |
| `lblScore` | Label | Text: `Pontszám: 0 / 0` |

**Adatfájl:** [`capitals.csv`](data/capitals.csv) (UTF-8, fejléccel, `,` elválasztóval): `country,capital`, 25 európai ország.

> **Új elem: véletlen elem a listából, az aktuális kérdés mezőben**
>
> - Egy véletlen elem a listából: véletlen **index** 0 és `Count - 1` között.
> - Az éppen feltett kérdést egy **mezőben** tárold, hogy az *Ellenőriz* gomb is tudja, mire kell válaszolni:
>
> ```csharp
> private readonly List<Country> countries = [];   // üres lista; a Load tölti fel
> private Country? current;                        // a feltett kérdés (kezdetben nincs: null)
>
> private void AskNext()
> {
>     current = countries[Random.Shared.Next(countries.Count)];
>     lblQuestion.Text = $"Mi {current.Name} fővárosa?";
> }
> ```
>
> - A válasz összehasonlításánál ne számítson a kis- és nagybetű, és a véletlen szóköz sem:
>
> ```csharp
> if (current is null)
> {
>     return;   // még nincs feltett kérdés
> }
>
> bool correct = string.Equals(txtAnswer.Text.Trim(), current.Capital, StringComparison.CurrentCultureIgnoreCase);
> ```

**Működés:**

1. Írj egy `Country` osztályt (`Name`, `Capital`), induláskor töltsd be a fájlt egy `List<Country>`-ba, és tedd fel az első kérdést.
2. *Ellenőriz* (vagy Enter): ha a válasz üres, ne történjen semmi. Különben a `lblFeedback` írja ki zölddel: `Helyes!`, vagy pirossal: `Nem jó, a helyes válasz: Pozsony.` A pontszám frissül (jó válaszok / összes kérdés). Ezután az *Ellenőriz* tiltva, a *Következő* aktív, hogy ugyanarra a kérdésre ne lehessen kétszer pontot kapni.
3. *Következő*: új véletlen kérdés, a válaszmező és a visszajelzés kiürül, a kurzor a válaszmezőbe kerül, a gombok állapota visszacserélődik.

**Ellenőrizd:**

| Kérdés | Válasz | Elvárt visszajelzés |
|---|---|---|
| Szlovákia | `Pozsony` | `Helyes!` |
| Szlovákia | `pozsony ` (kisbetű, szóköz a végén) | `Helyes!` |
| Szlovákia | `Bratislava` | `Nem jó, a helyes válasz: Pozsony.` |
| Bosznia-Hercegovina | `Szarajevó` | `Helyes!` |
| (bármi) | üres | nem történik semmi, a pontszám nem változik |
| (bármi) | jó válasz, aztán még egyszer Enter | a pontszám csak egyszer nő |

**Továbbfejlesztési lehetőségek:**

- Ugyanaz az ország ne jöjjön újra, amíg van még fel nem tett kérdés (a feltett országot vedd ki egy másolat listából). Ha elfogyott, a program írja ki a végeredményt.
- Legyen „fordított” mód is (RadioButton): a fővárost kérdezi, és az országot kell beírni.

---

## 4.4 Nyelvtanfolyam

**Cél:** egy nyelviskola jelentkezőinek rögzítése. A jelentkezők egy listába kerülnek, a *Szétválogatás* gomb pedig nyelvenként külön fájlba írja őket.

**UI-vázlat:**

<!-- pdf-svg-begin: img/wf_courses.svg -->
```text
┌─ Nyelvtanfolyam ─────────────────────────────────────┐
│                                                      │
│  Név:            [név                     ]          │
│  Születési év:   [ 2008   ▲▼]                        │
│  Nyelv:          [nyelv        ▼]                    │
│  Szint:          [szint        ▼]                    │
│                                                      │
│                  (Jelentkezés)                       │
│                                                      │
│  ┌──────────────────────────────────────────┐        │
│  │ Kiss Anna (2008) – angol, kezdő          │        │
│  │ ...                                      │        │
│  └──────────────────────────────────────────┘        │
│                                                      │
│                  (Szétválogatás)                     │
│                                                      │
└──────────────────────────────────────────────────────┘
```
<!-- pdf-svg-end -->

**Vezérlők:**

| Példanév | Típus | Beállítás |
|---|---|---|
| `FrmLanguageCourse` | Form | Text: `Nyelvtanfolyam` |
| `txtName` | TextBox | |
| `nudBirthYear` | NumericUpDown | Minimum: `1940`, Maximum: `2015`, Value: `2008` |
| `cmbLanguage` | ComboBox | DropDownList; Items: `angol`, `német`, `francia` |
| `cmbLevel` | ComboBox | DropDownList; Items: `kezdő`, `középhaladó`, `haladó` |
| `btnApply` | Button | Text: `Jelentkezés` |
| `lstApplicants` | ListBox | |
| `btnSplit` | Button | Text: `Szétválogatás` |

> **Új elem: objektumok a ListBoxban, a `ToString` felülírása**
>
> - A ListBoxba nemcsak szöveget, hanem **objektumot** is tehetsz: `lstApplicants.Items.Add(applicant);`. A ListBox ilyenkor az objektum `ToString()` metódusának eredményét mutatja.
> - Alapból a `ToString()` csak az osztály nevét adja vissza (`LanguageCourseGUI.Applicant`), ezért írd felül (`override`):
>
> ```csharp
> public override string ToString() => $"{Name} ({BirthYear}) – {Language}, {Level}";
> ```
>
> - A jelentkezőket egy `List<Applicant>` mezőben is tárold: a fájlba írásnál ezt járod be.

**Működés:**

1. Írj egy `Applicant` osztályt (`Name`, `BirthYear`, `Language`, `Level`) a fenti `ToString()`-gel.
2. *Jelentkezés*: ha a név üres vagy vessző van benne (szétesne tőle a fájl sora), vagy nincs kiválasztva nyelv vagy szint, hibaüzenet. Különben az új jelentkező bekerül a listába (`List<Applicant>`) és a ListBoxba is, a névmező pedig kiürül.
3. *Szétválogatás*: a program három fájlt ír a `data` mappába: `english.txt`, `german.txt`, `french.txt`. Mindegyikbe csak az adott nyelvre jelentkezők kerülnek, soronként: `név,születési év,szint`. A végén üzenet: `A fájlok elkészültek (angol: 3, német: 1, francia: 0 fő).`
4. Az a nyelv is kapjon fájlt, amelyikre senki nem jelentkezett (üres fájl).

**Ellenőrizd:**

Vedd fel ezt a négy jelentkezőt, aztán *Szétválogatás*:

| Név | Év | Nyelv | Szint |
|---|---|---|---|
| Kiss Anna | 2008 | angol | kezdő |
| Molnár Dávid | 1990 | német | haladó |
| Szűcs Éva | 2001 | angol | középhaladó |
| Tóth Ödön | 1965 | angol | kezdő |

| Fájl | Elvárt tartalom |
|---|---|
| `english.txt` | 3 sor: `Kiss Anna,2008,kezdő`, `Szűcs Éva,2001,középhaladó`, `Tóth Ödön,1965,kezdő` |
| `german.txt` | 1 sor: `Molnár Dávid,1990,haladó` |
| `french.txt` | üres |
| üzenet | `A fájlok elkészültek (angol: 3, német: 1, francia: 0 fő).` |

Az ékezetes betűk (ű, ő) a fájlban is helyesen jelenjenek meg (a `StreamWriter` alapból UTF-8-at ír).

**Továbbfejlesztési lehetőségek:**

- A jelentkezők listája is mentődjön bezáráskor és töltődjön be induláskor (`applicants.csv`), mint a 4.1-ben.
- Egy kijelölt jelentkezőt lehessen törölni: a ListBoxból **és** a listából is ki kell venni. (Tipp: a `SelectedItem` maga az `Applicant` objektum.)

---

## 4.5 Kitekintés: adatfájlok úgy, ahogy az iparban

Ez a szakasz magyarázat, a hozzá tartozó feladat a 4.6 Teendőlista. A gyűjtemény többi feladata továbbra is a fejezet elején leírt `data` mappás módszert használja; ezt akkor vedd elő, ha a programodat másnak is oda szeretnéd adni.

Eddig az adatfájlokat a projekt `data` mappájába tetted, és a programból `..\..\..\data\…` úttal érted el. Ez órán jól működik, és a legfontosabb szabályt be is tartja: **ami a program futásához kell, az a repóban van**, így bárhol klónozod, minden megvan.

Egy valódi, felhasználóknak kiadott programnál viszont két gond van vele:

1. **A relatív út a munkakönyvtárhoz (working directory) képest számít, nem a program helyéhez.** Visual Studióból indítva a munkakönyvtár a `bin\Debug\net10.0-windows` mappa, ezért működik. Ha viszont a programot `dotnet run`-nal a projekt mappájából, egy parancsikonból (amelynek más az „Indítás helye”), vagy ütemezett feladatként indítják, a munkakönyvtár más, és a program nem találja a fájlt.
2. **A felhasználó gépén nincs projektmappa.** Telepítéskor csak a kimeneti mappa tartalma kerül át (általában a `C:\Program Files\…` alá), a `..\..\..\data` tehát sehová sem mutat. Ráadásul a `Program Files` mappába egy program rendszergazdai jog nélkül nem írhat, vagyis a mentés sem működne.

Az iparban ezért az adatot két csoportra osztják:

| | a programmal szállított adat | a felhasználó adata |
|---|---|---|
| **példa** | kezdő lista, alapbeállítás, szótár, súgó | amit a felhasználó felvesz, módosít, ment |
| **ki írja?** | csak a fejlesztő; a program csak olvassa | a program, futás közben |
| **hol van a repóban?** | a projekt `data` mappájában, mint eddig | sehol: minden felhasználónál más |
| **hol van futáskor?** | a kimeneti mappában, az `.exe` mellett | a felhasználói adatmappában |
| **hogyan éri el a kód?** | `AppContext.BaseDirectory` | `Environment.SpecialFolder.LocalApplicationData` |

A feladat leírása (és minden más dokumentáció) ilyenkor külön mappába, például `docs`-ba kerül: az is a repó része, de a programnak futás közben nincs rá szüksége, ezért nem másoljuk a kimenetbe.

---

## 4.6 Teendőlista

**Cél:** egy teendőlista, amely első indításkor a programmal szállított alaplistát mutatja, utána pedig mindig a felhasználó saját, elmentett listáját. A program a mentés helyét is kiírja, hogy meg tudd nézni.

**UI-vázlat:**

<!-- pdf-svg-begin: img/wf_todo.svg -->
```text
┌─ Teendők ───────────────────────────────────┐
│                                             │
│  [új teendő              ]   (Hozzáad)      │
│                                             │
│  ┌──────────────────────┐    (Kész)         │
│  │ tej, kenyér megvenni │                   │
│  │ matek házi: 23/4     │                   │
│  │ ...                  │                   │
│  └──────────────────────┘                   │
│  «3 teendő»                                 │
│  «Mentés helye: C:\Users\…\tasks.txt»       │
│                                             │
└─────────────────────────────────────────────┘
```
<!-- pdf-svg-end -->

**Vezérlők:**

| Példanév | Típus | Beállítás |
|---|---|---|
| `FrmTodo` | Form | Text: `Teendők`; AcceptButton: `btnAdd`; FormBorderStyle: `FixedSingle`; MaximizeBox: `False` |
| `txtNewTask` | TextBox | PlaceholderText: `új teendő` |
| `btnAdd` | Button | Text: `Hozzáad` |
| `lstTasks` | ListBox | |
| `btnDone` | Button | Text: `Kész` |
| `lblCount` | Label | |
| `lblStoragePath` | Label | AutoSize: `False`, két sor magas (a hosszú út elférjen) |

**Adatfájl:** [`default_tasks.txt`](data/default_tasks.txt) (UTF-8, soronként egy teendő, fejléc nélkül) a projekt `data` mappájában, három sorral:

```text
tej, kenyér megvenni
matek házi: 23/4
biciklit megpumpálni
```

> **Új elem: a `data` mappa másolása a kimenetbe**
>
> A Visual Studio fordításkor a kimeneti mappába (`bin\…`) csak azt másolja, amit kérsz tőle. Kétféleképpen kérheted:
>
> - Fájlonként: a **Solution Explorer**ben jelöld ki a fájlt, és a Properties ablakban állítsd be: **Copy to Output Directory = Copy if newer**. Ezt minden új fájlnál meg kell ismételni.
> - Egyszerre a teljes mappára: kattints duplán a projekt nevére a Solution Explorerben (megnyílik a `.csproj` fájl), és a `</Project>` elé írd be:
>
> ```xml
> <ItemGroup>
>   <None Update="data\**" CopyToOutputDirectory="PreserveNewest" />
> </ItemGroup>
> ```
>
> A `data\**` jelentése: a `data` mappa minden fájlja, az almappáikkal együtt. A `PreserveNewest` ugyanaz, mint a „Copy if newer”: csak akkor másol, ha a forrás újabb.
>
> Fordítás után a `bin\Debug\net10.0-windows\data\` mappában ott lesznek a fájlok. A **forrás** továbbra is a projekt `data` mappája: ezt szerkeszted, ez kerül a repóba. A `bin`-beli másolat minden fordításkor újra előáll, ezért nem baj, hogy a `.gitignore` kihagyja.

> **Új elem: elérési út a program helyéhez képest**
>
> - Az `AppContext.BaseDirectory` annak a mappának a teljes útja, ahonnan a program fut (ahol az `.exe` van), bárhonnan indították.
> - A `Path.Combine` a részekből elérési utat épít, és maga teszi közéjük a `\` jelet, így nem kell duplázni:
>
> ```csharp
> private static readonly string DefaultFile =
>     Path.Combine(AppContext.BaseDirectory, "data", "default_tasks.txt");
> ```
>
> Miért **`static readonly`**, és miért nem `const`? A `const` értékét már fordításkor ismerni kell (ilyen a literál, például `"tasks.txt"`). Az `AppContext.BaseDirectory` értéke viszont csak futáskor derül ki. A `static readonly` mező futáskor kap értéket, egyszer, legkésőbb az osztály első használatakor, utána nem változtatható: ugyanazt a célt szolgálja, mint a `const`.

> **Új elem: a felhasználói adatmappa**
>
> - Minden Windows-felhasználónak van saját adatmappája a programok számára: `C:\Users\<felhasználónév>\AppData\Local`. Ide a program rendszergazdai jog nélkül írhat, és minden felhasználónak külön adata lesz.
> - A kódban nem írjuk be az utat, hanem lekérdezzük, és hozzáteszünk egy saját, a program nevét viselő almappát:
>
> ```csharp
> private static readonly string UserFolder = Path.Combine(
>     Environment.GetFolderPath(Environment.SpecialFolder.LocalApplicationData), "TodoGUI");
>
> private static readonly string UserFile = Path.Combine(UserFolder, "tasks.txt");
> ```
>
> - Az almappa első indításkor még nem létezik. Írás előtt hozd létre: `Directory.CreateDirectory(UserFolder);` (ha már létezik, nem történik semmi, és nincs hiba).
> - Az `AppData` mappa rejtett. A leggyorsabban így nyithatod meg: **Win+R**, majd `%LocalAppData%\TodoGUI`.
>
> Ez **az első indítás mintája**: ha már van mentett felhasználói fájl, azt töltjük be, ha nincs, a programmal szállított alapfájlt. Mentés mindig a felhasználói fájlba megy, így a szállított alapfájl sosem változik:
>
> ```csharp
> string source = File.Exists(UserFile) ? UserFile : DefaultFile;
> ```

**Működés:**

1. Állítsd be a projektben, hogy a `data` mappa tartalma a kimenetbe másolódjon (a `.csproj`-ban, a fenti módon).
2. A Form osztály elején három `static readonly` mező legyen: a szállított alapfájl útja (`AppContext.BaseDirectory` alapján), a felhasználói mappa és a felhasználói fájl útja (`LocalApplicationData` alapján). `..\..\..\` nem szerepelhet a kódban.
3. Induláskor (`Load`): ha létezik a felhasználói fájl, abból töltsd be a listát, különben az alapfájlból. A `lblStoragePath` írja ki: `Mentés helye: …` és a felhasználói fájl teljes útja.
4. *Hozzáad*: az üres (vagy csak szóközökből álló) teendőt ne vegye fel. Sikeres felvétel után a mező ürüljön ki, és a kurzor maradjon benne.
5. *Kész*: a kijelölt teendő kikerül a listából. Ha nincs kijelölés, ne történjen semmi.
6. A `lblCount` mutassa, hány teendő van: `3 teendő`.
7. Bezáráskor (`FormClosing`) hozd létre a felhasználói mappát, és írd ki a lista összes elemét a felhasználói fájlba, soronként egyet. Az alapfájlba a program soha nem ír.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Elindítod először | a 3 alapteendő, `3 teendő`, alatta `Mentés helye: C:\Users\…\AppData\Local\TodoGUI\tasks.txt` |
| Felveszed: `szoba rendrakás`, bezárod, újraindítod | `4 teendő`, az új is megvan |
| **Win+R** → `%LocalAppData%\TodoGUI` | ott a `tasks.txt`, 4 sorral |
| Megnyitod a projekt `data\default_tasks.txt` fájlját | változatlan, 3 sor |
| Megnézed a `bin\Debug\net10.0-windows\data` mappát | ott a `default_tasks.txt` másolata |
| Kijelölöd a `matek házi: 23/4`-et, *Kész*, majd újraindítod | már nincs a listában |
| Minden teendőt késznek jelölsz, bezárod, újraindítod | üres lista, `0 teendő`: a felhasználói fájl létezik, csak üres, ezért nem az alaplista jön vissza |
| Törlöd a `%LocalAppData%\TodoGUI\tasks.txt`-t, és elindítod | újra a 3 alapteendő |
| Parancssorban, a projekt mappájából: `dotnet run` | a program ugyanígy működik (a régi `..\..\..\` úttal itt nem találná a fájlt) |
| Release módban fordítod és indítod | ugyanígy működik |
| Commit előtt: *Git Changes* ablak | a `data\default_tasks.txt` benne van, a `bin` mappa és a felhasználói `tasks.txt` nincs |

**Továbbfejlesztési lehetőségek:**

- *Mappa megnyitása* gomb, amely Fájlkezelőben megnyitja a felhasználói mappát: `Process.Start("explorer.exe", UserFolder);` (a fájl elejére: `using System.Diagnostics;`). Előtte itt is hozd létre a mappát, mert az első mentésig nincs meg.
- *Alaphelyzet* gomb: Igen/Nem kérdés után törli a felhasználói fájlt (`File.Delete`), és újra betölti az alaplistát.
- Állítsd át a 4.1 Osztálynévsort erre a mintára: a kezdő névsor a szállított adat, a módosított névsor a felhasználóé.

### Saját projekt átállítása a régi módszerről

1. A feladatleírást és a dokumentációt tedd át a `data` mappából egy `docs` mappába.
2. A `.csproj`-ba írd be a `data\**` másolását (lásd fent).
3. A `"..\\..\\..\\data\\….txt"` konstans helyett: `static readonly` mező, `Path.Combine(AppContext.BaseDirectory, "data", "….txt")`.
4. Ha a program ír is: a mentés célja a felhasználói adatmappa legyen, és induláskor az „első indítás mintája” döntse el, honnan olvas.

> **Háttér: amit még érdemes tudni**
>
> - **Beállítások:** nagyobb programokban az elérési utak és a beállítások nem a kódban, hanem egy konfigurációs fájlban (például `appsettings.json`) vannak, így telepítéskor a kód módosítása nélkül átírhatók.
> - **Beágyazott erőforrás:** egy kis, soha nem változó fájl (például ikon, alapszöveg) az `.exe`-be is beépíthető (Build Action: *Embedded resource*), így nem is lehet „elhagyni”.
> - **Adatbázis:** ha sok az adat, vagy többen használják egyszerre, fájl helyett adatbázisba kerül.
> - **Nagy fájlok:** képek, videók, nagy adatkészletek nem kerülnek közvetlenül a gitbe; erre való például a Git LFS vagy egy külön tároló.
> - **Titkok:** jelszó, API-kulcs, kapcsolati szöveg **soha** nem kerül a repóba, még privát repóba sem. Helyük: környezeti változó, a .NET *user-secrets* eszköze, vagy egy titokkezelő szolgáltatás.
> - **Tesztadatok:** az xUnit-tesztek adatfájljai ugyanígy működnek: a tesztprojekt `data` (vagy `TestData`) mappájában vannak, és a kimenetbe másolódnak. Ezt a Szoftvertesztelés órán is használni fogod.

---

# 05 – Átméretezhető ablak: Anchor, Dock, TableLayoutPanel

| | |
|---|---|
| **Témakör** | átméretezhető ablak: a vezérlők lehorgonyzása (Anchor) és dokkolása (Dock), tároló (Panel), táblázatos elrendezés (TableLayoutPanel), az ablak legkisebb mérete (MinimumSize) |
| **Előfeltétel** | CLI-ben: szövegfájl olvasása (`StreamReader`) [C# 9.1](https://github.com/JuhaszZoltan/CSharpConsole2026/releases/latest) · [Learn](https://learn.microsoft.com/troubleshoot/developer/visualstudio/csharp/language-compilers/read-write-text-file); lista (`List<T>`) [C# 3.2, 8.5](https://github.com/JuhaszZoltan/CSharpConsole2026/releases/latest) · [Learn](https://learn.microsoft.com/dotnet/csharp/tour-of-csharp/tutorials/list-collection); bejárás (`foreach`) [C# 3.1](https://github.com/JuhaszZoltan/CSharpConsole2026/releases/latest) · [Learn](https://learn.microsoft.com/dotnet/csharp/fundamentals/statements/iteration); szöveg keresése (`Contains`) [C# 4.1](https://github.com/JuhaszZoltan/CSharpConsole2026/releases/latest) · [Learn](https://learn.microsoft.com/dotnet/csharp/how-to/search-strings) |
| **Becsült idő** | kb. 4 tanóra |

Az 1.5-ben az ablakot fix méretűre állítottuk, és a kis űrlapoknál ez így is marad. Ahol viszont a tartalom mennyisége változik (egy hosszú lista, egy hosszabb szöveg), ott a felhasználó joggal húzná nagyobbra az ablakot. Ha csak visszaállítod a `FormBorderStyle`-t `Sizable`-re, az ablak nő, de a vezérlők a helyükön maradnak: jobbra és lent üres sáv keletkezik, kicsinyítéskor pedig a vezérlők lelógnak az ablakról.

A vezérlők elrendezését (layout) három eszközzel tudod az ablak méretéhez kötni:

- **Anchor** (lehorgonyzás): a vezérlő megadott szélei az ablak megfelelő szélétől mindig ugyanakkora távolságra maradnak. Ettől a vezérlő az ablakkal együtt mozog vagy nyúlik (5.1).
- **Dock** (dokkolás): a vezérlő hozzátapad a tárolója egyik széléhez, és teljes hosszában kitölti, vagy kitölti a maradék helyet (5.2).
- **TableLayoutPanel** (táblázatos elrendezés): sorokból és oszlopokból álló rács, minden cellában egy vezérlő. A sorok és oszlopok mérete szabályokkal adható meg (5.3).

---

## 5.1 Nyújtható névsor

**Cél:** a 4.1 Osztálynévsor ablaka legyen átméretezhető. Ha nagyobbra húzod, a lista nőjön vele, a gombok maradjanak a jobb szélen, a darabszám pedig alul.

**UI-vázlat:** nagyobbra húzva (alapméretben olyan, mint a 4.1 vázlata).

<!-- pdf-svg-begin: img/wf_resizable.svg -->
```text
┌─ Osztálynévsor ────────────────────────────────────────────────┐
│                                                                │
│  [új tanuló neve                       ]  (Hozzáad)            │  ← a mező szélesedik, a gombok a jobb szélhez tapadnak
│                                                                │
│  ┌───────────────────────────────────────┐  (Kijelölt törlése) │
│  │ Balogh Réka                           │                     │
│  │ Fekete Márton                         │                     │
│  │ Horváth Lili                          │                     │
│  │ ...                                   │                     │  ← minden irányban nő
│  │                                       │                     │
│  │                                       │                     │
│  └───────────────────────────────────────┘                     │
│  «8 tanuló»                                                    │  ← lent marad
│                                                                │
└────────────────────────────────────────────────────────────────┘
```
<!-- pdf-svg-end -->

**Vezérlők:** a 4.1 vezérlői, ezekkel a beállításokkal. Folytathatod a 4.1 projektjét, vagy vidd át egy újba (a leírás az 1. fejezet elején van: *Kész feladat folytatása új projektben*).

| Példanév | Típus | Beállítás |
|---|---|---|
| `FrmClassList` | Form | FormBorderStyle: `Sizable`; MaximizeBox: `True`; MinimumSize: kódból (lásd lent) |
| `txtName` | TextBox | Anchor: `Top, Left, Right` |
| `btnAdd` | Button | Anchor: `Top, Right` |
| `lstStudents` | ListBox | Anchor: `Top, Bottom, Left, Right`; IntegralHeight: `False` |
| `btnRemoveSelected` | Button | Anchor: `Top, Right` |
| `lblCount` | Label | Anchor: `Bottom, Left` |

> **Új elem: `Anchor` és `MinimumSize`**
>
> - Minden vezérlőnek van **`Anchor`** tulajdonsága. Azt adja meg, hogy a vezérlő melyik széle melyik ablakszélhez van „kikötve”: annak a szélnek a távolsága az ablak szélétől átméretezéskor sem változik. Az alapérték `Top, Left`, ezért marad minden a helyén, amikor az ablakot húzod.
> - A *Properties* ablakban az `Anchor` mellett egy kis szerkesztő nyílik: a négy pálcikára kattintva kapcsolod be és ki a széleket.
> - A négy fontos eset:
>   - `Top, Left` (alapérték): a vezérlő a helyén marad;
>   - `Top, Right`: a vezérlő a jobb széllel együtt mozog, a mérete nem változik;
>   - `Top, Left, Right`: a vezérlő bal széle marad, a jobb széle mozog, vagyis **szélesedik**;
>   - `Top, Bottom, Left, Right`: a vezérlő minden irányban nő az ablakkal.
> - Ha egy irányban egyik szél sincs kikötve (pl. sem `Left`, sem `Right`), a vezérlő az átméretezés felével mozdul el: ha középen volt, középen marad.
> - Kódban a széleket a `|` jellel kapcsolod össze: `lstStudents.Anchor = AnchorStyles.Top | AnchorStyles.Bottom | AnchorStyles.Left | AnchorStyles.Right;`
> - A Form **`MinimumSize`** tulajdonsága az ablak legkisebb mérete: ennél kisebbre nem lehet összehúzni, így a vezérlők nem csúsznak egymásra. Kódból állítsd be, a konstruktorban, az `InitializeComponent();` sor után, így mindig a megtervezett alapméret lesz a legkisebb:
>
> ```csharp
> MinimumSize = Size;
> ```
>
> - A `MinimumSize` a *Properties* ablakban is megadható két számmal, de azok a számok csak a tervezés pillanatában egyeznek az ablak méretével. Nagyított kijelzőn (például 150%-os Windows-skálázásnál) a futó ablak nagyobb lesz náluk, és kicsivel az alapméret alá lehet húzni.
> - A ListBox magassága alapból mindig egész számú sort mutat (`IntegralHeight = True`), ezért nyújtáskor „ugrálva” nő, és az alján rés maradhat. `False` értékkel pontosan követi az ablakot.

**Működés:**

1. A program ugyanúgy működik, mint a 4.1-ben: betöltés induláskor, hozzáadás, törlés, mentés bezáráskor. Egyetlen új kódsor kell (a `MinimumSize`), minden más új beállítás a designerben van.
2. Az ablak a szélénél és a sarkánál fogva húzható, és van teljes képernyő gombja.
3. Nagyobbra húzva a lista nő, a gombok a jobb szélen, a darabszám a bal alsó sarokban marad.
4. Az alapméretnél kisebbre nem lehet összehúzni.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Elindítod | ugyanúgy néz ki, mint a 4.1-ben, a 8 név betöltődik |
| Az ablak jobb szélét jobbra húzod | a szövegmező és a lista szélesedik, a két gomb a jobb széllel együtt mozog |
| Az ablak alsó szélét lefelé húzod | a lista magasabb lesz, a darabszám lent marad, a gombok nem mozdulnak |
| A jobb alsó sarkot húzod | mindkét irányban egyszerre az előző kettő |
| Megnyomod a teljes képernyő gombot | a lista kitölti a képernyőt, a gombok a jobb szélen vannak |
| Visszaállítod az eredeti méretet | minden a régi helyén van, semmi nem csúszott el |
| Az alapméretnél kisebbre próbálod húzni | nem megy |
| Felveszel egy nevet, újraindítod | a 4.1 működése megmaradt: a név megvan |

**Továbbfejlesztési lehetőségek:**

- Próbáld ki: a `btnRemoveSelected` Anchor-ja legyen `Bottom, Right`. Most a jobb alsó sarokban marad. Melyik a jobb hely egy törlés gombnak?
- Az ablak emlékezzen a méretére: bezáráskor mentsd a `Width` és a `Height` értékét egy `data\window.txt` fájlba, induláskor (`Load`) állítsd vissza. Ha a fájl nincs meg, maradjon az alapméret. (Ha az ablakot teljes képernyőn zárják be, azaz a `WindowState` értéke `Maximized`, a `RestoreBounds.Width` és a `RestoreBounds.Height` adja az eredeti méretet.)

---

## 5.2 Olvasmánylista

**Cél:** a kötelező olvasmányok listája, amelyben szerzőre vagy címrészletre lehet keresni. Az ablak tetején egy keresősáv, alul egy állapotsor (status bar) van, a köztes teret a lista tölti ki.

**UI-vázlat:**

<!-- pdf-svg-begin: img/wf_docked.svg -->
```text
┌─ Olvasmánylista ─────────────────────────────────────┐
│                                                      │
│ Keresés: [szerző vagy cím részlete       ]  (Keres)  │  ← Panel, Dock = Top
├──────────────────────────────────────────────────────┤
│ Arany János: Toldi                                   │
│ Arany János: Toldi estéje                            │
│ Babits Mihály: Jónás könyve                          │
│ Fekete István: Tüskevár                              │  ← ListBox, Dock = Fill
│ ...                                                  │
│                                                      │
│                                                      │
├──────────────────────────────────────────────────────┤
│ «30 / 30 olvasmány»                                  │  ← Label, Dock = Bottom
└──────────────────────────────────────────────────────┘
```
<!-- pdf-svg-end -->

**Vezérlők:**

| Példanév | Típus | Beállítás |
|---|---|---|
| `FrmReadingList` | Form | Text: `Olvasmánylista`; AcceptButton: `btnSearch`; MinimumSize: kódból, mint az 5.1-ben |
| `pnlSearch` | Panel | Dock: `Top`; Height: `46` |
| `txtSearch` | TextBox | a Panelen; PlaceholderText: `szerző vagy cím részlete`; Anchor: `Top, Left, Right` |
| `btnSearch` | Button | a Panelen; Text: `Keres`; Anchor: `Top, Right` |
| `lstReadings` | ListBox | Dock: `Fill`; IntegralHeight: `False` |
| `lblStatus` | Label | Dock: `Bottom`; AutoSize: `False`; Height: `26`; TextAlign: `MiddleLeft`; BorderStyle: `FixedSingle` |

A „Keresés:” felirat is a Panelen van.

**Adatfájl:** [`readings.txt`](data/readings.txt) (UTF-8, soronként egy olvasmány `Szerző: Cím` alakban, szerző szerint rendezve, fejléc nélkül). Másold a projekt `data` mappájába, mint a 04. fejezetben.

> **Új elem: `Dock`, a Panel mint tároló, a dokkolás sorrendje**
>
> - A **`Dock`** tulajdonság a vezérlőt a **tárolója** (az ablak vagy egy Panel) egyik széléhez tapasztja: `Top`, `Bottom`, `Left` vagy `Right` esetén a vezérlő a teljes szélességben (magasságban) kitölti azt a szélt, a másik mérete marad. `Fill` esetén kitölti a teljes maradék helyet. Az alapérték `None`. A *Properties* ablakban a `Dock` mellett is kis szerkesztő nyílik: a megfelelő szélre vagy a közepére (`Fill`) kattintasz.
> - A **Panel** (a *Toolbox*ban a *Containers* alatt) tároló (container): a ráhúzott vezérlők a „gyerekei” lesznek, vele együtt mozognak, és az `Anchor`-juk a Panel széleihez igazodik. Így lesz a keresősáv egyetlen egység: a Panel az ablak tetejére dokkol, benne a szövegmező `Anchor`-ral szélesedik.
> - **A sorrend számít.** A dokkolt vezérlők egymás után foglalják el a helyüket, a Z-sorrend (z-order) szerint hátulról előre. A `Fill`-es vezérlőnek kell legelöl lennie, mert így ő kerül sorra utoljára, és a többiek után maradt helyet kapja. Ha a lista a keresősáv vagy az állapotsor alá csúszik, jelöld ki a listát, és jobb klikk → **Bring to Front**.
> - A kereséshez a szöveg `Contains` metódusát használd: megmondja, hogy a szövegben benne van-e egy részlet. Ha második paraméterként a lenti értéket adod meg, a kis- és nagybetű nem számít:
>
> ```csharp
> if (reading.Contains(part, StringComparison.OrdinalIgnoreCase))
> ```
>
> - Részlet keresésénél az `Ordinal…` változat kell, nem a 4.3-ban használt `CurrentCulture…`. Az okát a lenti *Háttér* doboz mutatja meg.

> **Háttér: miért nincs „kős” a „kőszívű”-ben?**
>
> A .NET kétféleképpen tud szöveget összehasonlítani:
>
> - **Betűkód szerint** (`Ordinal`, `OrdinalIgnoreCase`): karakterről karakterre, a nyelvtől függetlenül.
> - **Nyelvi szabályok szerint** (`CurrentCulture`, `CurrentCultureIgnoreCase`): a Windows területi beállításának nyelvén. Magyar beállításnál az `sz`, a `gy`, a `cs` és a többi kettős betű **egyetlen betű**, ahogy az ábécében is. Ha a keresett részlet kettévágna egy ilyen betűt, a program nem találja meg.
>
> | Szöveg | Részlet | `OrdinalIgnoreCase` | `CurrentCultureIgnoreCase`, magyar beállítással |
> |---|---|---|---|
> | `kőszívű` | `kősz` | megtalálja | megtalálja |
> | `kőszívű` | `kős` | megtalálja | nem: félbevágná az `sz`-t |
> | `Magyar` | `mag` | megtalálja | nem: félbevágná a `gy`-t |
> | `hosszú` | `sz` | megtalálja | nem: az `ssz` kettőzött `sz`, azt vágná szét |
> | `község` | `köz` | megtalálja | nem: itt a `z` és az `s` két külön betű, de ezt a program nem tudja |
>
> Rendezésnél éppen a nyelvi szabály a jó: magyarul a `cukor` megelőzi a `csap` szót, mert a `c` előrébb van az ábécében, mint a `cs`. Keresésnél viszont a felhasználó karaktereket gépel, ezért oda az `Ordinal…` való.
>
> Vigyázz: a `Contains` második paraméter nélkül betűkód szerint keres, az `IndexOf`, a `StartsWith` és az `EndsWith` viszont, ha szöveget (`string`) kap, nyelvi szabályok szerint. Magyar beállítással a `"kőszívű".StartsWith("kős")` értéke `false`, angol beállítással `true`, tehát a hiba egy angol nyelvű gépen észre sem vehető. Ezért keresésnél mindig írd ki a `StringComparison` paramétert. Bővebben: [szövegek összehasonlítása a .NET-ben](https://learn.microsoft.com/dotnet/standard/base-types/best-practices-strings).

**Működés:**

1. Induláskor (`Load`) az olvasmányok egy `List<string>` mezőbe töltődnek, és mind megjelennek a listában.
2. *Keres* (vagy Enter a keresőmezőben): a lista kiürül, és csak azok az olvasmányok kerülnek vissza, amelyekben a keresett részlet előfordul, kis- és nagybetűtől függetlenül. A keresett szöveg elejéről és végéről a szóközöket vágd le (`Trim`).
3. Üres keresőmezővel a *Keres* újra mindet mutatja.
4. Az állapotsor mindig mutassa, hány olvasmány látszik az összesből: `3 / 30 olvasmány`.
5. Az ablak átméretezhető: a keresősáv és az állapotsor magassága állandó, a lista kitölti a köztük lévő helyet. Az alapméretnél kisebbre ne lehessen összehúzni (`MinimumSize = Size;`).

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Elindítod | 30 olvasmány, `30 / 30 olvasmány` |
| Keresés: `jókai` | 3 találat, `3 / 30 olvasmány` |
| Keresés: `JÓKAI` | ugyanaz a 3 találat |
| Keresés: `kős` | 1 találat (A kőszívű ember fiai) |
| Keresés: `ember` | 4 találat (Gárdonyi, Jókai kétszer, Madách) |
| Keresés: `  Szabó  ` (szóközökkel) | 2 találat (Szabó Magda) |
| Keresés: `xyz` | üres lista, `0 / 30 olvasmány` |
| Kiüríted a keresőmezőt, *Keres* | újra mind a 30 |
| Az ablakot szélesebbre húzod | a keresőmező szélesedik, a *Keres* gomb a jobb szélen marad, a lista és az állapotsor kitölti a szélességet |
| Az ablakot magasabbra húzod | csak a lista nő; a lista alja az állapotsorig ér, nincs rés |
| Az alapméretnél kisebbre próbálod húzni | nem megy |

**Továbbfejlesztési lehetőségek:**

- Keresés gépelés közben, gomb nélkül: a szövegmező `TextChanged` eseménye minden billentyűleütés után lefut.
- Az ablak címsorában (`Text`) lássék a kliensterület mérete, pl. `Olvasmánylista (434 × 341)`, és ez átméretezés közben is frissüljön. Az ablak `Resize` eseménye minden méretváltozáskor lefut, a méretet a `ClientSize.Width` és a `ClientSize.Height` adja.
- Állítsd a Form `Padding` tulajdonságát `8`-ra: a dokkolt vezérlők körben 8 pixelre kerülnek az ablak szélétől.

---

## 5.3 Hibabejelentő

**Cél:** egy űrlap, amelyen a tanulók jelezhetik, ha valami nem működik a teremben. Két oszlopa van, bal oldalon a feliratok, jobb oldalon a mezők. Átméretezéskor a mezők szélesednek, és a leírás mezője nő.

**UI-vázlat:** a szaggatott vonal a táblázat cellahatára, futás közben nem látszik.

<!-- pdf-svg-begin: img/wf_tableform.svg -->
```text
┌─ Hibabejelentő ────────────────────────────────────────┐
│ ┄┄┄┄┄┄┄┄┄┄┄┬┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄ │
│ Név:       ┆ [név                                    ] │  ← 1–3. sor: AutoSize
│ E-mail:    ┆ [e-mail cím                             ] │
│ Kategória: ┆ [kategória       ▼]                       │
│ Leírás:    ┆ ┌───────────────────────────────────────┐ │
│            ┆ │ mi a hiba, melyik teremben            │ │
│            ┆ │                                       │ │  ← 4. sor: Percent 100%
│            ┆ │                                       │ │
│            ┆ └───────────────────────────────────────┘ │
│            ┆                                  (Küldés) │  ← 5. sor: AutoSize
│ ┄┄┄┄┄┄┄┄┄┄┄┴┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄ │
└────────────────────────────────────────────────────────┘
  1. oszlop: AutoSize, 2. oszlop: Percent 100%
```
<!-- pdf-svg-end -->

**Vezérlők:**

| Példanév | Típus | Beállítás |
|---|---|---|
| `FrmBugReport` | Form | Text: `Hibabejelentő`; MinimumSize: kódból, mint az 5.1-ben |
| `tlpForm` | TableLayoutPanel | Dock: `Fill`; Padding: `8`; 2 oszlop, 5 sor (lásd lent) |
| *(a négy felirat)* | Label | Anchor: `Left`; a „Leírás:” feliraté `Top, Left` |
| `txtName` | TextBox | Anchor: `Left, Right` |
| `txtEmail` | TextBox | Anchor: `Left, Right` |
| `cmbCategory` | ComboBox | DropDownStyle: `DropDownList`; Items: `számítógép`, `projektor`, `hálózat`, `egyéb`; Anchor: `Left` |
| `txtDescription` | TextBox | Multiline: `True`; ScrollBars: `Vertical`; PlaceholderText: `mi a hiba, melyik teremben`; Dock: `Fill` |
| `btnSend` | Button | Text: `Küldés`; AutoSize: `True`; Anchor: `Right` |

A TableLayoutPanel oszlopai és sorai:

| Oszlop vagy sor | Size Type | Mi van benne? |
|---|---|---|
| 1. oszlop | `AutoSize` | a feliratok |
| 2. oszlop | `Percent`, 100% | a mezők |
| 1–3. sor | `AutoSize` | név, e-mail, kategória |
| 4. sor | `Percent`, 100% | leírás |
| 5. sor | `AutoSize` | a *Küldés* gomb a 2. oszlopban |

> **Új elem: `TableLayoutPanel`**
>
> - A **TableLayoutPanel** (*Toolbox → Containers*) egy rács: minden cellájába **egy** vezérlő kerül. A cellán belül az `Anchor` és a `Dock` a cellához igazít: `Anchor = Left` a cella bal szélén, függőlegesen középen tartja a vezérlőt; `Left, Right` kitölti a cella szélességét; `Dock = Fill` a teljes cellát.
> - Az oszlopokat és a sorokat a jobb felső sarokban lévő kis nyílra kattintva, az **Edit Rows and Columns…** párbeszédablakban állítod be (fent a *Show* listában váltasz az oszlopok és a sorok között). A méret típusa (*Size Type*):
>   - `AutoSize`: akkora, amekkora a legnagyobb benne lévő vezérlő (a feliratok oszlopa így pont olyan széles, mint a leghosszabb felirat);
>   - `Percent`: a megmaradt helyből kap, a megadott arányban (egyetlen 100%-os oszlop az összeset);
>   - `Absolute`: fix méret pixelben.
> - A designerben elsőre makacs: az új TableLayoutPanel 2 × 2 cellás, 50%-os oszlopokkal és sorokkal. **Először a sorokat és az oszlopokat állítsd be**, csak utána húzd bele a vezérlőket, cellánként egyet. Ha egy vezérlő rossz cellába került, a *Properties* ablakban a `Column` és a `Row` értékét is átírhatod.
> - Hibakereséshez állítsd a `CellBorderStyle`-t `Single`-re: futás közben is látszanak a cellahatárok. Ha minden jó, tedd vissza `None`-ra.
> - A vezérlők közti távolságot a cellákban a vezérlők `Margin` (külső margó) tulajdonsága adja, a TableLayoutPanel széle és a cellák közöttit a `Padding` (belső margó).

**Működés:**

1. *Küldés*: a program ellenőrzi az adatokat. Minden hibát egyszerre, **egy** üzenetablakban sorol fel (soronként egyet, figyelmeztető ikonnal):
   - üres a név: `Add meg a neved!`;
   - nincs `@` az e-mail címben: `Az e-mail címben legyen @ jel!`;
   - nincs kiválasztva kategória: `Válassz kategóriát!`;
   - a leírás 10 karakternél rövidebb: `A leírás legalább 10 karakter legyen!`.

   A szövegek elejéről és végéről a szóközöket vágd le (`Trim`), mielőtt ellenőrzöd őket.
2. A hibaüzeneteket egy `List<string>`-be gyűjtsd, a végén egyetlen szöveggé fűzd össze: `string.Join(Environment.NewLine, errors)`.
3. Ha nincs hiba: információs üzenet, pl. `Köszönjük, Kiss Anna! A bejelentést rögzítettük (projektor).`, utána minden mező kiürül, a kategória is (`SelectedIndex = -1`), és a kurzor a névmezőbe kerül.
4. Az ablak átméretezhető: a mezők szélesednek, a leírás mezője magasabb is lesz, a feliratok oszlopa és a többi sor nem változik. Az alapméretnél kisebbre ne lehessen összehúzni (`MinimumSize = Size;`).

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Üresen *Küldés* | egy üzenetablak mind a négy hibával, négy sorban |
| Név: `Kiss Anna`, e-mail: `kiss.anna`, kategória: `projektor`, leírás: `Nem indul a projektor.` | csak az e-mail hiba |
| Ugyanez `kiss.anna@suli.hu` e-mail címmel | köszönő üzenet, minden mező üres |
| Leírás: `Nem indul` (9 karakter), a többi helyes | csak a leírás hiba |
| Leírás: `Nem indul!` (10 karakter) | elfogadja |
| Név: csak szóközök | `Add meg a neved!` |
| Az ablakot szélesebbre húzod | a név, az e-mail és a leírás mezője szélesedik, a feliratok oszlopa nem; a *Küldés* gomb a jobb szélen marad; a legördülő lista mérete nem változik |
| Az ablakot magasabbra húzod | csak a leírás mezője nő, a *Küldés* gomb alul marad |
| Az alapméretnél kisebbre próbálod húzni | nem megy |

**Továbbfejlesztési lehetőségek:**

- A bejelentés kerüljön fájlba is: a `data\reports.csv` végére írj egy új sort (`new StreamWriter(FileName, append: true)`). A leírásban lehet sortörés és vessző is: ezeket cseréld szóközre és pontosvesszőre (`Replace`), különben szétesik a CSV.
- Kerüljön a *Küldés* mellé egy *Törlés* gomb is. Egy cellába csak egy vezérlő fér: tegyél az utolsó sor 2. cellájába egy **FlowLayoutPanel**t (a vezérlőket egymás mellé sorolja), `FlowDirection = RightToLeft` beállítással, és abba a két gombot.
- A Form `MaximumSize` tulajdonságával a legnagyobb méretet is korlátozhatod. Próbáld ki, mit csinál ilyenkor a teljes képernyő gomb.

---

# 06 – Táblázat: DataGridView

| | |
|---|---|
| **Témakör** | adatok táblázatban: DataGridView, oszlopok és sorok, sor kiválasztása, adatok módosítása űrlapon és közvetlenül a cellában, adatkötés (data binding); dátum bevitele: DateTimePicker |
| **Előfeltétel** | CLI-ben: szövegfájl olvasása és írása (`StreamReader`, `StreamWriter`) [C# 9.1, 9.6](https://github.com/JuhaszZoltan/CSharpConsole2026/releases/latest) · [Learn](https://learn.microsoft.com/troubleshoot/developer/visualstudio/csharp/language-compilers/read-write-text-file); osztály (`class`, konstruktor, tulajdonságok, metódus) [C# 8.1–8.3](https://github.com/JuhaszZoltan/CSharpConsole2026/releases/latest) · [Learn](https://learn.microsoft.com/dotnet/csharp/fundamentals/types/classes); lista (`List<T>`) [C# 3.2, 8.5](https://github.com/JuhaszZoltan/CSharpConsole2026/releases/latest) · [Learn](https://learn.microsoft.com/dotnet/csharp/tour-of-csharp/tutorials/list-collection); bejárás (`foreach`) [C# 3.1](https://github.com/JuhaszZoltan/CSharpConsole2026/releases/latest) · [Learn](https://learn.microsoft.com/dotnet/csharp/fundamentals/statements/iteration); dátum (`DateTime`) [C# 9.5](https://github.com/JuhaszZoltan/CSharpConsole2026/releases/latest) · [Learn](https://learn.microsoft.com/dotnet/standard/base-types/parsing-datetime); mintaillesztés (`is`) [C# 21.4](https://github.com/JuhaszZoltan/CSharpConsole2026/releases/latest) · [Learn](https://learn.microsoft.com/dotnet/csharp/fundamentals/functional/pattern-matching) |
| **Becsült idő** | kb. 10 tanóra |

A ListBox egy sorban egyetlen szöveget mutat. Ha egy elemnek több adata van (név, osztály, lakcím), azokat táblázatban érdemes megjeleníteni. Erre való a **DataGridView**: oszlopai és sorai vannak, a fejlécére kattintva rendez, és a cellái akár szerkeszthetők is.

A fejezet végig ugyanarra a három gondolatra épül:

- **Az adat a listában van, a táblázat csak mutatja.** A programod adatait továbbra is egy `List<T>` tárolja, a táblázat ennek egy nézete. Ha valami változik, előbb a listában módosítod, aztán frissíted a táblázatot.
- **Egy sor egy objektum, egy oszlop egy tulajdonság.** A `Student` osztály egy példánya egy sor, a `Name` tulajdonsága a *Név* oszlop.
- **Nem kell mindig minden adatot mutatni.** A táblázatban a legfontosabb egy-két oszlop van, a többi a kiválasztott sor adatlapján.

---

## 6.1 Tanulók településenként

**Cél:** egy iskola tanulóinak adatai egy fájlban vannak. A felhasználó kiválaszt egy települést, a program pedig táblázatban mutatja az ott lakó tanulókat.

**UI-vázlat:**

<!-- pdf-svg-begin: img/wf_students_by_city.svg -->
```text
┌─ Tanulók településenként ────────────────────────┐
│                                                  │
│  Település:  [település            ▼]            │
│                                                  │
│  ┌──────────────────────┬──────────────────────┐ │
│  │ Név                  │ Azonosító            │ │
│  ├──────────────────────┼──────────────────────┤ │
│  │ Nemes Kinga          │ 07248945687          │ │
│  │ Cseke Dalma          │ 07337590148          │ │
│  │ ...                  │ ...                  │ │
│  └──────────────────────┴──────────────────────┘ │
│  «Vác: 4 tanuló»                                 │
│                                                  │
└──────────────────────────────────────────────────┘
```
<!-- pdf-svg-end -->

**Vezérlők:**

| Példanév | Típus | Beállítás |
|---|---|---|
| `FrmStudentList` | Form | Text: `Tanulók településenként` |
| `cmbCity` | ComboBox | DropDownStyle: `DropDownList`; **Sorted: `True`**; Items: üres |
| `dgvStudents` | DataGridView | két oszlop és a beállítások: lásd az *Új elem* dobozt |
| `lblCount` | Label | Text: `Válassz települést!` |

**Adatfájl:** [`student_records.csv`](data/student_records.csv) (UTF-8, fejléccel, `,` elválasztóval), 36 tanuló. Másold a projekt `data` mappájába, mint a 04. fejezetben.

```text
id,name,birth_date,class,zip,city,street
07889977595,Deák Lőrinc,2010-06-23,11A,2131,Göd,Szőlő utca 94.
07248945687,Nemes Kinga,2008-11-08,12A,2600,Vác,Vasút sor 51.
…
```

> **Új elem: DataGridView, oszlopok a designerben**
>
> - A DataGridView a *Toolbox* **Data** csoportjában van. Az ablakra húzva üres, szürke téglalap: előbb **oszlopokat** kell adni hozzá. Kattints a jobb felső sarkában lévő kis nyílra, és válaszd az **Edit Columns…** pontot, ott pedig az **Add…** gombot.
> - Egy oszlopnak két neve van: a **Name** a kódbeli neve (`colName`, `colId`; az előtag `col`), a **Header text** pedig az, amit a felhasználó a fejlécben lát (`Név`, `Azonosító`).
> - A DataGridView alapból szerkeszthető: van egy üres sora az új adatnak, a cellákba bele lehet írni. Ha a táblázat csak mutatja az adatokat, ezt a hét tulajdonságot állítsd be:
>
> | Tulajdonság | Érték | Mit jelent? |
> |---|---|---|
> | `AllowUserToAddRows` | `False` | nincs üres sor a táblázat alján |
> | `AllowUserToDeleteRows` | `False` | a Delete billentyű nem töröl sort |
> | `ReadOnly` | `True` | a cellákba nem lehet írni |
> | `SelectionMode` | `FullRowSelect` | kattintásra a teljes sor jelölődik ki |
> | `MultiSelect` | `False` | egyszerre csak egy sor jelölhető ki |
> | `RowHeadersVisible` | `False` | nincs szürke sáv a sorok elején |
> | `AutoSizeColumnsMode` | `Fill` | az oszlopok kitöltik a táblázat szélességét |

> **Új elem: sorok kódból**
>
> - Egy új sor: `dgvStudents.Rows.Add(student.Name, student.Id);`. Annyi értéket adsz meg, ahány oszlop van, az oszlopok sorrendjében.
> - Minden sor törlése (az oszlopok megmaradnak): `dgvStudents.Rows.Clear();`
> - A sorok száma: `dgvStudents.Rows.Count`. Ha az `AllowUserToAddRows` értéke `True`, az üres sort is beleszámolja.
> - A ComboBoxba minden település csak egyszer kerüljön be:
>
> ```csharp
> if (!cmbCity.Items.Contains(student.City))
> {
>     cmbCity.Items.Add(student.City);
> }
> ```

**Működés:**

1. Írj egy `Student` osztályt a fájl hét adatával (az osztály betűjele legyen `ClassName`, mert a `class` foglalt szó), és egy konstruktort, ami egy fájlsorból hozza létre az objektumot, mint a 4.2-ben. A születési dátum típusa `DateTime`: `DateTime.ParseExact(parts[2], "yyyy-MM-dd", CultureInfo.InvariantCulture)`. Az azonosító és az irányítószám maradjon `string`: nem számolunk velük, és számként az azonosító elején lévő nulla elveszne.
2. Induláskor (`Load`) töltsd be a fájlt egy `List<Student>` mezőbe, és töltsd fel a ComboBoxot a településekkel. A táblázat még üres.
3. Ha a felhasználó települést választ (`SelectedIndexChanged`), a táblázat kiürül, és csak az ott lakó tanulók kerülnek bele.
4. A `lblCount` mutassa a települést és a darabszámot: `Vác: 4 tanuló`.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Elindítod | üres táblázat két fejléccel, `Válassz települést!` |
| Lenyitod a ComboBoxot | 9 település ABC-sorrendben, az első `Budapest`, az utolsó `Vác`, egyik sem szerepel kétszer |
| `Budapest` | 13 sor, `Budapest: 13 tanuló` |
| `Vác`, utána `Őrbottyán` | előbb 4, aztán 1 sor (Nemes Sarolta); a váciak eltűnnek |
| Az `Őrbottyán`-i tanuló azonosítója | `06829582532`, az elején a nullával |
| `Vác`, majd rákattintasz a *Név* fejlécre | a sorok név szerint rendeződnek, másodszorra fordítva |
| Duplán kattintasz egy cellára, és gépelsz | nem történik semmi |

**Továbbfejlesztési lehetőségek:**

- A ComboBox első eleme legyen `(minden település)`, ami minden tanulót megmutat. (Tipp: a zárójel a rendezett listában a betűk elé kerül.)
- Legyen harmadik oszlop is a születési dátummal. A `Rows.Add`-nak a `DateTime` értéket add át, ne szöveget: így a fejlécre kattintva dátum szerint rendez. A megjelenítést az oszlop `DefaultCellStyle.Format` tulajdonsága adja (`d`: rövid dátum).
- Ha a fejlécre kattintva rendeztél, majd másik települést választasz, az új sorok megint a fájl sorrendjében jönnek, a fejlécben viszont ott marad a nyíl. Feltöltés után rendezd újra a táblázatot ugyanúgy: a `dgvStudents.SortedColumn` megmondja, melyik oszlop szerint volt rendezve (`null`, ha semelyik), a `SortOrder` pedig az irányt; a rendezés a `dgvStudents.Sort(…)`. A `Sort` második paramétere másik típus, `ListSortDirection`: `if`-fel válaszd ki az értékét, ne konvertáld, mert a számértékeik eltérnek. Ugyanez igaz a 6.2–6.4 és a 9. fejezet táblázataira is; ott a rendezés a sor kijelölése elé kerüljön.

---

## 6.2 Tanulói adatlap

**Cél:** a 6.1 továbbfejlesztése. Ha a felhasználó kiválaszt egy tanulót a táblázatban, a jobb oldalon megjelenik az összes adata.

**UI-vázlat:**

<!-- pdf-svg-begin: img/wf_student_card.svg -->
```text
┌─ Tanulói adatlap ──────────────────────────────────────────────────────┐
│                                                                        │
│  Település: [település     ▼]    ┌ Tanuló adatai ───────────────────┐  │
│                                  │ Azonosító:      [azonosító     ] │  │
│  ┌──────────────┬─────────────┐  │ Név:            [név           ] │  │
│  │ Név          │ Azonosító   │  │ Született:      [dátum        ▼] │  │  ← DateTimePicker
│  ├──────────────┼─────────────┤  │ Osztály:        [osztály]        │  │
│  │ Nemes Kinga  │ 07248945687 │  │ Irsz.,település:[irsz.][város  ] │  │
│  │ Cseke Dalma  │ 07337590148 │  │ Utca, házszám:  [utca, házszám ] │  │
│  │ ...          │ ...         │  └──────────────────────────────────┘  │
│  └──────────────┴─────────────┘                                        │  ← a mezők csak olvashatók
│  «Nemes Kinga adatai»                                                  │
│                                                                        │
└────────────────────────────────────────────────────────────────────────┘
```
<!-- pdf-svg-end -->

**Vezérlők:** a 6.1 vezérlői (a darabszám helyén az állapotot jelző `lblStatus`), és egy GroupBoxban az adatlap mezői:

| Példanév | Típus | Beállítás |
|---|---|---|
| `grpDetails` | GroupBox | Text: `Tanuló adatai` |
| `txtId`, `txtName`, `txtClass`, `txtZip`, `txtCity`, `txtStreet` | TextBox | ReadOnly: `True` |
| `dtpBirthDate` | DateTimePicker | Format: `Short`; Enabled: `False` |
| `lblStatus` | Label | Text: `Válassz települést!` |

**Adatfájl:** [`student_records.csv`](data/student_records.csv), mint a 6.1-ben.

> **Új elem: a kiválasztott sor és a hozzá tartozó objektum**
>
> - Ha a kijelölés megváltozik (egérrel vagy a nyílbillentyűkkel), a **`SelectionChanged`** esemény fut le. A kijelölt sor a `dgvStudents.SelectedRows[0]`, de csak akkor, ha a `SelectedRows.Count` nem nulla.
> - Melyik tanulóé a kijelölt sor? A sor sorszáma nem jó, mert a fejlécre kattintva a táblázat átrendeződik, a lista viszont nem. Ezért a sorhoz hozzákapcsoljuk magát az objektumot: minden sornak van egy **`Tag`** (címke) tulajdonsága, amibe bármit eltehetsz.
>
> ```csharp
> int index = dgvStudents.Rows.Add(student.Name, student.Id);   // az új sor indexe
> dgvStudents.Rows[index].Tag = student;
> ```
>
> - A kiválasztáskor a `Tag`-ből kapod vissza az objektumot. A `Tag` típusa `object?`, ezért mintaillesztéssel (`is`) ellenőrzöd, hogy tényleg `Student` van-e benne:
>
> ```csharp
> if (dgvStudents.SelectedRows.Count > 0 && dgvStudents.SelectedRows[0].Tag is Student student)
> {
>     ShowDetails(student);
> }
> else
> {
>     ClearDetails();
> }
> ```
>
> - **Vigyázz:** az első sor hozzáadásakor a táblázat rögtön ki is jelöli azt a sort, és lefut a `SelectionChanged`, még mielőtt a `Tag` értéket kapna. A sor tehát kijelöltnek látszik, az adatlap viszont üres. Ezért a feltöltés végén töröld a kijelölést: `dgvStudents.ClearSelection();`

> **Új elem: DateTimePicker**
>
> - Dátum bevitelére való: legördülő naptára van, ezért hibás dátumot nem lehet beírni. Az értéke a `Value`, a típusa `DateTime`: `dtpBirthDate.Value = student.BirthDate;`
> - Üres nem lehet, alapból a mai nap van benne. Csak olvasható beállítása sincs, ezért itt letiltjuk (`Enabled = False`).

**Működés:**

1. A betöltés és a település szerinti szűrés ugyanaz, mint a 6.1-ben, de minden sor `Tag`-jébe tedd bele a tanulót.
2. Egy sorra kattintva (vagy a nyilakkal rálépve) a tanuló minden adata megjelenik az adatlapon, a `lblStatus` pedig kiírja: `Nemes Kinga adatai`.
3. Új település választásakor nincs kijelölt sor, az adatlap üres, és az állapot: `4 tanuló. Kattints valamelyikre!`
4. Az adatlap kitöltése és törlése külön metódusban legyen (`ShowDetails`, `ClearDetails`), mert a 6.3-ban is kellenek.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| `Vác` | 4 sor, egyik sincs kijelölve, az adatlap üres |
| Rákattintasz: Nemes Kinga | `07248945687`, `2008. 11. 08.`, `12A`, `2600 Vác`, `Vasút sor 51.` |
| Lefelé nyíl | a következő tanuló adatai jelennek meg |
| Rákattintasz a *Név* fejlécre, aztán az első sorra | Cseke Dalma adatai (a rendezett táblázat első sora, nem a listáé) |
| `Érd` | az adatlap kiürül |

**Továbbfejlesztési lehetőségek:**

- Az adatlapon látsszon a tanuló életkora is. (Figyelj arra, volt-e már idén születésnapja.)
- Egy keresőmezőbe írt névrészletre a program az összes település tanulói között keressen (`Contains`, mint az 5.2-ben).

---

## 6.3 Tanulók adatainak kezelése

**Cél:** a 6.2 adatlapja szerkeszthető lesz: a módosított adat bekerül a listába, a táblázatba és a fájlba is.

**UI-vázlat:**

<!-- pdf-svg-begin: img/wf_student_editor.svg -->
```text
┌─ Tanulók adatainak kezelése ───────────────────────────────────────────┐
│                                                                        │
│  Település: [település     ▼]    ┌ Tanuló adatai ───────────────────┐  │
│                                  │ Azonosító:      [azonosító     ] │  │  ← alapból csak olvasható
│  ┌──────────────┬─────────────┐  │ Név:            [név           ] │  │
│  │ Név          │ Azonosító   │  │ Született:      [dátum        ▼] │  │
│  ├──────────────┼─────────────┤  │ Osztály:        [osztály]        │  │
│  │ Nemes Kinga  │ 07248945687 │  │ Irsz.,település:[irsz.][város  ] │  │
│  │ Cseke Dalma  │ 07337590148 │  │ Utca, házszám:  [utca, házszám ] │  │
│  │ ...          │ ...         │  │ [ ] az azonosító is változik     │  │
│  └──────────────┴─────────────┘  │       (Módosítás mentése)        │  │
│                                  └──────────────────────────────────┘  │
│  «Nemes Kinga adatai elmentve.»                                        │
│                                                                        │
└────────────────────────────────────────────────────────────────────────┘
```
<!-- pdf-svg-end -->

**Vezérlők:** a 6.2 vezérlői, ezekkel a változásokkal:

| Példanév | Típus | Beállítás |
|---|---|---|
| `txtName`, `txtClass`, `txtZip`, `txtCity`, `txtStreet` | TextBox | ReadOnly: `False` |
| `txtId` | TextBox | ReadOnly: `True` |
| `dtpBirthDate` | DateTimePicker | Enabled: `True` |
| `chkChangeId` | CheckBox | Text: `az azonosító is változik` |
| `btnSave` | Button | Text: `Módosítás mentése`; Enabled: `False` |

**Adatfájl:** [`student_records.csv`](data/student_records.csv), mint a 6.1-ben. A program ebbe ír vissza, ezért mielőtt kipróbálod, commitolj: így a *Git Changes* ablakban látod, mit írt át, és egy kattintással vissza is vonhatod.

> **Új elem: az objektum módosítása a listában**
>
> - A szerkesztett tanulót egy mezőben jegyezd meg: `private Student? current;`. A `SelectionChanged` állítja be, a mentés ebből dolgozik.
> - Az osztály **referencia típus**: a `current` nem másolat, hanem ugyanaz az objektum, ami a `students` listában van. Ha a `current.Name` értékét módosítod, a listában is módosult; nem kell kivenni és újra betenni:
>
> ```csharp
> current.Name = txtName.Text.Trim();
> ```
>
> - A táblázat erről nem tud, ezért mentés után újra fel kell töltened.

> **Új elem: csak számjegyek**
>
> - Az azonosító szöveg, de csak számjegyekből állhat. A sima `long.TryParse` nem elég, mert a `-7337590148` is szám, és pont 11 karakter. A `NumberStyles.None` azt jelenti: semmi más nem lehet benne, csak számjegy.
>
> ```csharp
> private static bool IsDigitsOnly(string text) =>
>     long.TryParse(text, NumberStyles.None, CultureInfo.InvariantCulture, out _);
> ```

**Működés:**

1. Az azonosító csak akkor írható, ha a felhasználó bepipálja az *az azonosító is változik* jelölőt. Más sor választásakor a pipa kikapcsol.
2. A *Módosítás mentése* gomb csak akkor aktív, ha van kiválasztott tanuló.
3. Mentés előtt ellenőrizd az adatokat, és az összes hibát egyetlen üzenetben sorold fel (mint az 5.3-ban):
   - az azonosító nem 11 számjegy: `Az azonosító 11 számjegy legyen!`;
   - az azonosító egy **másik** tanulóé: `Ez az azonosító már foglalt: Cseke Dalma.`;
   - üres a név vagy a település: `Add meg a nevet!`, `Add meg a települést!`;
   - az irányítószám nem 4 számjegy: `Az irányítószám 4 számjegy legyen!`;
   - vessző van valamelyik adatban: `Az adatokban nem lehet vessző!` (szétesne tőle a CSV-sor).
4. Ha nincs hiba: írd be a mezők tartalmát a `current` objektumba, és írd ki a teljes listát a fájlba, fejléccel, ugyanabban a formában, ahogy beolvastad (a dátum `yyyy-MM-dd`). Az objektumból fájlsort készítő metódus a `Student` osztályba való: `public string ToCsv()`.
5. Mentés után frissüljön a települések listája is (lehet, hogy új település jött, vagy egy régiből elköltözött az utolsó tanuló), a ComboBox álljon a mentett tanuló településére, és a tanuló maradjon kijelölve. Az állapot: `Nemes Kinga adatai elmentve.`

   Vigyázz: a ComboBox átállítása új kijelölést okoz, ettől a `current` is megváltozik. A mentett tanulót előbb tedd el egy lokális változóba.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Elindítod | a mentés gomb tiltva |
| `Vác`, Nemes Kinga, a név legyen `Nemes-Halász Kinga`, mentés | a táblázatban az új név, a sor kijelölve marad, `Nemes-Halász Kinga adatai elmentve.` |
| Megnyitod a `data\student_records.csv`-t | 37 sor, a tanuló sora ugyanott van, csak a neve más: `07248945687,Nemes-Halász Kinga,2008-11-08,…` |
| A települést átírod: `Pécs`, az irányítószámot: `7621`, mentés | a ComboBoxban `Pécs`, a táblázatban egyetlen tanuló |
| Visszaírod: `Vác`, `2600`, mentés | Vácon újra 4 tanuló, a `Pécs` eltűnt a listából |
| Bepipálod a jelölőt, azonosító: `123`, név: szóköz, irányítószám: `26a0`, utca: `Fő utca 3., 2. emelet`, mentés | egy üzenet négy hibával; a listában és a fájlban semmi nem változott |
| Azonosító: `07337590148`, minden más adat jó | `Ez az azonosító már foglalt: Cseke Dalma.` |
| Azonosító: `-7337590148` | `Az azonosító 11 számjegy legyen!` |
| Változtatás nélkül mentesz | nincs hiba (a saját azonosítója nem számít foglaltnak), a fájl tartalma ugyanaz |

**Továbbfejlesztési lehetőségek:**

- *Új tanuló* és *Tanuló törlése* gomb. A törlés előtt kérdezzen rá a program (Igen/Nem).
- Ha a felhasználó módosított valamit, de mentés nélkül másik sorra kattint, a program figyelmeztesse. (Hasonlítsd össze a mezőket a `current` adataival.)
- Az osztály formáját is ellenőrizd: egy szám 9 és 12 között, utána egy nagybetű.

---

## 6.4 Fakultáció

**Cél:** a tanulók tantárgyakat választanak, és mindegyikből van egy osztályzatuk. Ugyanazt a listát két táblázat mutatja: az egyik tantárgy, a másik tanuló szerint szűrve. Az osztályzat közvetlenül a táblázat cellájában módosítható.

**UI-vázlat:**

<!-- pdf-svg-begin: img/wf_electives.svg -->
```text
┌─ Fakultáció ─────────────────────────────────────────────────────────┐
│                                                                      │
│ ┌ Tantárgy szerint ──────────────┐ ┌ Tanuló szerint ───────────────┐ │
│ │ [tantárgy                   ▼] │ │ [tanuló                    ▼] │ │
│ │ ┌─────────────────┬──────────┐ │ │ ┌────────────────┬──────────┐ │ │
│ │ │ Tanuló          │Osztályzat│ │ │ │ Tantárgy       │Osztályzat│ │ │
│ │ ├─────────────────┼──────────┤ │ │ ├────────────────┼──────────┤ │ │
│ │ │ Hegedűs Ilona   │ 2        │ │ │ │ matematika     │ 2        │ │ │  ← csak a bal oldali osztályzat szerkeszthető
│ │ │ Halmos Miklós   │ 4        │ │ │ │ történelem     │ 3        │ │ │
│ │ │ ...             │ ...      │ │ │ │ ...            │ ...      │ │ │
│ │ └─────────────────┴──────────┘ │ │ └────────────────┴──────────┘ │ │
│ └────────────────────────────────┘ └───────────────────────────────┘ │
│ ┌ Új jelentkezés ──────────────────────────────────────────────────┐ │
│ │ Név: [név       ]  Tantárgy: [tantárgy ▼]  Osztályzat: [5 ▲▼]    │ │
│ │                                                       (Rögzít)   │ │
│ └──────────────────────────────────────────────────────────────────┘ │
│ «állapot»                                                            │
│                                                                      │
└──────────────────────────────────────────────────────────────────────┘
```
<!-- pdf-svg-end -->

**Vezérlők:**

| Példanév | Típus | Beállítás |
|---|---|---|
| `FrmElectives` | Form | Text: `Fakultáció`; AcceptButton: `btnAdd` |
| `cmbSubject`, `cmbStudent` | ComboBox | DropDownStyle: `DropDownList`; Sorted: `True` |
| `dgvBySubject` | DataGridView | oszlopok: `colStudent` (`Tanuló`, **ReadOnly: `True`**), `colGrade` (`Osztályzat`); **ReadOnly: `False`**, SelectionMode: `CellSelect`, a többi, mint a 6.1-ben |
| `dgvByStudent` | DataGridView | oszlopok: `colSubject` (`Tantárgy`), `colSubjectGrade` (`Osztályzat`); minden, mint a 6.1-ben |
| `txtNewName` | TextBox | |
| `cmbNewSubject` | ComboBox | Sorted: `True`; DropDownStyle: `DropDown` (új tantárgyat is be lehet írni) |
| `nudNewGrade` | NumericUpDown | Minimum: `1`, Maximum: `5`, Value: `5` |
| `btnAdd` | Button | Text: `Rögzít` |
| `lblStatus` | Label | Text: üres |

**Adatfájl:** [`electives.csv`](data/electives.csv) (UTF-8, fejléccel, `,` elválasztóval): `name,subject,grade`, 25 jelentkezés, 14 tanuló, 5 tantárgy.

> **Új elem: szerkesztés a cellában**
>
> - Ha a táblázat `ReadOnly` értéke `False`, a cellába kattintva és gépelve (vagy F2-vel) átírható a tartalma. Az oszlopoknak külön is van `ReadOnly` tulajdonsága (*Edit Columns…*), így marad a név védett.
> - A felhasználó az **Enter**rel, vagy egy másik helyre kattintva fejezi be a szerkesztést, az **Esc** visszaállítja a régi értéket. Két esemény kell hozzá:
>   - **`CellValidating`**: a cella elhagyása előtt. Itt ellenőrizd a beírt szöveget (`e.FormattedValue`); ha hibás, az `e.Cancel = true;` nem engedi tovább a felhasználót.
>   - **`CellEndEdit`**: a sikeres szerkesztés után. Itt írd be az új értéket az objektumba.
>
> ```csharp
> private void DgvBySubject_CellValidating(object? sender, DataGridViewCellValidatingEventArgs e)
> {
>     if (e.ColumnIndex != colGrade.Index)
>     {
>         return;   // a másik oszloppal nincs dolgunk
>     }
>     if (!int.TryParse(e.FormattedValue?.ToString(), out int grade) || grade < 1 || grade > 5)
>     {
>         e.Cancel = true;
>         lblStatus.Text = "Az osztályzat 1 és 5 közötti egész szám. (Esc: a régi érték marad.)";
>     }
> }
> ```
>
> - Amíg a cella hibás, a felhasználó más mezőbe sem tud lépni, és az ablakot sem tudja bezárni. Ezért mindig írd ki, mi a baj, és hogyan lehet visszalépni. Itt az állapotsor jobb, mint az üzenetablak: minden kilépési kísérletnél felugrana.
> - Az oszlop alapból nem tudja, hogy számok vannak benne: szerkesztés után a cella értéke **szöveg** lenne (`"4"`), a többié szám, és ekkor a fejlécre kattintva a rendezés hibával leáll. Add meg az oszlop típusát a konstruktorban, az `InitializeComponent();` után:
>
> ```csharp
> colGrade.ValueType = typeof(int);
> ```

**Működés:**

1. Írj egy `Elective` osztályt (`Name`, `Subject`, `Grade`). Induláskor töltsd be a fájlt egy listába, és töltsd fel a három ComboBoxot (minden érték csak egyszer).
2. Bal oldalt a kiválasztott tantárgy jelentkezői láthatók az osztályzatukkal, jobb oldalt a kiválasztott tanuló tantárgyai. Mindkét táblázat ugyanabból a listából dolgozik.
3. A bal oldali táblázatban az osztályzat átírható. Csak 1 és 5 közötti egész szám fogadható el. Sikeres módosításkor a listában lévő objektum is változik (a sor `Tag`-jéből tudod, melyik), a fájl mentődik, és **frissül a jobb oldali táblázat** is. Az állapot: `Hegedűs Ilona, matematika: 3`.
4. *Rögzít*: ha a név vagy a tantárgy üres, ha vessző van bennük (mint a 6.3-ban: szétesne tőle a CSV-sor, és a program a következő induláskor kivétellel állna le), vagy ha a tanuló erre a tantárgyra már jelentkezett, hibaüzenet. Különben az új jelentkezés bekerül a listába és a fájlba, az új név vagy tantárgy a ComboBoxokba is, és mindkét táblázat frissül. A már kiválasztott tantárgy és tanuló kiválasztva marad.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Tantárgy: `matematika` | 3 sor: Hegedűs Ilona 2, Halmos Miklós 4, Nemes Kinga 5 |
| Tanuló: `Hegedűs Ilona` | 3 sor: matematika 2, történelem 3, informatika 5 |
| Bal oldalt Ilona osztályzata: `7`, Enter | a cella szerkesztésben marad, megjelenik a hibaüzenet az állapotban |
| Most egy másik mezőbe kattintasz, vagy az ablakot zárnád be | egyik sem megy |
| Esc | újra `2` |
| `x`, Enter | ugyanaz a hibaüzenet |
| `3`, Enter | jobb oldalt a matematika is `3`, a fájlban `Hegedűs Ilona,matematika,3` |
| Rákattintasz a bal oldali *Osztályzat* fejlécre | rendez, nincs hibaüzenet |
| Rögzíted: `Vadas Csongor`, `kémia`, 4 | a tantárgyak között ott a `kémia`, a tanulók között `Vadas Csongor` |
| Rögzítenéd: `Kiss, Béla`, `kémia`, 3 | `A névben és a tantárgyban nem lehet vessző!`, a fájl nem változik |
| Az előző jelentkezést (`Vadas Csongor`, `kémia`) még egyszer | `Vadas Csongor már jelentkezett erre: kémia.` |

**Továbbfejlesztési lehetőségek:**

- A jobb oldali táblázatban is lehessen osztályzatot módosítani, és frissüljön tőle a bal oldali.
- Az oszlop típusa lehet `DataGridViewComboBoxColumn` is (*Edit Columns… → ColumnType*), 1-től 5-ig az elemeivel. Így a felhasználó csak jó értéket választhat, és nem kell ellenőrizni. Próbáld ki, melyik a kényelmesebb, ha sok jegyet kell beírni.
- Mindkét táblázat alatt jelenjen meg az átlag.

---

## 6.5 Európa országai

**Cél:** Európa országainak adatai táblázatban, kereséssel és szűréssel. A táblázatot most nem te töltöd fel soronként, hanem megkapja a listát, és mindent magától megjelenít.

**UI-vázlat:**

<!-- pdf-svg-begin: img/wf_countries.svg -->
```text
┌─ Európa országai ────────────────────────────────────────────────────┐
│                                                                      │
│ Keresés: [ország vagy főváros részlete] [ ] csak EU-tagok   (Keres)  │  ← Panel, Dock = Top
├────────────────┬──────────────┬──────────────┬──────────────┬────────┤
│ Ország         │ Főváros      │ Terület (km²)│ Lakosság (fő)│ EU-tag │
├────────────────┼──────────────┼──────────────┼──────────────┼────────┤
│ Albánia        │ Tirana       │       28 748 │    2 794 000 │  [ ]   │
│ Andorra        │ Andorra la … │          468 │       80 000 │  [ ]   │  ← DataGridView, Dock = Fill
│ Ausztria       │ Bécs         │       83 878 │    9 155 000 │  [x]   │
│ ...            │ ...          │          ... │          ... │  ...   │
├────────────────┴──────────────┴──────────────┴──────────────┴────────┤
│ «45 ország, összesen 605 024 764 lakos»                              │  ← Label, Dock = Bottom
└──────────────────────────────────────────────────────────────────────┘
```
<!-- pdf-svg-end -->

**Vezérlők:** az elrendezés ugyanaz, mint az 5.2-ben: Panel fent, állapotsor lent, közte a táblázat.

| Példanév | Típus | Beállítás |
|---|---|---|
| `FrmCountries` | Form | Text: `Európa országai`; AcceptButton: `btnSearch`; MinimumSize: kódból |
| `pnlSearch` | Panel | Dock: `Top`; Height: `46` |
| `txtSearch` | TextBox | a Panelen; PlaceholderText: `ország vagy főváros részlete`; Anchor: `Top, Left, Right` |
| `chkEuOnly` | CheckBox | a Panelen; Text: `csak EU-tagok`; Anchor: `Top, Right` |
| `btnSearch` | Button | a Panelen; Text: `Keres`; Anchor: `Top, Right` |
| `dgvCountries` | DataGridView | Dock: `Fill`; **oszlopot ne adj hozzá**; ReadOnly: `False`, a többi, mint a 6.1-ben |
| `lblSummary` | Label | Dock: `Bottom`; AutoSize: `False`; Height: `26`; BorderStyle: `FixedSingle` |

**Adatfájl:** [`countries.csv`](data/countries.csv) (UTF-8, fejléccel, `,` elválasztóval), 45 ország. Oszlopok: `name`, `capital`, `area` (km², tizedesponttal), `population`, `eu_member` (`true` vagy `false`). Az Ázsiába is átnyúló országok (például Oroszország és Törökország) nincsenek benne, az EU-tag Ciprus igen.

> **Új elem: adatkötés a `DataSource` tulajdonsággal**
>
> - A táblázat egy teljes listát is megkaphat: `dgvCountries.DataSource = countries;`. Ilyenkor a `Country` osztály minden nyilvános **tulajdonságából** (property) magától oszlop lesz, minden objektumból sor. A `bool` típusú tulajdonság oszlopa jelölőnégyzet. (A sima mezőkből, `public string Name;`, nem lesz oszlop.)
> - Az oszlop neve a tulajdonság neve lesz, a fejléce is az. A magyar fejlécet és a számformátumot az első `DataSource` után állítod be; ha később új listát adsz a táblázatnak, a beállítások megmaradnak:
>
> ```csharp
> dgvCountries.Columns["Population"]!.HeaderText = "Lakosság (fő)";
> dgvCountries.Columns["Population"]!.DefaultCellStyle.Format = "N0";
> dgvCountries.Columns["Population"]!.DefaultCellStyle.Alignment = DataGridViewContentAlignment.MiddleRight;
> ```
>
> - Az `N0` ezres tagolású egész számot jelent: `9 585 000`. A területnél a `#,0.##` formátum kell, mert a Vatikán területe `0,49` km².
> - **Szűrésnél** ne a táblázat sorait töröld: gyűjtsd a megfelelő országokat egy új `List<Country>`-ba, és azt add a táblázatnak. Az objektumok ugyanazok maradnak, csak egy másik lista mutat rájuk.
> - A sorhoz tartozó objektum a sor `DataBoundItem` tulajdonsága, `Tag` nem kell.
> - A sima `List<T>`-hez kötött táblázat a fejlécre kattintva **nem rendez**.

> **Új elem: szerkesztés adatkötéssel, `DataError`**
>
> - Adatkötésnél a cellába írt új érték magától bekerül az objektum tulajdonságába, nem kell hozzá `CellEndEdit`. Mentés bezáráskor, a listából, mint a 4.1-ben.
> - Ha a beírt szöveg nem alakítható a tulajdonság típusára (például `sok` a lakosságnál), a **`DataError`** esemény fut le. Ha nem iratkozol fel rá, a felhasználó egy hosszú, angol nyelvű hibaablakot kap. Ezért kezeld, és írd ki érthetően, mi a baj.

**Működés:**

1. Írj egy `Country` osztályt (`Name`, `Capital`, `Area`: `double`, `Population`: `int`, `IsEuMember`: `bool`). A `true` és `false` szövegből a `bool.Parse` készít logikai értéket.
2. Induláskor töltsd be a fájlt, és add a listát a táblázatnak. A fejlécek legyenek magyarul, a számok ezres tagolással, jobbra igazítva.
3. *Keres* (vagy Enter): azok az országok látsszanak, amelyeknek a nevében **vagy** a fővárosában benne van a keresett részlet, kis- és nagybetűtől függetlenül. Ha a *csak EU-tagok* be van pipálva, ezek közül csak az EU-tagok. A pipa átkapcsolása rögtön frissíti a táblázatot.
4. Az állapotsor mindig a **látható** országok számát és összlakosságát írja ki. (Az összeg tárolására `long` való.)
5. A név, a főváros és a terület oszlopa csak olvasható, a lakosság és az EU-tagság módosítható. Módosítás után az állapotsor is frissül. Bezáráskor a **teljes** lista mentődik, nem csak a szűrt.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Elindítod | 45 sor, `45 ország, összesen 605 024 764 lakos` |
| Megkeresed Magyarország sorát | Budapest, `93 025`, `9 585 000`, bepipálva |
| *csak EU-tagok* | `27 ország, összesen 452 244 000 lakos` |
| A pipát kiveszed, keresés: `buk` | 1 találat (Románia, a fővárosa miatt) |
| Keresés: `BUDA` | 1 találat (Magyarország) |
| Keresés: `xyz` | üres táblázat, `0 ország, összesen 0 lakos` |
| Kiüríted a keresőt, Magyarország lakossága: `sok`, Enter | érthető hibaüzenet az állapotsorban, Esc után a régi érték |
| Magyarország lakossága: `9600000`, Enter | `9 600 000`, az összlakosság `605 039 764` |
| Bepipálod a *csak EU-tagok*-at, bezárod, megnyitod a fájlt | mind a 45 ország benne van, Magyarországnál `9600000`, a Vatikánnál `0.49` (pont!) |

**Továbbfejlesztési lehetőségek:**

- Negatív lakosságot most elfogad a program. Javítsd a 6.4-ben tanult `CellValidating` eseménnyel.
- Legyen új oszlop a népsűrűséggel (fő/km²). Nem kell hozzá új adat: írj a `Country` osztályba egy csak olvasható tulajdonságot: `public double Density => Population / Area;`. A táblázat ebből is oszlopot készít.
- Rendezés: egy ComboBoxban válassza ki a felhasználó, mi szerint rendezzen a program (név, terület, lakosság). A listát rendezd (`List<T>.Sort`), aztán add újra a táblázatnak.

---

# 07 – Idő, csúszka, kép: Timer, TrackBar, PictureBox

| | |
|---|---|
| **Témakör** | érték beállítása csúszkával: TrackBar; kép megjelenítése: PictureBox; ismétlődő művelet: Timer; időmérés: Stopwatch; hátralévő idő: ProgressBar |
| **Előfeltétel** | CLI-ben: szövegfájl olvasása (`StreamReader`) [C# 9.1](https://github.com/JuhaszZoltan/CSharpConsole2026/releases/latest) · [Learn](https://learn.microsoft.com/troubleshoot/developer/visualstudio/csharp/language-compilers/read-write-text-file); osztály (`class`, konstruktor, tulajdonságok) [C# 8.1–8.3](https://github.com/JuhaszZoltan/CSharpConsole2026/releases/latest) · [Learn](https://learn.microsoft.com/dotnet/csharp/fundamentals/types/classes); lista (`List<T>`) [C# 3.2, 8.5](https://github.com/JuhaszZoltan/CSharpConsole2026/releases/latest) · [Learn](https://learn.microsoft.com/dotnet/csharp/tour-of-csharp/tutorials/list-collection); véletlenszám (`Random`) [C# 2.5](https://github.com/JuhaszZoltan/CSharpConsole2026/releases/latest) · [Learn](https://learn.microsoft.com/dotnet/fundamentals/runtime-libraries/system-random); időtartam (`TimeSpan`) [C# 9.5, 9.8](https://github.com/JuhaszZoltan/CSharpConsole2026/releases/latest) · [Learn](https://learn.microsoft.com/dotnet/api/system.timespan) |
| **Becsült idő** | kb. 8 tanóra |

Eddig minden akkor történt, amikor a felhasználó csinált valamit: kattintott, gépelt, kiválasztott. Ebben a fejezetben a programod **magától is** csinál valamit: másodpercenként frissít egy kijelzést, arrébb tesz egy gombot, vagy lezár egy kérdést, mert letelt az idő.

Ehhez nem kell ciklus. Egy `while (true)` az eseménykezelőben lefagyasztaná az ablakot: amíg a metódusod fut, a program nem rajzol, és a kattintásokra sem válaszol. A **Timer** ehelyett megadott időközönként eseményt küld, te pedig egy rövid eseménykezelőben megteszed a következő lépést.

---

## 7.1 Színkeverő

**Cél:** három csúszkával kevered ki a színt pirosból, zöldből és kékből, a negyedikkel a színminta méretét állítod. A szín kódja is megjelenik, úgy, ahogy egy weblap stíluslapjába beírnád.

**UI-vázlat:**

<!-- pdf-svg-begin: img/wf_color_mixer.svg -->
```text
┌─ Színkeverő ─────────────────────────────────────────────────────┐
│                                                                  │
│  Piros:  ──▼─────────────────────  «30»        ┌──────────────┐  │
│  Zöld:   ────────────▼───────────  «144»       │              │  │  ← Panel, a háttere a kevert szín
│  Kék:    ───────────────────────▼  «255»       │              │  │
│  Méret:  ───────────▼────────────  «120 px»    └──────────────┘  │
│                                                «#1E90FF»         │
│                                                                  │
└──────────────────────────────────────────────────────────────────┘
```
<!-- pdf-svg-end -->

**Vezérlők:**

| Példanév | Típus | Beállítás |
|---|---|---|
| `FrmColorMixer` | Form | Text: `Színkeverő` |
| `trkRed`, `trkGreen`, `trkBlue` | TrackBar | Minimum: `0`, Maximum: `255`, TickFrequency és LargeChange: `16`; Value: `30`, `144`, `255` |
| `trkSize` | TrackBar | Minimum: `50`, Maximum: `200`, TickFrequency és LargeChange: `10`; Value: `120` |
| `lblRed`, `lblGreen`, `lblBlue`, `lblSize` | Label | a csúszkák mellett, az aktuális érték |
| `pnlColor` | Panel | Size: `120; 120`; BorderStyle: `FixedSingle`; jobbra és lefelé legyen hely 200 pixelig |
| `lblCode` | Label | a színminta legnagyobb mérete alatt |

> **Új elem: TrackBar**
>
> - A TrackBar egy csúszka: a felhasználó a `Minimum` és a `Maximum` közötti egész számot állít be vele, ez a `Value`. A Maximumot állítsd be előbb, mert a Value nem lehet nagyobb nála.
> - Egérrel húzható, de billentyűzettel is kezelhető: a nyilak a `SmallChange`, a PageUp és a PageDown a `LargeChange` értékével mozdítja. A `TickFrequency` a skála beosztása.
> - Az eseménye a **`ValueChanged`**: minden elmozdításkor lefut, húzás közben folyamatosan, és akkor is, ha kódból állítod át az értéket.
> - Mind a négy csúszka ugyanazt a frissítést kéri, ezért elég egyetlen metódus, ami az **összes** csúszkából kiolvassa az értéket, és mindent újra beállít. Így nem kell azzal foglalkoznod, melyik mozdult el.
> - A színkód tizenhatos számrendszerben írja le a három összetevőt, mindegyiket két jeggyel. Az `X2` formátum éppen ezt csinálja:
>
> ```csharp
> int value = 30;
> string hex = $"{value:X2}";     // "1E"
> ```

**Működés:**

1. Írj egy `ShowColor` metódust: a három csúszkából `Color.FromArgb(…)` színt készít, és ez lesz a Panel háttere. Kiírja a csúszkák értékét, a méretet (`120 px`) és a színkódot (`#1E90FF`).
2. A méretcsúszka a Panel méretét állítja: `pnlColor.Size = new Size(…, …);`, a szélesség és a magasság mindig egyenlő.
3. A metódust mind a négy csúszka `ValueChanged` eseménye hívja meg. Hívd meg a konstruktorban is, hogy induláskor már jó értékek látszódjanak.

**Ellenőrizd:**

| Piros | Zöld | Kék | Elvárt szín | Elvárt kód |
|---|---|---|---|---|
| 30 | 144 | 255 | kék (induláskor) | `#1E90FF` |
| 255 | 165 | 0 | narancssárga | `#FFA500` |
| 0 | 0 | 0 | fekete | `#000000` |
| 255 | 255 | 255 | fehér | `#FFFFFF` |

Próbáld ki a méretcsúszka két végét is: 50-nél és 200-nál se lógjon a színminta másik vezérlőre.

**Továbbfejlesztési lehetőségek:**

- *Másol* gomb: a színkód a vágólapra kerül (`Clipboard.SetText(lblCode.Text);`).
- *Véletlen szín* gomb. Figyeld meg, hogy elég a csúszkák értékét átállítani: a többi magától frissül.
- A felhasználó a kódot is beírhassa egy TextBoxba, és a csúszkák álljanak be hozzá. A `Convert.ToInt32("1E", 16)` a tizenhatos számrendszerből alakít át.

---

## 7.2 Smiley

**Cél:** egy smiley, ami kacsint, ha ráviszed az egeret, és elugrik, ha rákattintasz. Nevet is adhatsz neki.

**UI-vázlat:**

<!-- pdf-svg-begin: img/wf_smiley.svg -->
```text
┌─ Smiley ─────────────────────────────────────┐
│                                              │
│  A smiley neve: [név                  ]      │
│  ┌────────────────────────────────────────┐  │
│  │                                        │  │  ← Panel: ezen belül ugrál
│  │                .-""""-.                │  │
│  │               /  o  o  \               │  │  ← PictureBox
│  │               \  \__/  /               │  │
│  │                '-....-'                │  │
│  │                                        │  │
│  └────────────────────────────────────────┘  │
│                                              │
└──────────────────────────────────────────────┘
```
<!-- pdf-svg-end -->

**Vezérlők:**

| Példanév | Típus | Beállítás |
|---|---|---|
| `FrmSmiley` | Form | Text: `Smiley` |
| `txtName` | TextBox | |
| `pnlField` | Panel | kb. 420 × 310 pixel; BorderStyle: `FixedSingle` |
| `picSmiley` | PictureBox | a Panelen; Size: `100; 100`; SizeMode: `Zoom` |

**Adatfájl:** [`smiley_open.png`](data/smiley_open.png) és [`smiley_wink.png`](data/smiley_wink.png), átlátszó hátterű képek. Másold őket a projekt `data` mappájába.

> **Új elem: PictureBox**
>
> - A PictureBox képet mutat, ez az `Image` tulajdonsága. A képet fájlból is betöltheted:
>
> ```csharp
> private readonly Image openImage = Image.FromFile(OpenFileName);
> ```
>
> - A két képet **egyszer** töltsd be, mezőbe, induláskor. Utána csak a `picSmiley.Image` értékét cseréled a kettő között. Ha minden egérmozdulatnál a fájlból olvasnád, az lassú és pazarló lenne.
> - A `SizeMode` mondja meg, hogyan fér el a kép: a `Zoom` a vezérlő méretére kicsinyíti vagy nagyítja, és az arányait megtartja. Az alapértelmezett `Normal` a bal felső sarokból kiindulva levágja, ami nem fér ki.
> - Az egéreseményei ugyanazok, mint a gombnak (1.2): `MouseEnter`, `MouseLeave`, `Click`.
> - Ha a kép nincs a megadott helyen, az `Image.FromFile` kivételt dob. Amíg a program fut, a képfájl foglalt: nem lehet törölni vagy átnevezni.

> **Új elem: vezérlő mozgatása**
>
> A vezérlő helye a `Location`: a bal felső sarkának távolsága annak a **bal felső sarkától, amin van** (itt a Panelétől). Új helyet így adsz neki:
>
> ```csharp
> picSmiley.Location = new Point(x, y);
> ```
>
> Hogy ne lógjon ki, `x` legfeljebb a Panel belső szélessége (`pnlField.ClientSize.Width`) mínusz a kép szélessége lehet, `y` ugyanígy a magassággal.

**Működés:**

1. Induláskor a smiley szeme nyitva van.
2. Ha az egér **ráér**, kacsint. Ha **elhagyja**, újra kinyitja a szemét.
3. **Kattintásra** véletlen helyre ugrik a Panelen belül, és sosem lóg ki belőle.
4. Ha a TextBoxban van név, a háttere világoszöld, és a címsor `Smiley: Berci`. Ha üres, vagy csak szóköz van benne, a háttere fehér, a címsor `Smiley`.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Ráviszed az egeret a smiley-ra, aztán elviszed róla | kacsint, majd kinyitja a szemét |
| Rákattintasz | elugrik, és kinyitja a szemét, mert az egér már nincs rajta; ha véletlenül megint az egér alá ugrott (nagyjából minden kilencedik kattintásnál), tovább kacsint, ez is jó |
| Legalább húszszor rákattintasz | egyszer sem lóg ki a Panelből |
| A névhez beírod: `Berci` | világoszöld háttér, `Smiley: Berci` |
| Kitörlöd a nevet | fehér háttér, `Smiley` |

**Továbbfejlesztési lehetőségek:**

- Rajzolj egy harmadik képet (például meglepett arcot), és jelenjen meg arra az időre, amíg az egérgomb le van nyomva (`MouseDown`, `MouseUp`).
- A Form `KeyDown` eseményével a nyilakkal is lehessen mozgatni a smiley-t. Előbb állítsd a Form `KeyPreview` tulajdonságát `True`-ra. Ügyelj rá, hogy a Panel szélén megálljon.

---

## 7.3 Stopper

**Cél:** egy stopper indítással, megállítással, nullázással és részidőkkel. Kiderül, mi a különbség aközött, hogy a program **mikor frissíti** a kijelzőt, és hogy **mennyi idő telt el**.

**UI-vázlat:**

<!-- pdf-svg-begin: img/wf_stopwatch.svg -->
```text
┌─ Stopper ────────────────────────────┐
│                                      │
│              «00:07.3»               │
│                                      │
│  (Megállít)  (Részidő)   (Nulláz)    │
│  ┌────────────────────────────────┐  │
│  │ 2. részidő: 00:05.8            │  │  ← a legutóbbi van legfelül
│  │ 1. részidő: 00:02.4            │  │
│  │                                │  │
│  └────────────────────────────────┘  │
│                                      │
└──────────────────────────────────────┘
```
<!-- pdf-svg-end -->

**Vezérlők:**

| Példanév | Típus | Beállítás |
|---|---|---|
| `FrmStopwatch` | Form | Text: `Stopper` |
| `lblTime` | Label | Text: `00:00.0`; nagy betű (pl. 28 pt); AutoSize: `False`; TextAlign: `MiddleCenter` |
| `btnStartStop` | Button | Text: `Indít` |
| `btnLap` | Button | Text: `Részidő`; Enabled: `False` |
| `btnReset` | Button | Text: `Nulláz` |
| `lstLaps` | ListBox | |
| `tmrRefresh` | Timer | Interval: `100` |

> **Új elem: Timer**
>
> - A Timer (*Toolbox → Components*) nem látszik az ablakon, ezért a designerben az ablak **alatti** sávba kerül. Ott kattints rá, ha a tulajdonságait állítanád.
> - Az `Interval` ezredmásodpercben adja meg, milyen gyakran fusson le a **`Tick`** eseménye. Az 1000 egy másodperc. A 0 hibát okoz.
> - A `Start()` és a `Stop()` ugyanaz, mint az `Enabled` tulajdonság `true` és `false` értéke. Alapból áll.
> - A Tick ugyanolyan esemény, mint a Click: akkor fut le, amikor a program éppen nem csinál mást. Ezért legyen **rövid**, és ne várakozz benne (`Thread.Sleep`), mert addig az egész ablak áll.

> **Új elem: időmérés Stopwatch-csal**
>
> A Timer nem óra. Ha a program éppen foglalt, a közben esedékes Tickek **elvesznek**, és egyébként is csak nagyjából tartják az időközt (a dokumentáció szerint kb. 55 ezredmásodperces pontossággal). Ha a Tickeket számolnád, a stoppered késne. Az eltelt időt a `Stopwatch` méri pontosan, a Timer csak a kijelzőt frissíti:
>
> ```csharp
> private readonly Stopwatch stopwatch = new();   // a fájl elejére: using System.Diagnostics;
>
> private void TmrRefresh_Tick(object? sender, EventArgs e)
> {
>     lblTime.Text = stopwatch.Elapsed.ToString("mm\\:ss\\.f");
> }
> ```
>
> A `Start()` folytatja a mérést, a `Stop()` megállítja, a `Reset()` megállítja és nullázza, a `Restart()` nullázza és elindítja. Az `IsRunning` mutatja, hogy jár-e. Az `Elapsed` típusa `TimeSpan`; a formátumban a kettőspont és a pont elé `\\` kell.

**Működés:**

1. *Indít*: a stopper elindul, a gomb felirata `Megállít` lesz. Újabb kattintásra megáll, a felirat újra `Indít`. Ha megint elindítod, onnan **folytatja**, ahol megállt.
2. *Részidő*: az addig eltelt idő bekerül a lista **elejére**: `lstLaps.Items.Insert(0, …)`. Csak akkor kattintható, amikor a stopper jár.
3. *Nulláz*: megállítja a stoppert, a kijelző `00:00.0`, a lista kiürül.
4. Amíg a stopper áll, a Timer se járjon. A gombok állapotát és a kijelzőt egyetlen metódus állítsa be a `stopwatch.IsRunning` alapján.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Elindítod, és a telefonod stopperével együtt méred az 1 percet | a kettő egyezik |
| Megállítod, vársz 5 másodpercet, újra elindítod | onnan folytatja, ahol megállt, az 5 másodperc nincs benne |
| Két részidő, majd *Megállít* | a 2. részidő van felül, a *Részidő* gomb szürke |
| *Nulláz*, miközben jár | megáll, `00:00.0`, üres lista, a felirat `Indít` |

Próbáld ki azt is, mi történne, ha a Tickeket számolnád: egy `int ticks` mezőt növelj a Tickben, és írd ki a címsorba a tizedrészét. Pár perc alatt látszik az eltérés.

**Továbbfejlesztési lehetőségek:**

- A részidő mellett az is jelenjen meg, mennyi telt el az előző részidő óta.
- Visszaszámláló: a felhasználó NumericUpDown-ban megadja a perceket, a kijelző visszafelé számol, a végén üzenetablak jelzi, hogy lejárt.
- Egy óra fölött a kijelző újra nulláról indulna, mert a formátumban nincs óra. Oldd meg!

---

## 7.4 Ugráló gomb

**Cél:** játék. A gomb véletlen helyekre ugrik, és 30 másodperced van, hogy minél többször elkapd. A sebességet csúszkával állítod.

**UI-vázlat:**

<!-- pdf-svg-begin: img/wf_jumping_button.svg -->
```text
┌─ Ugráló gomb – találat: 3, hátravan: 21 mp ──────┐
│                                                  │
│  Sebesség: ─────▼───────────      (  Új játék  ) │
│  [██████████████████████████████░░░░░░░░░░░░░░]  │  ← ProgressBar: a hátralévő idő
│  ┌────────────────────────────────────────────┐  │
│  │                                            │  │
│  │                                            │  │
│  │                         (Kapj el!)         │  │
│  │                                            │  │
│  └────────────────────────────────────────────┘  │
│                                                  │
└──────────────────────────────────────────────────┘
```
<!-- pdf-svg-end -->

**Vezérlők:**

| Példanév | Típus | Beállítás |
|---|---|---|
| `FrmJumpingButton` | Form | Text: `Ugráló gomb` |
| `trkSpeed` | TrackBar | Minimum: `1`, Maximum: `10`, Value: `4` |
| `btnStart` | Button | Text: `Új játék` |
| `prgTimeLeft` | ProgressBar | Maximum: `30`, Value: `30` |
| `pnlField` | Panel | kb. 520 × 320 pixel; BorderStyle: `FixedSingle` |
| `btnTarget` | Button | a Panelen; Text: `Kapj el!`; Enabled: `False`; TabStop: `False` |
| `tmrJump` | Timer | ezzel ugrik a gomb; az Intervalt kódból kapja |
| `tmrGame` | Timer | Interval: `1000`; ezzel fogy az idő |

> **Új elem: ProgressBar, és két Timer egyszerre**
>
> - A ProgressBar egy sáv, ami a `Value` arányában van kitöltve a `Minimum` és a `Maximum` között. A felhasználó nem tudja átállítani. Ha a Value kilépne a két határ közül, kivételt kapsz.
> - Egy ablakon több Timer is járhat, mindegyik a saját tempójában. Itt az egyik a gombot mozgatja, a másik másodpercenként csökkenti a hátralévő időt. (Egy játékban a másodpercenkénti számolás elég pontos. Ha pontos idő kell, ott a Stopwatch, 7.3.)
> - Az `Interval` futás közben is átállítható, a változás azonnal érvényes.

> **Vigyázz: előbb állítsd le a Timert, aztán nyiss üzenetablakot!**
>
> A MessageBox megállítja a metódusodat, de a Timerek közben **tovább járnak**. Ha a végén előbb jön az üzenet és csak utána a `Stop()`, a következő Tick is a játék végét látja, és újabb üzenetablakot nyit, majd megint egyet. Ezért a `Stop()` mindig az üzenetablak elé kerüljön.

**Működés:**

1. *Új játék*: a találatok száma 0, a hátralévő idő 30 másodperc, elindul a két Timer. A `btnTarget` kattintható lesz, az *Új játék* gomb pedig a játék végéig nem.
2. A gomb minden `tmrJump`-Tickre véletlen helyre ugrik a Panelen belül (mint a smiley a 7.2-ben).
3. A csúszka 1-es állásában másodpercenként egyet ugrik, a 10-esben tízet. Az ugrások közötti idő: `1100 - trkSpeed.Value * 100` ezredmásodperc. Játék közben is átállítható.
4. Minden találat egy pont, és a gomb azonnal elugrik. A találathoz a gomb **`MouseDown`** eseményét használd, ne a Clicket. (Egy gomb Clickje a szóköz lenyomására is lefut: aki egyszer elkapta a gombot, utána a szóközt nyomkodva gyűjthetné a pontokat.)
5. A címsorban mindig látszódjon az állás: `Ugráló gomb – találat: 3, hátravan: 21 mp`.
6. Ha lejárt az idő, mindkét Timer megáll, a gombok visszaállnak, és üzenetablak jelenik meg: `Lejárt az idő! Találatok száma: 3`.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Indítás előtt a *Kapj el!* gombra kattintasz | nem kattintható |
| Elkapod a gombot | `találat: 1`, és a gomb azonnal máshol van |
| Utána többször megnyomod a szóközt | a találatok száma nem változik |
| Játék közben 1-esre, majd 10-esre állítod a csúszkát | a gomb lelassul, majd felgyorsul |
| Kivárod a 30 másodpercet | **egyetlen** üzenetablak, a gomb nem ugrál tovább |
| Új játék | 0 találat, 30 másodperc, tele van a sáv |

Teszteléskor ne várd végig mindig a 30 másodpercet: állítsd át egy időre 5-re. (Ha a 30 egy konstansban van, ezt egy helyen kell átírnod.)

**Továbbfejlesztési lehetőségek:**

- Minden találat után legyen a gomb egy kicsit kisebb.
- A Panelre kattintás mellélövés: egy pont levonás.
- A `MouseDown` a jobb egérgombra is lefut. Csak a bal gomb számítson (`e.Button == MouseButtons.Left`)!
- Rekordlista fájlban, névvel, a sebességgel együtt.

---

## 7.5 Kvíz

**Cél:** kvízjáték fájlból vett kérdésekkel. Tíz kérdés, mindegyikre 20 másodperc, négy válaszlehetőség. A jó válasz zöld lesz, a rossz piros, a végén pedig megjelenik a pontszám és az összes gondolkodási idő.

**UI-vázlat:**

<!-- pdf-svg-begin: img/wf_quiz.svg -->
```text
┌─ Kvíz ───────────────────────────────────────────────┐
│                                                      │
│  «3. kérdés / 10»                     (  Új játék  ) │
│  [████████████████████████████████░░░░░░░░░░░░░░░░]  │  ← a kérdésre hátralévő idő
│                                                      │
│          «Melyik város Ausztrália fővárosa?»         │
│                                                      │
│  (       Sydney         )  (       Canberra       )  │  ← négy gomb egy Panelen
│  (       Perth          )  (       Melbourne      )  │
│                                                      │
│  «Pontszám: 2»                                       │
│                                                      │
└──────────────────────────────────────────────────────┘
```
<!-- pdf-svg-end -->

**Vezérlők:**

| Példanév | Típus | Beállítás |
|---|---|---|
| `FrmQuiz` | Form | Text: `Kvíz` |
| `lblProgress` | Label | Text: `Nyomd meg az Új játék gombot!` |
| `btnStart` | Button | Text: `Új játék` |
| `prgTimeLeft` | ProgressBar | Maximum: `20000` |
| `lblQuestion` | Label | AutoSize: `False`, két sor is férjen bele; TextAlign: `MiddleCenter` |
| `pnlAnswers` | Panel | Enabled: `False` |
| `btnAnswer1` … `btnAnswer4` | Button | a `pnlAnswers` Panelen; itt kivételesen jó a sorszám, mert a négy gomb egyenrangú |
| `lblPoints` | Label | Text: `Pontszám: 0` |
| `tmrQuestion` | Timer | Interval: `100`; a hátralévő időt frissíti |
| `tmrPause` | Timer | Interval: `1500`; ennyi ideig látszik a jó válasz |

**Adatfájl:** [`quiz_questions.csv`](data/quiz_questions.csv) (UTF-8, fejléccel), 20 kérdés. Az elválasztó itt **pontosvessző**, mert a kérdésekben és a válaszokban vessző is van. A második oszlop mindig a jó válasz.

```text
question;correct;wrong1;wrong2;wrong3
Hány bitből áll egy bájt?;8;4;10;16
C#-ban int a = 7, b = 2 mellett mennyi a / b?;3;3,5;4;1
…
```

> **Új elem: keverés, gombok tömbben**
>
> - Egy tömb elemeit a `Random.Shared.Shuffle(…)` véletlen sorrendbe teszi. Ha a kérdéseket megkevered, és mindig a soron következőt kérdezed, egy játékban egyik sem fordul elő kétszer:
>
> ```csharp
> round = questions.ToArray();       // a lista elemei egy új tömbben
> Random.Shared.Shuffle(round);
> ```
>
> - A fájlban a jó válasz mindig az első, ezért a négy választ is keverd meg, mielőtt a gombokra kerülnek.
> - A négy gombot tedd egy tömbbe a konstruktorban, az `InitializeComponent();` után: `answerButtons = [btnAnswer1, btnAnswer2, btnAnswer3, btnAnswer4];`. Így a feliratokat, a színeket és a feliratkozást is ciklussal állíthatod be.
> - A gomb színezése után az eredeti kinézetet a `button.UseVisualStyleBackColor = true;` adja vissza.

> **Új elem: várakozás Timerrel**
>
> Válasz után a játékosnak másfél másodpercig látnia kell a színeket, csak azután jön a következő kérdés. A `Thread.Sleep(1500)` lefagyasztaná az ablakot, és a színek ki sem rajzolódnának. Indíts inkább egy külön Timert. A Timer **ismétel**, ezért ha csak egyszer kell, a Tick első sora állítsa le:
>
> ```csharp
> private void TmrPause_Tick(object? sender, EventArgs e)
> {
>     tmrPause.Stop();
>     // … a következő kérdés, vagy a játék vége …
> }
> ```

**Működés:**

1. Írj egy `Question` osztályt: a kérdés szövege, a jó válasz és a négy válasz tömbje. A konstruktora egy fájlsorból dolgozik. Induláskor töltsd be az összes kérdést.
2. *Új játék*: a kérdések összekeverednek, a pontszám és az idő nulla, jön az első kérdés. A gomb a játék végéig szürke.
3. Új kérdésnél: a gombok visszakapják az eredeti színüket és az új válaszokat, a sáv tele van, a `Stopwatch` nulláról indul, a Panel engedélyezett, és elindul a `tmrQuestion`.
4. A `tmrQuestion` Tickje a hátralévő időt mutatja: 20 000 – `ElapsedMilliseconds`. Ha elfogyott, a kérdés pont nélkül lezárul.
5. Válasznál: ha jó, nő a pontszám; ha rossz, a megnyomott gomb piros lesz (`Color.LightCoral`). Utána a kérdés lezárul.
6. **Lezárás**, akár válasz miatt, akár az idő miatt, egyetlen metódusban: megáll a Timer és a Stopwatch, a mért idő hozzáadódik az összeshez, a Panel letiltódik, a jó válasz gombja zöld (`Color.LightGreen`), és elindul a `tmrPause`.
7. A tizedik kérdés után üzenetablak: `10 kérdésből 8 jó válasz, 47,3 mp alatt.` A szünetek ideje nem számít bele.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Jó választ adsz | zöld gomb, `Pontszám: 1`, másfél másodperc múlva új kérdés, színek nélkül |
| Rossz választ adsz | a tiéd piros, a jó zöld, a pontszám nem nő |
| A szünetben rákattintasz egy másik válaszra | nem történik semmi |
| 20 másodpercig nem válaszolsz | a jó válasz zöld lesz, és jön a következő kérdés |
| Végigjátszod a tíz kérdést | mind különböző; a végén egy üzenetablak |
| Új játék | más sorrend, nulláról indul a pontszám és az idő |

**Továbbfejlesztési lehetőségek:**

- Gyorsasági pont: a jó válasz annál többet ér, minél több idő volt hátra.
- *Felező* gomb: játékonként egyszer két rossz választ letilt.
- A játék végén egy ListBoxban jelenjenek meg az elrontott kérdések a jó válasszal.
- Írj saját kérdéseket abból a tantárgyból, amelyikből dolgozatra készülsz!

---

# 08 – Menü, párbeszédablak, több Form

| | |
|---|---|
| **Témakör** | menü és gyorsbillentyűk: MenuStrip; a Windows kész párbeszédablakai: OpenFileDialog, SaveFileDialog, FolderBrowserDialog, FontDialog, ColorDialog; saját párbeszédablak: második Form, `ShowDialog`, `DialogResult`; ListView; rajzolás: a `Paint` esemény |
| **Előfeltétel** | CLI-ben: szövegfájl olvasása és írása (`StreamReader`, `StreamWriter`) [C# 9.1, 9.6](https://github.com/JuhaszZoltan/CSharpConsole2026/releases/latest) · [Learn](https://learn.microsoft.com/troubleshoot/developer/visualstudio/csharp/language-compilers/read-write-text-file); osztály (`class`, konstruktor, tulajdonságok) [C# 8.1–8.3](https://github.com/JuhaszZoltan/CSharpConsole2026/releases/latest) · [Learn](https://learn.microsoft.com/dotnet/csharp/fundamentals/types/classes); lista (`List<T>`) [C# 3.2, 8.5](https://github.com/JuhaszZoltan/CSharpConsole2026/releases/latest) · [Learn](https://learn.microsoft.com/dotnet/csharp/tour-of-csharp/tutorials/list-collection); kivételkezelés (`try`, `catch`) [C# 10.1](https://github.com/JuhaszZoltan/CSharpConsole2026/releases/latest) · [Learn](https://learn.microsoft.com/dotnet/csharp/fundamentals/exceptions/exception-handling); a 8.5-höz szótár (`Dictionary<TKey, TValue>`) [C# 3.7, 6.7](https://github.com/JuhaszZoltan/CSharpConsole2026/releases/latest) · [Learn](https://learn.microsoft.com/dotnet/api/system.collections.generic.dictionary-2) |
| **Becsült idő** | kb. 10 tanóra |

Eddig egy program egy ablak volt, és a fájljai neve bele volt írva a kódba. Az igazi programok nem ilyenek: a felhasználó választja ki, mit nyit meg és hová ment, a ritkábban kellő parancsok menüben vannak, az adatbevitel pedig külön kis ablakban történik.

Ezekhez a **párbeszédablak** a kulcs: egy ablak, ami kérdez valamit, és amíg nem kap választ, a mögötte lévő ablakkal nem lehet foglalkozni. A `MessageBox` is ilyen. Ebben a fejezetben előbb a Windows kész párbeszédablakait használod, aztán sajátot készítesz.

---

## 8.1 Jegyzettömb

**Cél:** szövegszerkesztő menüvel: új, megnyitás, mentés, mentés másként, betűtípus és betűszín. A program figyel arra, hogy mentetlen szöveg véletlenül ne vesszen el.

**UI-vázlat:**

<!-- pdf-svg-begin: img/wf_notepad.svg -->
```text
┌─ *levél.txt – Jegyzettömb ─────────────────────────────┐
│ [Fájl]  Formátum                                       │  ← MenuStrip
├───────────────────────────┬────────────────────────────┤
│  Új                Ctrl+N │  Szia Anna!                │  ← TextBox, Dock = Fill
│  Megnyitás…        Ctrl+O │  Holnap 5-kor a téren?     │
│  Mentés            Ctrl+S │                            │
│  Mentés másként…          │                            │
│ ───────────────────────── │                            │
│  Kilépés                  │                            │
├───────────────────────────┘                            │
│                                                        │
└────────────────────────────────────────────────────────┘
```
<!-- pdf-svg-end -->

**Vezérlők:**

| Példanév | Típus | Beállítás |
|---|---|---|
| `FrmNotepad` | Form | Text: `Névtelen – Jegyzettömb` |
| `mnuMain` | MenuStrip | két főmenü: `mnuFile` (`&Fájl`) és `mnuFormat` (`F&ormátum`) |
| `mnuFileNew`, `mnuFileOpen`, `mnuFileSave` | menüpont | `Ú&j`, `&Megnyitás…`, `Men&tés`; ShortcutKeys: `Ctrl+N`, `Ctrl+O`, `Ctrl+S` |
| `mnuFileSaveAs`, `mnuFileExit` | menüpont | `Mentés má&sként…`, `&Kilépés`; előttük egy elválasztó |
| `mnuFormatWordWrap` | menüpont | `&Sortörés`; CheckOnClick: `True`; Checked: `True` |
| `mnuFormatFont`, `mnuFormatColor` | menüpont | `&Betűtípus…`, `Betű&szín…` |
| `txtContent` | TextBox | Multiline: `True`; ScrollBars: `Both`; Dock: `Fill`; AcceptsTab: `True`; MaxLength: `0` (nincs korlát) |
| `dlgOpen`, `dlgSave` | OpenFileDialog, SaveFileDialog | Filter: lásd a dobozt; a `dlgSave` DefaultExt értéke `txt` |
| `dlgFont`, `dlgColor` | FontDialog, ColorDialog | |

> **Új elem: MenuStrip**
>
> - A MenuStripet (*Toolbox → Menus & Toolbars*) az ablakra húzva felül megjelenik egy üres menüsor. A `Type Here` helyre kattintva írod be a menüpontokat, lefelé és jobbra haladva. Egyetlen `-` jel elválasztó vonalat ad.
> - Minden menüpont külön objektum: van neve, `Click` eseménye és `Enabled` tulajdonsága, mint a gombnak. A nevét **te add meg**, mert az ékezetes feliratból a Visual Studio csúnya nevet készítene. A menü útja legyen benne: `mnuFileOpen`.
> - Az `&` jel utáni betűt **Alt**tal együtt lehet elérni (2.4). A `ShortcutKeys` gyorsbillentyű akkor is működik, ha a menü nincs nyitva.
> - A `CheckOnClick` menüpont kattintásra magától be- és kikapcsolja a pipát, az állapota a `Checked`.
> - Szokás: a felirat végén `…` jelzi, hogy a menüpont párbeszédablakot nyit, és nem csinál azonnal semmit.

> **Új elem: kész párbeszédablakok**
>
> - A *Toolbox → Dialogs* csoportban vannak, és a Timerhez hasonlóan az ablak alatti sávba kerülnek. A `ShowDialog(this)` jeleníti meg őket, és megadja, hogyan zárták be:
>
> ```csharp
> if (dlgOpen.ShowDialog(this) == DialogResult.OK)
> {
>     using StreamReader reader = new(dlgOpen.FileName);   // teljes útvonal
>     // …
> }
> ```
>
> - A párbeszédablak **nem nyit meg és nem ment semmit**, csak egy fájlnevet (`FileName`), színt (`Color`) vagy betűtípust (`Font`) ad vissza. A többi a te dolgod.
> - Mindig vizsgáld meg, hogy `OK`-val zárták-e be. Ha a felhasználó a *Mégse* gombot nyomta meg, ne történjen semmi.
> - A `Filter` adja meg, milyen fájlok látszódjanak: felirat és minta felváltva, `|` jellel elválasztva: `Szövegfájlok (*.txt)|*.txt|Minden fájl (*.*)|*.*`
> - A SaveFileDialog magától rákérdez, ha már létező fájlt írnál felül.

> **Új elem: változott-e a szöveg?**
>
> A TextBox `Modified` tulajdonsága `true` lesz, amint a felhasználó beleír. Visszaállítani neked kell: megnyitás és mentés után `txtContent.Modified = false;`. A változásakor a `ModifiedChanged` esemény fut le.

**Működés:**

1. A `currentFile` mező tárolja a megnyitott fájl teljes útját; amíg nincs fájl, `null`. A címsor: `levél.txt – Jegyzettömb` (csak a fájlnév: `Path.GetFileName`), fájl nélkül `Névtelen – Jegyzettömb`. Ha van mentetlen változás, `*` kerül elé.
2. **Megnyitás**: a teljes fájl tartalma (`ReadToEnd()`) a TextBoxba kerül.
3. **Mentés**: ha már van fájl, kérdés nélkül oda ment. Ha nincs, ugyanaz történik, mint a *Mentés másként* menüpontnál.
4. **Mentés másként**: megkérdezi a helyet és a nevet, és oda ment. Innentől ez a megnyitott fájl.
5. **Új**: üres szöveg, nincs megnyitott fájl.
6. Az *Új*, a *Megnyitás* és a bezárás előtt, ha van mentetlen változás: `Mented a változásokat?`, *Igen*, *Nem* és *Mégse* gombbal. A *Mégse* után minden marad, ahogy volt, az ablak sem záródik be (`FormClosing`, `e.Cancel = true;`).
7. **Sortörés**: a TextBox `WordWrap` tulajdonsága kövesse a pipát. **Betűtípus**, **Betűszín**: a párbeszédablak az éppen beállított értékkel nyíljon meg; a változás az egész szövegre érvényes, és a fájlba nem kerül bele.

A 6. pontot egyetlen metódusban írd meg, ami `bool` értékkel válaszol: folytatódhat-e a művelet. Ne feledkezz meg arról az esetről, amikor a felhasználó az *Igen* után a mentő ablakban gondolja meg magát: ilyenkor a szöveg nincs elmentve, tehát a művelet **nem** folytatódhat. Ezért a mentő metódusod is adja vissza, sikerült-e.

A mentés más okból sem mindig sikerül: a fájl írásvédett, kihúzták a pendrive-ot, vagy egy másik program éppen fogja. Ilyenkor a `StreamWriter` kivételt dob, és a program a szöveggel együtt állna le. Kapd el (`try`–`catch`), írd ki: `Nem sikerült menteni: …`, és a metódus itt is `false` értékkel térjen vissza.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Elindítod, beírod: `alma` | `*Névtelen – Jegyzettömb` |
| Bezárnád az X-szel, a kérdésre *Mégse* | nyitva marad, a szöveg megvan |
| Bezárnád, a kérdésre *Igen*, a mentő ablakban *Mégse* | nyitva marad, a szöveg megvan |
| Ctrl+S, a név `proba` | `proba.txt – Jegyzettömb`, a csillag eltűnt |
| Beleírsz, majd újra Ctrl+S | kérdés nélkül ment |
| Beleírsz, *Új*, a kérdésre *Nem* | üres szöveg, `Névtelen – Jegyzettömb`; a fájlban a régi szöveg van |
| Mentés után azonnal bezárod | nem kérdez semmit |
| A `proba.txt` fájlt a Fájlkezelőben írásvédetté teszed (*Tulajdonságok → Csak olvasható*), beleírsz, Ctrl+S | hibaüzenet, a csillag marad, a program fut tovább |
| Ugyanekkor bezárnád, a kérdésre *Igen* | hibaüzenet, az ablak nyitva marad |
| Kikapcsolod a sortörést, és hosszú sort írsz | a sor nem törik, vízszintes görgetősáv jelenik meg |

**Továbbfejlesztési lehetőségek:**

- *Szerkesztés* menü: Visszavonás, Kivágás, Másolás, Beillesztés. A TextBoxnak kész metódusai vannak hozzájuk: `Undo()`, `Cut()`, `Copy()`, `Paste()`.
- Állapotsor a karakterek, a szavak és a sorok számával.
- A Linuxon készült fájlokban a sorok végén csak `\n` áll, és a TextBox ezeket egyetlen sorban mutatná. Megnyitáskor alakítsd át a szöveget: `text.ReplaceLineEndings()`.
- A `StreamReader` UTF-8 kódolást vár. Egy régi, más kódolású szövegfájlban az ékezetes betűk helyén `�` jelenik meg, és ha így mented el, a betűk végleg elvesznek. Figyelmeztesd a felhasználót, ha a beolvasott szövegben ilyen jel van (`'\uFFFD'`)!
- A program emlékezzen az utoljára beállított betűtípusra. Hová érdemes menteni? (4.5)

---

## 8.2 Képnézegető

**Cél:** a felhasználó kiválaszt egy mappát, a program pedig megmutatja a benne lévő képeket: egyesével lapozva, vagy vetítésként, maguktól váltakozva.

**UI-vázlat:**

<!-- pdf-svg-begin: img/wf_image_viewer.svg -->
```text
┌─ Képnézegető ────────────────────────────────────────────────────────┐
│                                                                      │
│                                                                      │
│                          (az aktuális kép)                           │  ← PictureBox, Dock = Fill
│                                                                      │
│                                                                      │
├──────────────────────────────────────────────────────────────────────┤
│ (Mappa…)  (Előző)(Következő)  (Megállít) [3 ▲▼] mp/kép  «2 / 12: …»  │  ← Panel, Dock = Bottom
└──────────────────────────────────────────────────────────────────────┘
```
<!-- pdf-svg-end -->

**Vezérlők:**

| Példanév | Típus | Beállítás |
|---|---|---|
| `FrmImageViewer` | Form | Text: `Képnézegető`; MinimumSize: kódból |
| `pnlControls` | Panel | Dock: `Bottom`; Height: `48`; ezen van a többi. Ezt tedd fel előbb, mert a dokkolásnál a sorrend számít (5.2) |
| `picImage` | PictureBox | Dock: `Fill`; SizeMode: `Zoom`; BackColor: `Black` |
| `btnOpenFolder` | Button | Text: `Mappa…` |
| `btnPrevious`, `btnNext`, `btnPlay` | Button | Text: `Előző`, `Következő`, `Vetítés`; Enabled: `False` |
| `nudSeconds` | NumericUpDown | Minimum: `1`, Maximum: `10`, Value: `3` |
| `lblStatus` | Label | Text: `Válassz mappát!` |
| `dlgFolder` | FolderBrowserDialog | |
| `tmrSlideshow` | Timer | az Intervalt kódból kapja |

> **Új elem: mappa kiválasztása, a mappa fájljai**
>
> - A FolderBrowserDialog a kiválasztott mappa útját a `SelectedPath` tulajdonságban adja vissza.
> - A mappa fájljai: `Directory.GetFiles(path)`, teljes útvonalakkal. Az almappákat nem nézi. A fájl kiterjesztése `Path.GetExtension(file)`, ponttal együtt: `.jpg`. A kis- és nagybetű ne számítson, mert sok fényképezőgép `.JPG` nevet ad.

> **Új elem: a képet fel is kell szabadítani**
>
> - Egy fénykép kicsomagolva több tíz megabájt a memóriában, és amíg használod, a fájlja is foglalt. Ha új képet mutatsz, a régit szabadítsd fel a `Dispose()` metódussal. **Előbb** cseréld le a PictureBoxban, és csak **utána** szabadítsd fel, különben a PictureBox egy már nem létező képet próbálna kirajzolni:
>
> ```csharp
> Image? old = picImage.Image;
> picImage.Image = image;       // az új kép, vagy null
> old?.Dispose();               // ha volt régi kép
> ```
>
> - Az `Image.FromFile` kivételt dob, ha a fájl sérült, vagy a neve ellenére nem kép. Itt a fájlokat nem te válogattad, ezért ez bármikor előfordulhat: kezeld `try`–`catch` szerkezettel.

**Működés:**

1. *Mappa…*: a kiválasztott mappából egy listába kerülnek a képek (`.jpg`, `.jpeg`, `.png`, `.gif`, `.bmp`), név szerint rendezve, és megjelenik az első. Ha nincs a mappában kép: `Nincs kép a mappában.`, és a lapozógombok nem kattinthatók.
2. *Előző*, *Következő*: lapozás. Az utolsó kép után az első jön, az első előtt az utolsó. A képek sorszámát egy mező tárolja, és egyetlen `ShowImage(int index)` metódus mutatja meg a képet. A körbefordulás a maradékos osztással (`%`) egy sorban megoldható; vigyázz, hogy az index ne lehessen negatív.
3. Az állapot: `2 / 12: hegyek.jpg`. Ha a kép nem nyitható meg: `2 / 12: hegyek.jpg nem nyitható meg`, és a PictureBox üres; lapozni ilyenkor is lehet tovább.
4. *Vetítés*: a képek maguktól váltakoznak, a NumericUpDownban megadott időközönként. A gomb felirata közben `Megállít`. Az idő vetítés közben is átállítható.
5. Új mappa választásakor a vetítés álljon le.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Kiválasztasz egy mappát, amiben képek is vannak, meg más fájlok is | csak a képek számítanak, az első látszik |
| Az elsőnél *Előző* | az utolsó kép |
| Átnevezel egy szövegfájlt `rossz.jpg`-re, és odalapozol | `… rossz.jpg nem nyitható meg`, a program fut tovább |
| *Vetítés*, 1 mp | másodpercenként új kép, az utolsó után elölről |
| Üres mappát választasz vetítés közben | a vetítés leáll, `Nincs kép a mappában.` |
| Mappaválasztásnál *Mégse* | marad az előző mappa képe |
| Átméretezed az ablakot | a kép vele nő, az arányai nem torzulnak |

**Továbbfejlesztési lehetőségek:**

- A telefonnal készült, álló képek néha fekve jelennek meg. Egy *Forgat* gomb segít: `picImage.Image.RotateFlip(RotateFlipType.Rotate90FlipNone);`, utána `picImage.Invalidate();`.
- Teljes képernyős vetítés: a Form `FormBorderStyle` értéke `None`, a `WindowState` `Maximized`, a gombok Panelje nem látszik. Az **Esc** állítson vissza mindent.
- Véletlen sorrend (7.5).

---

## 8.3 Büfé

**Cél:** az iskolai büfé termékei és eladásai egy listában. Az új termék és a módosítás **külön ablakban** történik, amit te készítesz.

**UI-vázlat:**

<!-- pdf-svg-begin: img/wf_buffet.svg -->
```text
┌─ Büfé ─────────────────────────────────────────────────────────────────┐
│                                                                        │
│ ┌────────────────┬─────────┬──────────────┬──────────────┐             │
│ │ Termék         │ Ár (Ft) │ Eladott (db) │ Bevétel (Ft) │(Új termék…) │
│ ├────────────────┼─────────┼──────────────┼──────────────┤( Módosít…  )│
│ │ sajtos pogácsa │     250 │          142 │       35 500 │(   Töröl   )│
│ │ kakaós csiga   │     450 │           86 │       38 700 │             │
│ │ ...            │     ... │          ... │          ... │(  Diagram  )│  ← a 8.4-ben kerül ide
│ └────────────────┴─────────┴──────────────┴──────────────┘             │
│ «10 termék, összes bevétel: 332 890 Ft»                                │
│                                                                        │
└────────────────────────────────────────────────────────────────────────┘
```
<!-- pdf-svg-end -->

A másik ablak, amit az *Új termék…* és a *Módosít…* gomb nyit meg:

<!-- pdf-svg-begin: img/wf_product.svg -->
```text
┌─ Termék módosítása ──────────────────┐
│                                      │
│  Termék neve:  [termék neve       ]  │
│  Ár (Ft):      [250 ▲▼]              │
│  Eladott (db): [142 ▲▼]              │
│                                      │
│                (   OK   ) ( Mégse )  │
│                                      │
└──────────────────────────────────────┘
```
<!-- pdf-svg-end -->

**Vezérlők, `FrmBuffet`:**

| Példanév | Típus | Beállítás |
|---|---|---|
| `lvwProducts` | ListView | View: `Details`; FullRowSelect: `True`; MultiSelect: `False`; négy oszlop, lásd a dobozt |
| `btnNew`, `btnEdit`, `btnDelete` | Button | Text: `Új termék…`, `Módosít…`, `Töröl`; az utóbbi kettő Enabled értéke `False` |
| `lblTotal` | Label | Text: üres |

**Vezérlők, `FrmProduct`:**

| Példanév | Típus | Beállítás |
|---|---|---|
| `FrmProduct` | Form | FormBorderStyle: `FixedDialog`; MaximizeBox, MinimizeBox, ShowInTaskbar: `False`; StartPosition: `CenterParent`; AcceptButton: `btnOk`; CancelButton: `btnCancel` |
| `txtName` | TextBox | |
| `nudPrice` | NumericUpDown | Minimum: `1`, Maximum: `10000`, Value: `100` |
| `nudQuantity` | NumericUpDown | Minimum: `0`, Maximum: `100000` |
| `btnOk` | Button | Text: `OK` |
| `btnCancel` | Button | Text: `Mégse`; DialogResult: `Cancel` |

**Adatfájl:** [`buffet_sales.csv`](data/buffet_sales.csv) (UTF-8, fejléccel, `,` elválasztóval): `name,price,quantity`, 10 termék.

> **Új elem: ListView**
>
> - A ListView `Details` nézetben több oszlopos lista. Egyszerűbb a DataGridView-nál: csak mutat, a cellái nem szerkeszthetők, és magától nem is rendez. Az oszlopait a jobb felső sarkában lévő nyíl *Edit Columns…* pontjában adod meg: Name `colName`, Text `Termék`, a számoknál TextAlign `Right`.
> - Egy sor egy `ListViewItem`: az első oszlop a felirata, a többi a `SubItems` gyűjteménybe kerül. A `Tag` itt is a hozzá tartozó objektum (6.2):
>
> ```csharp
> ListViewItem item = new(product.Name);
> item.SubItems.Add($"{product.Price:N0}");
> item.Tag = product;
> lvwProducts.Items.Add(item);
> ```
>
> - Az oszlopok szélességét a Windows nagyítása (125%, 150%) **nem** növeli meg, pedig a betűk nagyobbak lesznek, és a fejléc vége lemarad. A konstruktorban, az `InitializeComponent();` után igazítsd hozzá:
>
> ```csharp
> foreach (ColumnHeader column in lvwProducts.Columns)
> {
>     column.Width = LogicalToDeviceUnits(column.Width);
> }
> ```
>
> - A kijelölt sor: `lvwProducts.SelectedItems[0]`. Előbb nézd meg, hogy van-e egyáltalán kijelölt (`SelectedItems.Count`).

> **Új elem: saját párbeszédablak**
>
> - Új Form: *Solution Explorer*, jobb kattintás a projekten, *Add → Form (Windows Forms)…*. Ugyanúgy osztály, mint az első: létrehozod, és megnyitod.
>
> ```csharp
> using FrmProduct dialog = new(product);            // a konstruktorban kapja meg az adatokat
> if (dialog.ShowDialog(this) == DialogResult.OK)
> {
>     product.Price = dialog.Price;                  // tulajdonságokon át adja vissza
> }
> ```
>
> - A `ShowDialog` **megállítja** a metódusodat, amíg az ablakot be nem zárják, és addig a főablak sem használható.
> - Az ablak akkor záródik be, amikor a `DialogResult` tulajdonsága értéket kap. A *Mégse* gombnak ezt a designerben állítod be, eseménykezelő nem is kell hozzá, és az **Esc** is ezt nyomja meg (CancelButton).
> - Az *OK* gombnál **ne** állítsd be a designerben, mert akkor hibás adattal is bezáródna. Az eseménykezelője előbb ellenőriz, és csak jó adatnál írja: `this.DialogResult = DialogResult.OK;`
> - A két ablak **ne nyúljon bele** egymás vezérlőibe. A párbeszédablak csak olvasható tulajdonságokat ad kifelé: `public int Price => (int)nudPrice.Value;`. A termék nevéhez válassz például `ItemName` nevet, mert `ProductName` nevű tulajdonsága minden Formnak van.

**Működés:**

1. Írj egy `Product` osztályt (`Name`, `Price`, `Quantity`), és benne egy számolt tulajdonságot: `public int Revenue => Price * Quantity;`. Induláskor betöltöd a fájlt, a lista és az összesítés megjelenik.
2. A *Módosít…* és a *Töröl* csak akkor kattintható, ha van kijelölt sor.
3. *Új termék…*: a `FrmProduct` üresen, `Új termék` címmel nyílik meg. *OK*-ra a termék a lista végére kerül.
4. *Módosít…*: ugyanaz az ablak `Termék módosítása` címmel, a kijelölt termék adataival kitöltve. A konstruktor paramétere `Product?` típusú: ha `null`, új termékről van szó.
5. *OK*, ha a név üres, vagy vessző van benne: `A termék neve nem lehet üres, és nem lehet benne vessző!`, és az ablak nyitva marad.
6. *Töröl*: rákérdez: `Biztosan törlöd: perec?`
7. Bezáráskor a lista visszaíródik a fájlba.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Elindítod | 10 sor, `10 termék, összes bevétel: 332 890 Ft` |
| `sajtos pogácsa`, *Módosít…*, 142 helyett 150, **Enter** | a bevétele `37 500`, összesen `334 890 Ft` |
| `kakaós csiga`, *Módosít…*, átírod a nevét, **Esc** | nem változik semmi |
| *Új termék…*, üres névvel *OK* | hibaüzenet, utána az ablak nyitva marad |
| *Új termék…*: `banán`, 100 Ft, 12 db | a lista végén, `1 200` Ft bevétellel |
| `banán`, *Töröl*, *Igen* | eltűnik, a két gomb újra szürke |
| Amíg a párbeszédablak nyitva van, a főablakra kattintasz | nem lehet, a Windows hangjelzéssel figyelmeztet |

**Továbbfejlesztési lehetőségek:**

- Dupla kattintás a soron (`DoubleClick`) ugyanazt csinálja, mint a *Módosít…* gomb.
- Ugyanazt a nevet ne lehessen kétszer felvenni. Hol ellenőriznéd: a párbeszédablakban vagy a főablakban? Melyik tudja, milyen termékek vannak már?
- Módosítás után maradjon kijelölve a módosított sor.

---

## 8.4 Oszlopdiagram

**Cél:** a Büfé programja (8.3) kap egy *Diagram* gombot. A megnyíló ablakban oszlopdiagram mutatja az eladott darabszámokat, amit te rajzolsz. Az ablak nyitva maradhat a főablak mellett, és minden módosítást azonnal követ.

**UI-vázlat:**

<!-- pdf-svg-begin: img/wf_chart.svg -->
```text
┌─ Diagram ────────────────────────────────────────────────┐
│                    Eladott darabszám                     │
│  160 ┤                                            157    │
│  140 ┤  142                                       ███    │
│  120 ┤  ███                            118        ███    │
│  100 ┤  ███                            ███        ███    │  ← PictureBox, Dock = Fill
│   80 ┤  ███     86                     ███        ███    │
│   60 ┤  ███     ███             64     ███        ███    │
│   40 ┤  ███     ███     47      ███    ███        ███    │
│   20 ┤  ███     ███     ███     ███    ███        ███    │
│    0 ┴──███─────███─────███─────███────███── ... ─███──  │
│        sajtos  kakaós  túrós   perec  szend-     ásvány- │
│       pogácsa   csiga  batyu          vics       víz     │
└──────────────────────────────────────────────────────────┘
```
<!-- pdf-svg-end -->

**Vezérlők:**

| Példanév | Típus | Beállítás |
|---|---|---|
| `btnChart` | Button | a `FrmBuffet` ablakon; Text: `Diagram` |
| `FrmChart` | Form | új Form a projektben; Text: `Diagram`; kb. 800 × 400 pixel; MinimumSize: kódból |
| `picChart` | PictureBox | a `FrmChart` ablakon; Dock: `Fill`; BackColor: `White` |

> **Új elem: rajzolás a `Paint` eseményben**
>
> - A vezérlő tartalmát a Windows **bármikor újrarajzoltathatja**: átméretezéskor, vagy ha eltakarták és újra előkerül. Ilyenkor fut le a `Paint` esemény. Amit máshol (például egy gomb Clickjében) rajzolnál, az az első ilyen alkalommal eltűnne. Ezért csak itt rajzolj, és mindig a teljes képet.
> - Ha megváltozott az adat, ne a rajzoló metódust hívd meg, hanem kérj újrarajzolást: `picChart.Invalidate();`. Átméretezéskor (`Resize`) ugyanez kell.
> - A rajzoláshoz való `Graphics` objektumot az esemény paramétere adja:
>
> ```csharp
> private void PicChart_Paint(object? sender, PaintEventArgs e)
> {
>     Graphics g = e.Graphics;
>     g.FillRectangle(Brushes.SteelBlue, 60, 100, 40, 200);    // x, y, szélesség, magasság
>     g.DrawLine(Pens.LightGray, 50, 300, 400, 300);           // két pont között
>     g.DrawString("alma", this.Font, Brushes.Black, 62, 305);
> }
> ```
>
> - A (0; 0) pont a **bal felső** sarok, és az `y` lefelé nő. Az oszlop viszont alulról fölfelé nő, ezért a teteje: `bottom - barHeight`, ahol a `bottom` a vízszintes tengely helye.
> - Középre igazított szöveg: a `DrawString` utolsó paramétere egy `StringFormat`, amelynek az `Alignment` értéke `StringAlignment.Center`. Az `x` ilyenkor a szöveg közepe. Ha pont helyett egy `RectangleF` területet adsz meg, a hosszú szöveg abban több sorba törik.
> - A betűk 125% vagy 150%-os nagyításnál több pixelt foglalnak, a kódba írt számok viszont nem nőnek velük. Ezért a szövegnek szánt helyet ne pixelben add meg, hanem sormagasságban: `int line = this.Font.Height;`, és például `int top = 4 * line;`.
> - Az oszlop fölötti számhoz a `StringFormat` `LineAlignment` értéke legyen `StringAlignment.Far`: az `y` ilyenkor a szöveg **alja**, így nem kell kiszámolnod, mennyivel kerüljön följebb.

> **Új elem: `Show`, amikor a főablak is használható marad**
>
> - A `Show(this)` a `ShowDialog`-gal ellentétben **nem vár**: megnyitja az ablakot, és a metódusod fut tovább. A `this` miatt a diagram mindig a főablak előtt marad, és vele együtt záródik be.
> - Mivel a felhasználó bármikor bezárhatja, a főablak egy mezőben tárolja, és használat előtt megnézi, él-e még:
>
> ```csharp
> private FrmChart? chart;
> // …
> if (chart is null || chart.IsDisposed)
> {
>     chart = new FrmChart();
>     chart.Show(this);
> }
> ```

**Működés:**

1. A `FrmChart` **nem tud a büféről**: egy `ShowData(string title, List<string> labels, List<int> values)` metódussal kapja meg a címet, a feliratokat és a számokat. Eltárolja őket mezőkben, és újrarajzolást kér. (A 8.5-ben ezért használhatod majd változtatás nélkül.)
2. A rajzolás lépései:
   1. Jelöld ki a rajzterületet: felül a címnek, alul a feliratoknak, balra a tengely számainak hagyj helyet, sormagasságban számolva. A méretet mindig a `picChart.ClientSize` adja, így az ablakkal együtt nő.
   2. Keresd meg a legnagyobb értéket, és kerekítsd fel a lépésköz többszörösére: ez a függőleges tengely teteje. A lépésköz az 1, 2, 5, 10, 20, 50, 100, … közül az a legkisebb, amelyikkel legfeljebb 8 beosztás kell.
   3. Rajzold meg a vízszintes segédvonalakat a számokkal, halványan.
   4. Oszd el a szélességet az elemek között egyenlően. Egy oszlop a rá jutó hely 70%-a legyen, így marad köztük hézag. A magassága: `érték / (float)maximum * a rajzterület magassága`.
   5. Az oszlop fölé kerüljön az értéke, alá a felirata.
3. *Diagram* gomb: ha nincs nyitva diagramablak, megnyit egyet; ha van, azt hozza előre (`Activate()`), és nem nyit másikat.
4. Ha a Büfében termék változik, kerül be vagy törlődik, a nyitott diagram azonnal frissül.
5. Ha nincs egyetlen adat sem, csak a cím látszódjon, és ne legyen kivétel.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| *Diagram* | 10 oszlop, a tengely 0-tól 160-ig, húszasával; a legmagasabb az `ásványvíz` (157) |
| Még egyszer *Diagram* | nem nyílik második ablak |
| Nyitott diagram mellett a `sajtos pogácsa` eladását 400-ra állítod | az oszlop rögtön megnő, a tengely 400-ig tart, ötvenesével |
| Átméretezed a diagram ablakát | a diagram kitölti, a feliratok mérete nem változik |
| Kis méretre teszed (tálcára), majd vissza | a rajz megvan |
| Bezárod a diagramot, és törölsz egy terméket | nincs hiba |
| Újra *Diagram* | új ablak, 9 oszlop |

**Továbbfejlesztési lehetőségek:**

- A főablakban lehessen választani: a darabszámot vagy a bevételt mutassa a diagram.
- Csökkenő sorrend: így rögtön látszik, miből fogy a legtöbb.
- *Mentés képként…*: `picChart.DrawToBitmap(…)` egy `Bitmap` objektumba rajzolja a diagramot, amit a `Save` metódusa fájlba ír.

> **Háttér: hol van a Chart vezérlő?**
>
> A régebbi leírásokban szerepel egy kész *Chart* vezérlő a Toolbox Data csoportjában. Ez a .NET Framework része volt, a mai .NET-ben nincs benne. Munkában ilyenkor külön telepíthető csomagot használnak. Egy oszlopdiagramhoz azonban elég ennyi rajzolás, és közben kiderül, mi van egy kész diagram mögött.

---

## 8.5 Betűstatisztika

**Cél:** önálló, összefoglaló feladat. A program megnyit egy szövegfájlt, megszámolja, melyik betűből hány van benne, listában mutatja csökkenő sorrendben, és diagramot is rajzol.

**UI-vázlat:**

<!-- pdf-svg-begin: img/wf_letters.svg -->
```text
┌─ Betűstatisztika ────────────────────────────────────────────┐
│ Fájl                                                         │  ← Megnyitás… (Ctrl+O), Kilépés
├──────────────────────────────────────────────────────────────┤
│ ┌──────────────────────────────┐ ┌───────┬────────┬────────┐ │
│ │ A betűk gyakorisága          │ │ Betű  │  Darab │  Arány │ │
│ │                              │ ├───────┼────────┼────────┤ │
│ │ A magyar szövegekben az e a  │ │ a     │     56 │  11,1% │ │
│ │ leggyakoribb betű, utána az  │ │ e     │     51 │  10,1% │ │
│ │ a és a t következik. ...     │ │ s     │     32 │   6,3% │ │
│ │                              │ │ ...   │    ... │    ... │ │
│ │                              │ └───────┴────────┴────────┘ │
│ │                              │ (          Diagram        ) │
│ └──────────────────────────────┘                             │
│ «sample_text.txt: 633 karakter, 505 betű, 33 féle»           │
└──────────────────────────────────────────────────────────────┘
```
<!-- pdf-svg-end -->

**Vezérlők:**

| Példanév | Típus | Beállítás |
|---|---|---|
| `FrmLetterStatistics` | Form | Text: `Betűstatisztika` |
| `mnuMain` | MenuStrip | `mnuFile`: `mnuFileOpen` (`Ctrl+O`), `mnuFileExit` |
| `txtText` | TextBox | Multiline, ReadOnly: `True`; ScrollBars: `Vertical` |
| `lvwLetters` | ListView | oszlopok: `Betű`, `Darab`, `Arány`; a többi, mint a 8.3-ban |
| `btnChart` | Button | Text: `Diagram`; Enabled: `False` |
| `lblStatus` | Label | Text: `Nyiss meg egy szövegfájlt!` |
| `dlgOpen` | OpenFileDialog | Filter, mint a 8.1-ben |

**Adatfájl:** [`sample_text.txt`](data/sample_text.txt) (UTF-8). Bármilyen más szövegfájllal is működnie kell.

> **Új elem: meglévő Form átvétele másik projektből**
>
> A diagramot nem kell újraírnod. *Solution Explorer*, jobb kattintás a projekten, *Add → Existing Item…*, és válaszd ki a 8.4-ből a `FrmChart.cs`, a `FrmChart.Designer.cs` és a `FrmChart.resx` fájlt. A Visual Studio **másolatot** készít róluk. Utána mindkét `.cs` fájlban írd át a `namespace` nevét az új projektére.

> **Új elem: lista rendezése**
>
> A `List<T>` `Sort` metódusának megadhatod, mi alapján hasonlítson össze két elemet. Ha `b` és `a` fel van cserélve, csökkenő lesz a sorrend:
>
> ```csharp
> letters.Sort((a, b) => b.Count.CompareTo(a.Count));
> ```

**Működés:**

1. Megnyitáskor a szöveg megjelenik a TextBoxban, a lista és az állapot frissül. A sorvégeket egységesítsd: `text.ReplaceLineEndings()`, különben ugyanaz a fájl más karakterszámot adhat.
2. Csak a betűk számítanak (`char.IsLetter`), a kis- és nagybetű egynek (`ToLower()`). Az `a` és az `á` két külön betű.
3. A számoláshoz szótárat használj: a kulcs a betű. A lista csökkenő sorrendben mutatja a betűket, darabszámmal és az összes betűhöz viszonyított aránnyal, egy tizedesre (`P1` formátum).
4. *Diagram*: a **15 leggyakoribb** betű oszlopdiagramja a `FrmChart` ablakban. A címe: `A leggyakoribb betűk (15)`.
5. Ha a szövegben egyetlen betű sincs, a lista üres, a *Diagram* gomb nem kattintható, és nincs hiba.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Megnyitod a `sample_text.txt` fájlt | `633 karakter, 505 betű, 33 féle` |
| A lista eleje | a: 56 (11,1%), e: 51 (10,1%), s: 32 (6,3%), g: 31 (6,1%) |
| A lista vége | a `q`, a `w`, az `x` és az `ő` egyszer fordul elő |
| *Diagram* | 15 oszlop, a tengely 0-tól 60-ig, tízesével |
| Megnyitsz egy üres fájlt | `0 karakter, 0 betű, 0 féle`, a *Diagram* gomb szürke |
| A megnyitó ablakban *Mégse* | marad az előző szöveg és lista |

Az azonos darabszámú betűk (például a `t`, a `k` és az `i`) sorrendje nálad más lehet.

**Továbbfejlesztési lehetőségek:**

- A szöveg azt állítja, hogy a leggyakoribb betű az e, ebben a rövid szövegben mégis az a vezet. Nyiss meg minél hosszabb magyar szöveget, és nézd meg, mikor fordul meg a sorrend.
- Nyelvfelismerés: hasonlítsd össze egy magyar és egy angol szöveg betűit. Melyik betűk árulják el, melyik milyen nyelvű?
- Az azonos darabszámú betűk ábécérendben kövessék egymást.
- Szóstatisztika: betűk helyett szavakat számolj. A szöveget a szóközöknél és az írásjeleknél kell feldarabolni.

---

# 09 – Adatbázis ablakos programból

| | |
|---|---|
| **Témakör** | adatbázis tartalma DataGridView-ban; keresés és szűrés paraméteres lekérdezéssel; a kijelölt sor részletei: második tábla, kép; hiányzó érték (`NULL`); módosítás és beszúrás gombbal; SQLite fájl és MySQL kiszolgáló; a kapcsolat hibáinak kezelése |
| **Előfeltétel** | a 6.2 és a 8.2 feladat; CLI-ben: adatbázis-kezelés programból (kapcsolat, parancs, paraméter, olvasó) [C# 26.1–26.4](https://github.com/JuhaszZoltan/CSharpConsole2026/releases/latest) · [Learn](https://learn.microsoft.com/dotnet/standard/data/sqlite/); kivételkezelés (`try`, `catch`) [C# 10.1](https://github.com/JuhaszZoltan/CSharpConsole2026/releases/latest) · [Learn](https://learn.microsoft.com/dotnet/csharp/fundamentals/exceptions/exception-handling); SQL-ben: `SELECT`, `INSERT`, `UPDATE`, idegen kulcs |
| **Becsült idő** | kb. 8 tanóra |

A 6. fejezet programjai induláskor beolvasták a teljes fájlt, bezáráskor pedig a teljes fájlt visszaírták. Ez néhány száz sorig jó. Egy adatbázisból viszont a program mindig csak azt a néhány sort kéri el, amit éppen mutat, és egy módosítás egyetlen sort ír át, azonnal.

A fejezet egyetlen programról szól, amelyet négy lépésben építesz fel: egy állatmenhely nyilvántartásáról. Az első három lépés SQLite adatbázissal dolgozik, amihez semmit sem kell telepíteni, mert az egész adatbázis egy fájl. A negyedikben ugyanezt a programot átállítod MySQL-re, ahol az adatbázist egy külön program, a kiszolgáló kezeli.

**Az adatbázis:** [`shelter.db`](data/shelter.db), két tábla. Egy állathoz több kezelés is tartozhat.

| Tábla | Oszlop | Mit tartalmaz? |
|---|---|---|
| `animals` | `id` | azonosító, elsődleges kulcs |
| | `name`, `species` | név és faj (`kutya`, `macska`, …); két állatnak lehet ugyanaz a neve |
| | `birth_year` | születési év; `NULL`, ha nem ismert |
| | `arrived_on` | mikor került a menhelyre |
| | `photo` | a kép fájlneve; `NULL`, ha nincs kép |
| | `adopted_on` | mikor került gazdához; `NULL`, amíg gazdára vár |
| `treatments` | `id`, `animal_id` | azonosító, és hogy melyik állat kezelése (idegen kulcs) |
| | `treated_on`, `description`, `cost` | dátum, a kezelés neve, költség forintban |

---

## 9.1 Állatmenhely: keresés az adatbázisban

**Cél:** az állatok listája táblázatban, fajra, névrészletre és a gazdára várókra szűrve. A szűrést nem a programod végzi, hanem az adatbázis.

**UI-vázlat:**

<!-- pdf-svg-begin: img/wf_shelter.svg -->
```text
┌─ Állatmenhely ─────────────────────────────────────────────────────────────┐
│ Faj: [(minden faj) ▼]  Név: [névrészlet]  (Keres)  [ ] csak a gazdára várók│  ← Panel
│ ┌─────────┬────────┬──────────┬──────────────┬────────────────┐            │
│ │ Név     │ Faj    │ Született│ Érkezett     │ Gazdához került│            │
│ ├─────────┼────────┼──────────┼──────────────┼────────────────┤            │
│ │ Bodri   │ kutya  │     2019 │ 2026. 02. 11.│ –              │            │
│ │ Füles   │ nyúl   │     2025 │ 2026. 07. 31.│ 2026. 09. 06.  │            │
│ │ Mici    │ macska │        ? │ 2026. 06. 21.│ –              │            │
│ │ ...     │ ...    │      ... │ ...          │ ...            │            │
│ └─────────┴────────┴──────────┴──────────────┴────────────────┘            │
│ «16 állat»                                                                 │
└────────────────────────────────────────────────────────────────────────────┘
```
<!-- pdf-svg-end -->

**Vezérlők:**

| Példanév | Típus | Beállítás |
|---|---|---|
| `FrmShelter` | Form | Text: `Állatmenhely`; AcceptButton: `btnSearch` |
| `pnlSearch` | Panel | felül; ezen vannak a keresés vezérlői |
| `cmbSpecies` | ComboBox | DropDownStyle: `DropDownList`; elemei kódból |
| `txtNamePart` | TextBox | |
| `btnSearch` | Button | Text: `Keres` |
| `chkWaitingOnly` | CheckBox | Text: `csak a gazdára várók` |
| `dgvAnimals` | DataGridView | öt oszlop: `colName`, `colSpecies`, `colBirthYear`, `colArrived`, `colAdopted`; csak olvasható, a beállítások, mint a 6.1-ben |
| `lblStatus` | Label | Text: üres |

**Adatfájl:** [`shelter.db`](data/shelter.db), a projekt `data` mappájában (4.1). A program módosítani is fogja, ezért az eredetiből tegyél el egy példányt.

> **Új elem: az SQLite csomagja**
>
> - Az adatbázis-kezelés osztályai külön csomagban vannak. *Solution Explorer*, jobb kattintás a projekten, *Manage NuGet Packages… → Browse*, a keresett név: `Microsoft.Data.Sqlite`. A *Version* listából a legfrissebb **10.0.x** változatot válaszd, mert a projekted .NET 10-es, majd *Install*.
> - A csomagot használó fájl elejére: `using Microsoft.Data.Sqlite;`

> **Új elem: az adatbázis külön osztályban**
>
> - Az SQL-utasítások ne a Form eseménykezelőiben legyenek. Készíts egy `ShelterDb` osztályt: minden kérdésnek egy metódusa van, ami kész objektumokat ad vissza. A Form nem tudja, milyen adatbázisból jön az adat, és ez a 9.4-ben még jól jön.
> - Minden metódus saját kapcsolatot nyit, és a `using` a végén lezárja. Ezt a két sort érdemes egyszer megírni:
>
> ```csharp
> public class ShelterDb
> {
>     private const string ConnectionString = "Data Source=..\\..\\..\\data\\shelter.db;Mode=ReadWrite";
>
>     private static SqliteConnection Open()
>     {
>         SqliteConnection connection = new(ConnectionString);
>         connection.Open();
>         return connection;
>     }
>
>     // ide kerülnek a lekérdezések
> }
> ```
>
> - A `Mode=ReadWrite` azt jelenti: csak meglévő fájlt nyiss meg. Nélküle az SQLite a hiányzó fájl helyett szó nélkül létrehozna egy üreset, és a hibaüzenet félrevezető lenne: `no such table: animals`.

> **Új elem: egy lekérdezés, egy metódus**
>
> A fajok listája a ComboBoxhoz. A `DISTINCT` miatt minden faj egyszer szerepel:
>
> ```csharp
> public List<string> GetSpecies()
> {
>     using SqliteConnection connection = Open();
>     using SqliteCommand command = connection.CreateCommand();
>     command.CommandText = "SELECT DISTINCT species FROM animals ORDER BY species";
>
>     List<string> species = [];
>     using SqliteDataReader reader = command.ExecuteReader();
>     while (reader.Read())
>     {
>         species.Add(reader.GetString(0));
>     }
>     return species;
> }
> ```

> **Új elem: szűrés, amelynek nem minden feltétele kell mindig**
>
> Amit a felhasználó ír be, az **mindig paraméterben** megy az adatbázisnak, sohasem az SQL szövegébe fűzve. Az SQL szövege ettől még összerakható darabokból, ha a darabokat te írtad:
>
> ```csharp
> command.CommandText = @"
>     SELECT id, name, species, birth_year, arrived_on, photo, adopted_on
>     FROM animals
>     WHERE name LIKE @name";
> command.Parameters.AddWithValue("@name", "%" + namePart + "%");
> if (species != "")
> {
>     command.CommandText += " AND species = @species";
>     command.Parameters.AddWithValue("@species", species);
> }
> // … a gazdára várók feltétele: adopted_on IS NULL …
> command.CommandText += " ORDER BY name, id";
> ```
>
> Üres névrészletnél a minta `%%`, ami minden névre illik, ezért ehhez nem kell külön elágazás. A paraméter neve előtt itt `@` áll, mert ezt az SQLite és a MySQL is érti.

> **Új elem: hiányzó érték (`NULL`)**
>
> - Az olvasó `GetInt32`, `GetString` és `GetDateTime` metódusa **kivételt dob**, ha a mező `NULL`. Előbb kérdezd meg:
>
> ```csharp
> BirthYear = reader.IsDBNull(3) ? null : reader.GetInt32(3),
> ```
>
> - Az osztályban az ilyen tulajdonság típusa `int?`, `string?` vagy `DateTime?`. A kérdőjel jelzi, hogy `null` is lehet.
> - A felhasználónak a hiányt is meg kell mutatni valahogy: `animal.BirthYear?.ToString() ?? "?"`. Olvasd így: ha van érték, szöveggé alakítom, ha nincs, legyen `?`.

**Működés:**

1. Írj egy `Animal` osztályt a tábla oszlopainak megfelelő tulajdonságokkal (`Id`, `Name`, `Species`, `BirthYear`, `ArrivedOn`, `Photo`, `AdoptedOn`), és a `ShelterDb` osztályban egy `GetAnimals(string species, string namePart, bool waitingOnly)` metódust, ami `List<Animal>` listát ad vissza.
2. Induláskor a ComboBoxba kerül a `(minden faj)`, utána az adatbázisban előforduló fajok, és megjelenik az összes állat.
3. A *Keres* gomb (vagy **Enter**), a faj választása és a pipa átkapcsolása ugyanazt a metódust hívja: lekérdezi, ami az éppen beállított feltételeknek megfelel, és újratölti a táblázatot.
4. Minden sor `Tag`-jébe kerüljön bele az állat (6.2), és a feltöltés végén ne legyen kijelölt sor.
5. Ismeretlen születési év helyén `?`, a gazdára várók utolsó oszlopában `–` áll. Az állapotsor: `16 állat`.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Elindítod | `16 állat`; Morzsi és Mici születési éve `?` |
| A faj `macska` | `7 állat` |
| Bepipálod: *csak a gazdára várók* | `6 állat` (Mázli eltűnt) |
| Minden faj, pipa nélkül, a név `zs`, **Enter** | Morzsi, Zsömle |
| A név `' OR 1=1 --` | `0 állat`: a beírt szöveg nem lett az utasítás része |
| A név `%` | `16 állat`: a mintában a `%` továbbra is „bármi” |
| A név `maz`, majd `MÁZ` | mindkétszer `0 állat`, pedig van Mázli. Az SQLite `LIKE` művelete csak az angol ábécé betűinél nem különbözteti meg a kis- és nagybetűt, az `a` és az `á` pedig két külön betű |
| Megnézed a sorrendet | Morzsi után jön Mázli, és a lista végén áll Árnyék és Ödön. Az SQLite a betűk kódja szerint rendez, és az ékezeteseké nagyobb |
| A *Név* fejlécre kattintasz | jó a sorrend: itt már a DataGridView rendez, a magyar ábécé szerint |
| Átnevezed a `shelter.db` fájlt, és elindítod | `SqliteException`: `SQLite Error 14: 'unable to open database file'` |

**Továbbfejlesztési lehetőségek:**

- A táblázat a legrégebben várakozó állattal kezdődjön (`ORDER BY arrived_on`). Miért jó itt, hogy a dátum `2026-02-11` alakban van az adatbázisban?
- A ComboBoxban a faj mellett a darabszám is látszódjon: `macska (7)`. Az SQL-ben ehhez `GROUP BY` kell. Ne feledd, hogy a szűréshez továbbra is a faj neve kell!
- A keresés találja meg a `maz` szövegre is Mázlit. Ezt az SQLite nem tudja, a C# igen: kérd le a fajra szűrt listát, és a nevet a programban vizsgáld.

---

## 9.2 Állatmenhely: kezelések és kép

**Cél:** a kijelölt állat képe és kezelései is megjelennek. A kezelések egy másik táblában vannak, a képek pedig a `data` mappában, az adatbázis csak a fájl nevét tárolja.

**UI-vázlat:**

<!-- pdf-svg-begin: img/wf_shelter_details.svg -->
```text
┌─ Állatmenhely ─────────────────────────────────────────────────────────────────┐
│ Faj: [(minden faj) ▼] Név: [névrészlet]  (Keres)  [ ] csak a gazdára várók     │
│ ┌─────────┬────────┬─────┐  ┌───────────────┐                                  │
│ │ Név     │ Faj    │ ... │  │               │                                  │
│ ├─────────┼────────┼─────┤  │    (kép)      │                                  │  ← PictureBox
│ │ Bodri   │ kutya  │ ... │  │               │                                  │
│ │ Bodri   │ kutya  │ ... │  └───────────────┘                                  │
│ │>Cirmos  │ macska │ ... │  ┌──────────────┬─────────────────────┬───────────┐ │
│ │ Csibész │ kutya  │ ... │  │ Dátum        │ Kezelés             │Költség(Ft)│ │
│ │ Füles   │ nyúl   │ ... │  ├──────────────┼─────────────────────┼───────────┤ │
│ │ Lusta   │ macska │ ... │  │ 2026. 03. 03.│ általános vizsgálat │     6 500 │ │
│ │ ...     │ ...    │ ... │  │ 2026. 03. 20.│ ivartalanítás       │    22 000 │ │
│ └─────────┴────────┴─────┘  └──────────────┴─────────────────────┴───────────┘ │
│ «16 állat»                  «Cirmos: 2 kezelés, összesen 28 500 Ft»            │
└────────────────────────────────────────────────────────────────────────────────┘
```
<!-- pdf-svg-end -->

**Új vezérlők:**

| Példanév | Típus | Beállítás |
|---|---|---|
| `picPhoto` | PictureBox | SizeMode: `Zoom`; BorderStyle: `FixedSingle` |
| `lblPhoto` | Label | a kép alatt; Text: üres |
| `dgvTreatments` | DataGridView | három oszlop: `colTreatedOn`, `colDescription`, `colCost`; csak olvasható |
| `lblTreatments` | Label | Text: üres |

**Adatfájlok:** a [`shelter.db`](data/shelter.db) mellé hét kép: [`arnyek.png`](data/arnyek.png), [`bodri.png`](data/bodri.png), [`cirmos.png`](data/cirmos.png), [`mazli.png`](data/mazli.png), [`mici.png`](data/mici.png), [`tapsi.png`](data/tapsi.png), [`zsomle.png`](data/zsomle.png).

> **Új elem: fő tábla és részletei**
>
> - Két táblázat, amelyek közül a második azt mutatja, ami az első kijelölt sorához tartozik: ezt az elrendezést *master–detail* néven találod meg a leírásokban. Nem külön vezérlő, csak a `SelectionChanged` esemény (6.2) és egy második lekérdezés: `WHERE animal_id = @animalId`.
> - A kijelölt állatra több helyen is szükséged lesz, ezért legyen rá metódus:
>
> ```csharp
> private Animal? SelectedAnimal()
> {
>     if (dgvAnimals.SelectedRows.Count == 0)
>     {
>         return null;
>     }
>     return dgvAnimals.SelectedRows[0].Tag as Animal;
> }
> ```
>
> - Az `as` megpróbálja `Animal` típusként kezelni az értéket. Ha nem az (például a `Tag` még üres), az eredmény `null`, és nem kivétel.
> - A kezeléseket az állat `Id`-je alapján kérdezd le, ne a neve alapján: két Bodri is van.

**Működés:**

1. Írj egy `Treatment` osztályt (`TreatedOn`, `Description`, `Cost`), és a `ShelterDb` osztályban egy `GetTreatments(int animalId)` metódust, dátum szerint rendezve.
2. Ha a kijelölés változik, frissül a kép, a kezelések táblázata és alatta az összesítés: `Cirmos: 2 kezelés, összesen 28 500 Ft`. Ha nincs kijelölt sor (például keresés után), mindhárom üres.
3. A képnél **három** eset van. Ha van fájlnév és fájl: a kép látszik. Ha a fájlnév `NULL`: `nincs kép`. Ha van fájlnév, de a fájl hiányzik: `hiányzó fájl: szello.png`. Az utóbbi kettőnél a PictureBox üres.
4. A régi képet szabadítsd fel (8.2). Az utolsót a program bezárásakor (`FormClosed`).

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Elindítod | nincs kép, a kezelések táblázata üres |
| Az első Bodri (2019) | kép; `Bodri: 3 kezelés, összesen 37 500 Ft` |
| A második Bodri (2024) | `nincs kép`; `Bodri: 2 kezelés, összesen 9 700 Ft` |
| Szellő | `hiányzó fájl: szello.png`; `3 kezelés, összesen 31 000 Ft` |
| Zokni | `Zokni: 0 kezelés, összesen 0 Ft`, és nincs hiba |
| A *Név* fejlécre kattintasz, majd Cirmosra | Cirmos adatai: átrendezés után is a jó állaté |
| A faj `teknős`, miközben Cirmos van kijelölve | a kép és a kezelések eltűnnek |

**Továbbfejlesztési lehetőségek:**

- Az összeget számolja az adatbázis: `SELECT SUM(cost) FROM treatments WHERE animal_id = @animalId`. Próbáld ki Zoknival! Üres eredménynél a `SUM` értéke nem 0, hanem `NULL`, amit az `ExecuteScalar` `DBNull.Value` alakban ad vissza.
- A fő táblázatban is látszódjon, hány kezelése volt az állatnak. Ehhez a két táblát össze kell kapcsolni; vigyázz, hogy Zokni is benne maradjon (`LEFT JOIN`)!

---

## 9.3 Állatmenhely: módosítás

**Cél:** két gomb, ami ír az adatbázisba: az egyik rögzíti, hogy az állat gazdához került, a másik új kezelést vesz fel. A változás azonnal megmarad, menteni nem kell.

**UI-vázlat:**

<!-- pdf-svg-begin: img/wf_shelter_edit.svg -->
```text
┌─ Állatmenhely ─────────────────────────────────────────────────────────────────┐
│ Faj: [(minden faj) ▼] Név: [névrészlet]  (Keres)  [ ] csak a gazdára várók     │
│ ┌─────────┬────────┬─────┐  ┌───────────────┐                                  │
│ │ Név     │ Faj    │ ... │  │               │  (Gazdához került)               │
│ ├─────────┼────────┼─────┤  │    (kép)      │                                  │
│ │ Bodri   │ kutya  │ ... │  │               │                                  │
│ │ Bodri   │ kutya  │ ... │  └───────────────┘                                  │
│ │>Cirmos  │ macska │ ... │  ┌──────────────┬─────────────────────┬───────────┐ │
│ │ Csibész │ kutya  │ ... │  │ Dátum        │ Kezelés             │Költség(Ft)│ │
│ │ Füles   │ nyúl   │ ... │  ├──────────────┼─────────────────────┼───────────┤ │
│ │ Lusta   │ macska │ ... │  │ 2026. 03. 03.│ általános vizsgálat │     6 500 │ │
│ │ ...     │ ...    │ ... │  │ 2026. 03. 20.│ ivartalanítás       │    22 000 │ │
│ │         │        │     │  └──────────────┴─────────────────────┴───────────┘ │
│ │         │        │     │  «Cirmos: 2 kezelés, összesen 28 500 Ft»            │
│ └─────────┴────────┴─────┘  [új kezelés           ] [0      ▲▼]  ( Rögzít )    │  ← Panel
│ «16 állat»                                                                     │
└────────────────────────────────────────────────────────────────────────────────┘
```
<!-- pdf-svg-end -->

**Új vezérlők:**

| Példanév | Típus | Beállítás |
|---|---|---|
| `btnAdopt` | Button | Text: `Gazdához került`; Enabled: `False` |
| `pnlNewTreatment` | Panel | ezen van a következő három |
| `txtDescription` | TextBox | PlaceholderText: `új kezelés`; MaxLength: `100` (a 9.4 adatbázisában ennyi fér az oszlopba) |
| `nudCost` | NumericUpDown | Minimum: `0`; Maximum: `500000`; Increment: `500`; ThousandsSeparator: `True` |
| `btnAddTreatment` | Button | Text: `Rögzít`; Enabled: `False` |

> **Új elem: honnan tudod, hogy sikerült a módosítás?**
>
> Az `ExecuteNonQuery` azt adja vissza, **hány sor változott**. Használd ki:
>
> ```csharp
> public bool Adopt(int animalId, DateTime day)
> {
>     using SqliteConnection connection = Open();
>     using SqliteCommand command = connection.CreateCommand();
>     command.CommandText = "UPDATE animals SET adopted_on = @day WHERE id = @id AND adopted_on IS NULL";
>     command.Parameters.AddWithValue("@day", day.ToString("yyyy-MM-dd"));
>     command.Parameters.AddWithValue("@id", animalId);
>     return command.ExecuteNonQuery() == 1;
> }
> ```
>
> - A `WHERE id = @id` nélkül **minden** állat gazdához kerülne.
> - Az `adopted_on IS NULL` azért kell, mert az adatbázist más is használhatja. Lehet, hogy az állatot egy másik gépen már kiadták, csak a te táblázatod még a régi állapotot mutatja. Ilyenkor nem változik sor, az eredmény 0, és szólhatsz a felhasználónak.
> - A dátum `yyyy-MM-dd` alakban megy az adatbázisba: ebben az alakban van a többi is, és így szövegként is jól rendezhető.

> **Új elem: újratöltés után maradjon meg a kijelölés**
>
> Módosítás után a táblázatot újra lekérdezed, mert csak az biztos, ami az adatbázisban van. Az új sorok viszont új objektumok, a kijelölés elveszett. Keresd meg a sort az azonosító alapján:
>
> ```csharp
> private void SelectAnimal(int id)
> {
>     foreach (DataGridViewRow row in dgvAnimals.Rows)
>     {
>         if (row.Tag is Animal animal && animal.Id == id)
>         {
>             dgvAnimals.CurrentCell = row.Cells[0];      // ha nem látszik, oda is görget
>             row.Selected = true;
>             return;
>         }
>     }
> }
> ```
>
> Ha a sor már nincs a táblázatban, mert a szűrő kihagyja, nem történik semmi, és nem lesz kijelölt sor. Ez így jó.

**Működés:**

1. A `Gazdához került` gomb csak akkor kattintható, ha a kijelölt állat még gazdára vár; a `Rögzít` akkor, ha van kijelölt állat.
2. *Gazdához került*: rákérdez: `Biztosan gazdához került: Cirmos?`. *Igen* után a mai dátum kerül az adatbázisba, a táblázat újratöltődik, Cirmos kijelölve marad. Az állapot: `Cirmos gazdához került.`, illetve ha közben más már rögzítette: `Cirmos már korábban gazdához került.`
3. *Rögzít*: a beírt kezelés a mai dátummal bekerül a `treatments` táblába (`INSERT`), a kezelések táblázata frissül, a két mező kiürül. Üres névnél: `Írd be a kezelés nevét!`, és nem történik semmi.
4. Az **Enter** a keresés mezőiben a *Keres*, az új kezelés mezőiben a *Rögzít* gombot nyomja meg. Az AcceptButton kódból is átállítható, a Panelnek pedig van `Enter` és `Leave` eseménye: akkor futnak le, amikor a kurzor valamelyik rajta lévő vezérlőbe kerül, illetve elhagyja a Panelt.

   ```csharp
   private void PnlNewTreatment_Enter(object? sender, EventArgs e) => this.AcceptButton = btnAddTreatment;
   ```

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Kijelölöd Zsömlét | a *Gazdához került* szürke, a *Rögzít* nem |
| Cirmos, *Gazdához került*, *Nem* | nem változik semmi |
| Ugyanez, *Igen* | Cirmos sorában a mai dátum, Cirmos kijelölve maradt, a gomb szürke |
| Csak a gazdára várók, Tapsi, *Gazdához került*, *Igen* | Tapsi eltűnik a listából, nincs kijelölt sor, a részletek üresek |
| Zokni, `féreghajtás`, 3200, **Enter** | `Zokni: 1 kezelés, összesen 3 200 Ft` |
| A kezelés neve `x'); DROP TABLE animals; --` | bekerül kezelésként, a tábla megmarad. Miért? |
| Kétszer indítod el a programot (a másodikat a Fájlkezelőből, a `bin` mappából), mindkettőben kijelölöd Pamacsot, és mindkettőben gazdához adod | a másodiknál `Pamacs már korábban gazdához került.` |
| Bezárod, és újra elindítod | a változások megmaradtak |

**Továbbfejlesztési lehetőségek:**

- *Új állat…*: saját párbeszédablak (8.3) névvel, fajjal és születési évvel. Ha az év nem ismert, `NULL` kerüljön az adatbázisba. A paraméter értéke ilyenkor nem `null`, hanem `DBNull.Value`.
- Kezelés törlése. Mi legyen, ha egy állatot is törölni lehet, amelyiknek vannak kezelései? Próbáld ki, mit válaszol az adatbázis!
- *Visszavonás* gomb az utoljára gazdához adott állatra.

---

## 9.4 Állatmenhely: kiszolgálós adatbázis

**Cél:** ugyanez a program MySQL adatbázissal. Az ablak nem változik, a `ShelterDb` osztályban is csak néhány szó. Ami új: a kiszolgáló nem mindig érhető el, és a program ettől nem állhat le.

**Új vezérlő:** `btnReconnect`, Button; Text: `Újra`; Visible: `False`.

**Adatfájl:** [`shelter.sql`](data/shelter.sql): létrehozza a `shelter` nevű adatbázist, a két táblát, és feltölti őket. Akárhányszor lefuttatható, mindig az eredeti állapotot állítja vissza.

> **Új elem: az adatbázis elkészítése a kiszolgálón**
>
> 1. Indítsd el a kiszolgálót: a XAMPP vezérlőpultján a *MySQL* sorában *Start*, és a phpMyAdminhoz az *Apache* sorában is.
> 2. A böngészőben: `http://localhost/phpmyadmin`, *Importálás* fül, válaszd ki a `shelter.sql` fájlt, és indítsd el az importálást.
> 3. Bal oldalt megjelenik a `shelter` adatbázis, benne az `animals` tábla 16 sorral.
>
> A XAMPP valójában MariaDB kiszolgálót indít. Ez a MySQL-ből nőtt ki, és a programod számára itt nincs különbség.

> **Új elem: MySqlConnector**
>
> - A csomag neve `MySqlConnector`, telepítése, mint a 9.1-ben. Ennek saját számozása van, ezért itt a legfrissebb kiadott (nem *prerelease*) változat a jó. Van hasonló nevű másik is (`MySql.Data`), azzal ne keverd össze.
> - Az osztályok nevének az eleje más, a munkájuk ugyanaz:
>
> | SQLite | MySQL |
> |---|---|
> | `using Microsoft.Data.Sqlite;` | `using MySqlConnector;` |
> | `SqliteConnection`, `SqliteCommand`, `SqliteDataReader` | `MySqlConnection`, `MySqlCommand`, `MySqlDataReader` |
> | `SqliteException` | `MySqlException` |
> | `Data Source=…\\shelter.db;Mode=ReadWrite` | `Server=localhost;Database=shelter;User ID=root;Password=` |
>
> - A kapcsolati szövegben most nem fájl van, hanem az, hogy melyik gépen (`localhost`: ez a gép), melyik adatbázis és ki kérdezi. A XAMPP alapbeállításában a `root` jelszava üres.

> **Új elem: egy helyen kezelt hibák**
>
> Az adatbázishoz nyolc eseménykezelőd is hozzáfér, és a kapcsolat bármelyik közben megszakadhat. Ne írj nyolc `try`–`catch` szerkezetet, elég egy:
>
> ```csharp
> private void UseDatabase(Action work)
> {
>     try
>     {
>         work();
>     }
>     catch (MySqlException ex)
>     {
>         if (ex.ErrorCode is MySqlErrorCode.UnableToConnectToHost
>             or MySqlErrorCode.UnknownDatabase or MySqlErrorCode.AccessDenied)
>         {
>             SetConnected(false);
>             lblStatus.Text = "Nincs kapcsolat az adatbázissal.";
>         }
>         MessageBox.Show(ErrorMessage(ex), "Állatmenhely", MessageBoxButtons.OK, MessageBoxIcon.Error);
>     }
> }
>
> private void BtnSearch_Click(object? sender, EventArgs e) => UseDatabase(ShowAnimals);
> ```
>
> - Az `Action` típusú paraméter **egy metódus**: olyan, aminek nincs paramétere, és nem ad vissza értéket. A `UseDatabase(ShowAnimals)` a `ShowAnimals` metódust adja át, zárójel nélkül, tehát itt még nem hívja meg. Majd a `work();` sor hívja.
> - A hiba okát a kivétel `ErrorCode` tulajdonsága mondja meg. Nem minden hiba jelent megszakadt kapcsolatot: ha például egy szöveg hosszabb, mint amennyi az oszlopba fér, csak az az egy művelet nem sikerült, és tovább lehet dolgozni.
> - A felhasználónak ne az angol hibaüzenetet mutasd, hanem azt, hogy mit tehet:
>
> ```csharp
> private static string ErrorMessage(MySqlException ex) => ex.ErrorCode switch
> {
>     MySqlErrorCode.UnableToConnectToHost => "Az adatbázis-kiszolgáló nem érhető el. Elindítottad?",
>     MySqlErrorCode.UnknownDatabase => "Nincs shelter nevű adatbázis. Futtasd le a shelter.sql fájlt!",
>     MySqlErrorCode.AccessDenied => "A kiszolgáló nem fogadta el a felhasználónevet vagy a jelszót.",
>     _ => $"Adatbázishiba: {ex.Message}"
> };
> ```

**Működés:**

1. Vidd át a 9.3 feladatot egy új projektbe (a leírás az 1. fejezet elején van), és állítsd át a `ShelterDb` osztályt. Az SQL-utasításokhoz nem kell nyúlni.
2. Minden eseménykezelő, ami az adatbázishoz nyúl, a `UseDatabase` metóduson át dolgozik.
3. `SetConnected(false)`: a keresés Panelje és a két módosító gomb nem kattintható, és megjelenik az *Újra* gomb. `SetConnected(true)`: a keresés használható, az *Újra* eltűnik. Ezt a sikeres lekérdezés végén hívd meg.
4. *Újra*: ugyanaz történik, mint induláskor.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Elindítod | `16 állat`; a 9.2 és a 9.3 próbái itt is ugyanazt adják |
| A név `maz`, majd `MÁZ` | mindkétszer Mázli (a 9.1-ben egyik sem) |
| A név `ö` | Ödön, Szellő, Zsömle: a MySQL-nek ebben a beállításban az `ö` és az `ő` is egyezik |
| A sorrend | Árnyék az első, Zsömle az utolsó: az adatbázis a magyar ábécé szerint rendez |
| Leállítod a MySQL-t, és elindítod a programot | az ablak megjelenik, hibaüzenet, *Újra* gomb. A kapcsolódás néhány másodpercig is eltarthat |
| Elindítod a MySQL-t, *Újra* | `16 állat`, minden működik |
| A program futása közben állítod le, és kijelölsz egy állatot | hibaüzenet, a program fut tovább |
| Kiveszed a `txtDescription` MaxLength beállítását, és 150 betűs kezelést rögzítesz | a XAMPP alapbeállításával nincs hibaüzenet, de csak 100 betű marad a névből: ezért kell a MaxLength. Szigorú módban futó kiszolgálónál `Adatbázishiba: …` jön, és a keresés meg a gombok továbbra is használhatók |
| A kapcsolati szövegben `Database=shelter2` | `Nincs shelter nevű adatbázis. …` |
| A kapcsolati szövegben `Password=abc` | `A kiszolgáló nem fogadta el a felhasználónevet vagy a jelszót.` |

Az ékezetek és a sorrend különbségét a `shelter.sql` egyik sora okozza: `COLLATE utf8mb4_hungarian_ci`. Ez mondja meg az adatbázisnak, hogyan hasonlítson össze két szöveget; a `ci` (case insensitive) jelentése: a kis- és nagybetű egynek számít.

**Továbbfejlesztési lehetőségek:**

- Két program egyszerre: indítsd el kétszer, és az egyikben adj gazdához egy állatot. A másik mikor veszi észre? Egy Timer (7.3) félpercenként újratölthetné a táblázatot. Mi történjen közben a kijelöléssel?
- Kapcsolódás közben az ablak nem reagál (7.3). A csomag metódusainak van várakozó párja is, például `OpenAsync`; ezek használatához az `async` és az `await` kell.

> **Háttér: hová kerül a jelszó?**
>
> Itt a kapcsolati szöveg a kódban van, mert a saját gépeden futó gyakorló kiszolgálónak nincs jelszava. Igazi kiszolgálónál ez hiba volna. A kóddal együtt a jelszó is felkerül a GitHubra, és a program használója is kiolvashatja a lefordított fájlból.
>
> Munkában a jelszó a kódon kívül van: beállítófájlban, ami nem kerül be a repóba, vagy a gép környezeti változójában. A legtöbb asztali program pedig nem is közvetlenül az adatbázissal beszél, hanem egy webes szolgáltatással (API), és csak az ismeri a jelszót.
