# E-Book-Generator

Dies ist ein einfacher E-Book-Generator, der eine Textdatei (.txt, .docx, .pdf) und ein Cover-Bild in ein EPUB-E-Book umwandelt.

## Funktionen

- Konvertiert .txt, .docx und .pdf in EPUB.
- Verwendet ein vom Benutzer bereitgestelltes Cover-Bild.
- Formatiert das E-Book mit einer benutzerdefinierten CSS-Datei.
- Fügt Ornamente zwischen den Kapiteln hinzu, um das Leseerlebnis zu verbessern.
- Unterstützt die Aufteilung in Kapitel über ein benutzerdefiniertes Trennzeichen (`---` in einer neuen Zeile).

## Anforderungen

Die erforderlichen Python-Bibliotheken sind in der Datei `requirements.txt` aufgeführt. Sie können sie mit dem folgenden Befehl installieren:

```bash
pip install -r requirements.txt
```

## Verwendung

Das Programm wird über eine grafische Benutzeroberfläche (GUI) gesteuert.

1.  **Starten Sie die Anwendung**, indem Sie das Skript `gui.py` ausführen:
    ```bash
    python gui.py
    ```
2.  **Füllen Sie die Felder aus:**
    -   **Titel:** Geben Sie den Titel Ihres E-Books ein.
    -   **Autor:** Geben Sie den Autor Ihres E-Books ein.
3.  **Wählen Sie die Dateien aus:**
    -   Klicken Sie auf **"Durchsuchen..."** neben "Inhaltsdatei", um Ihre Textdatei (.txt, .docx, .pdf) auszuwählen.
    -   Klicken Sie auf **"Durchsuchen..."** neben "Coverbild", um Ihr Coverbild (.jpg, .png) auszuwählen.
4.  **Generieren Sie das E-Book:**
    -   Klicken Sie auf den Button **"E-Book generieren"**.
    -   Es öffnet sich ein Dialogfenster, in dem Sie den Speicherort und den Dateinamen für Ihr E-Book festlegen können.
5.  **Fertig!** Sie erhalten eine Benachrichtigung, wenn das E-Book erfolgreich erstellt wurde.

## Kapitelaufteilung

Um Ihr E-Book in Kapitel zu unterteilen, fügen Sie `---` in einer separaten Zeile in Ihre Textdatei ein, wo immer ein neues Kapitel beginnen soll. Wenn kein Trennzeichen gefunden wird, wird der gesamte Text als ein einziges Kapitel behandelt.

## Ornamente

Am Ende jedes Kapitels wird zur visuellen Auflockerung ein zufälliges Ornament aus einem vordefinierten Satz von Symbolen eingefügt.
