# Project Extension Ticketnumber Präfix

Erweitert das Odoo Modul "Project" um automatische Ticketnummerierung je Projekt.  
Beispiel: `[OIM-15] Ticketbeschreibung`

Jedes Projekt erhält ein Kürzel (Pflichtfeld).  
Beim Erstellen eines Tickets wird das Kürzel mit der nächsten freien Nummer kombiniert.  
Die Nummerierung erfolgt projektintern fortlaufend.  
Manuelle Änderungen am Prefix im Ticketnamen sind nicht erlaubt.

Jedes Ticket kann einem oder mehreren Reviewern zugewiesen werden.
Diese Reviewer werden per E-Mail benachrichtigt, wenn ihnen ein Ticket zugewiesen wird.
Jedes Ticket enthält einen Link zum Merge-Request, um direkt nachverfolgen zu können, wo der MR liegt.  