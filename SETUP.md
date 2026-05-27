# Snowflake MCP server pro GitHub Copilot

Tento balíček umožní GitHub Copilotu ve VS Code dotazovat se na tvou Snowflake databázi přímo přirozeným jazykem.

## Požadavky

- VS Code 1.99 nebo novější
- Rozšíření GitHub Copilot
- Python 3.9+ — stáhni z https://python.org
  Při instalaci zaškrtni **„Add Python to PATH"**

---

## Kde najdeš svoje Snowflake přihlašovací údaje

Nevíš, jaké je tvoje account ID nebo username? Postupuj podle kroků přímo ve Snowflake.

### 1 — Otevři menu účtu

Klikni na svoji ikonku / iniciály v **levém dolním rohu** Snowflake UI. Objeví se menu se jménem účtu. Klikni na **„View account details"**.

![Krok 1 – otevření menu účtu](images/Snowflake_mcp_credentials_step_1.png)

### 2 — Zkopíruj identifikátor účtu

V dialogu **Account Details** otevři záložku **Config File**. Uvidíš připravený config snippet. Hodnota u `account =` je tvůj identifikátor účtu — vypadá jako `ORGNAME-ACCOUNTNAME` (např. `TBRSEEC-BT87443`). Použij ji přesně tak, jak je, když se tě VS Code zeptá na **Account**.

Hodnota u `user =` je tvoje **uživatelské jméno**.

![Krok 2 – identifikátor účtu v záložce Config File](images/Snowflake_mcp_credentials_step_2.png)

### 3 — Zkontroluj databázi a schema

Ve stejném dialogu můžeš v rozbalovacích menu **Warehouse** a **Schema** ověřit, jakou databázi a schema chceš dotazovat. Výchozí hodnoty (`COMPUTE_WH`, `COURSES`, `SCH_TEROR`) jsou už nastavené správně pro tento kurz — když se tě VS Code zeptá, stačí stisknout Enter.

![Krok 3 – výběr databáze a schematu](images/Snowflake_mcp_credentials_step_3.png)

---

## Instalace na Windows

### Krok 1 — Nainstaluj Python balíčky

Otevři **Příkazový řádek** v této složce (klik pravým na složku → Open in Terminal) a spusť:

```
pip install -r requirements.txt
```

### Krok 2 — Otevři složku ve VS Code

```
code .
```

Nebo otevři VS Code a použij **File → Open Folder** a vyber tuto složku.

### Krok 3 — Zapni MCP server

1. Otevři Copilot Chat (`Ctrl+Alt+I`)
2. Přepni do režimu **Agent mode** (rozbalovací menu vedle vstupního pole)
3. Klikni na tlačítko **Tools** (ikona kladiva)
4. Najdi v seznamu **snowflake** a zapni ho
5. VS Code se tě postupně zeptá na přihlašovací údaje:
   - **Account** — tvoje Snowflake account ID, např. `myorg-myaccount`
   - **User** — tvoje Snowflake uživatelské jméno
   - **Password** — tvoje heslo *(uloží se bezpečně do Windows Credential Manager, nikam se nezapisuje do souboru)*
   - **Warehouse** — stiskni Enter pro výchozí hodnotu `COMPUTE_WH`
   - **Database** — stiskni Enter pro výchozí hodnotu `COURSES`
   - **Schema** — stiskni Enter pro výchozí hodnotu `SCH_TEROR`

VS Code si tvoje přihlašovací údaje zapamatuje — zeptá se jen jednou.

### Krok 4 — Začni se ptát

V Copilot Chat (Agent mode) piš dotazy v běžné češtině nebo angličtině:

```
Ukaž mi top 10 zemí podle počtu teroristických útoků
```

```
Které teroristické skupiny mají nejvíc obětí na útok?
```

```
Vypiš všechny dostupné tabulky
```

```
Popiš sloupce v tabulce TEROR
```

---

## Instalace na macOS

### Krok 1 — Nainstaluj Python balíčky

```bash
pip3 install -r requirements.txt
```

### Krok 2 — Otevři složku ve VS Code

```bash
code .
```

Soubor `.vscode/mcp.mac.json` je už nakonfigurovaný pro macOS — není potřeba nic měnit.

### Krok 3 — Zapni MCP server

Stejně jako u Windows v Kroku 3, jen použij `Cmd+Alt+I` pro otevření Copilot Chat.
Heslo se ukládá bezpečně do macOS Keychain.

### Krok 4 — Začni se ptát

Stejně jako u Windows v Kroku 4.

---

## Řešení problémů

**„pip is not recognized" / „pip není rozpoznán"**
Python nebyl při instalaci přidán do PATH. Spusť instalátor Pythonu znovu, zaškrtni „Add Python to PATH" a restartuj Příkazový řádek.

**„python not found" ve VS Code**
Zkus změnit `"command": "python"` na `"command": "py"` v souboru `.vscode/mcp.json`.

**Chyba připojení / přihlášení selhalo**
Dvakrát zkontroluj identifikátor účtu — má vypadat jako `orgname-accountname`, ne jako celá URL.

**Module not found (mcp nebo snowflake)**
Spusť znovu `pip install -r requirements.txt` a zkontroluj, že proběhl s hláškou „Successfully installed".
