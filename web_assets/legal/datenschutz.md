# Datenschutzerklärung

## 1. Verantwortlicher

Verantwortlich für die *Datenverarbeitung*:

Asaf Aron Schuft  
Ernst Thälmann-Ring 5b  
17491 Greifswald  
Deutschland  

E-Mail: [kontakt-ueber-datenschutz@asaeppel.dev](mailto:kontakt-ueber-datenschutz@asaeppel.dev)

## 2. Zweck der Datenverarbeitung

Die Website [asaeppel.dev](https://asaeppel[.]dev) sowie ihre Subdomains dienen der privaten Softwareentwicklung, Kommunikation und Datenverwaltung. Hierzu werden folgende Dienste betrieben:

- **Webserver (Caddy)** unter [asaeppel.dev](https://asaeppel[.]dev) sowie [public.asaeppel.dev](https://public[.]asaeppel[.]dev) zur Auslieferung **statischer Webseiten** bzw.
des *öffentlichen Dateiverzeichnisses* und als **Reverse-Proxy**
- **Forgejo** unter [code.asaeppel.dev](https://code[.]asaeppel[.]dev) für **Versionsverwaltung** und **Softwareprojekte** (vorgeschaltet durch **Anubis**
als *kryptografischer* **Proof-of-Work-Bot-Schutz**, der ein technisch *notwendiges* **Sitzungs-Cookie** setzt)
- **SFTPGo** unter [sftpgo-web-client.asaeppel.dev](https://sftpgo-web-client[.]asaeppel[.]dev) (sowie per SFTP (**sftp.asaeppel.dev**) und FTP (**ftp.asaeppel.dev**))
zur **Dateiverwaltung** und Bereitstellung des öffentlichen **Downloadbereichs** (inkl. *anonymem* FTP-Lesemodus)
- **Matrix-Synapse & LiveKit** unter [matrix.asaeppel.dev](https://matrix[.]asaeppel[.]dev) für **föderierte Kommunikation** sowie
**Audio-/Videokonferenzen** (**ohne** öffentliche Registrierung)

## 3. Verarbeitete Daten

Beim Zugriff auf den Server werden *automatisch* folgende Daten **verarbeitet**:

- **IP-Adresse**
- **Datum und Uhrzeit** des Zugriffs
- **HTTP-Header-Informationen**
- **SSH-Schlüssel** (für allgemeine SSH-Verbindungen und Git-Zugriff)
- **Repository-Inhalte**
- **Log-Dateien** des Servers
- **technische Metadaten** (z.B. Browsertyp, Git-Client)

Bei der Registrierung werden *zusätzlich* folgende Daten verarbeitet:

- **Benutzername**
- **E-Mail-Adresse**
- **Passwort** (*kryptografisch gehasht* mit Salt, nicht im Klartext)

## 4. E-Mail-Benachrichtigungen

Forgejo versendet **E-Mails**, z.B. bei

- **Repository-Aktivität**
- **Benachrichtigungen**
- **Systemmeldungen**

Hierbei wird ausschließlich die vom Nutzer *hinterlegte* E-Mail-Adresse verwendet.
Der technische **E-Mail-Versand** erfolgt über unseren Mail-Provider (**IONOS SE, Deutschland**).

## 5. Deaktivierte Dienste

Folgende Funktionen sind *deaktiviert*:

- **OpenID Login** sowie **Logout**
- **OAuth Login**
- **Gravatar-Integration**

Forgejo unterstützt zwar **OAuth2** für technische *Integrationen*, jedoch nicht als **Login-Verfahren**.
Es findet daher **keine** Datenübertragung an externe Identitäts- oder Avatar-Dienste statt.

## 6. Rechtsgrundlage

Die Verarbeitung erfolgt auf **Grundlage** von:

- **Art. 6 Abs. 1 lit. b DSGVO** (Nutzung des Dienstes)
- **Art. 6 Abs. 1 lit. f DSGVO** (berechtigtes Interesse an Sicherheit und Betrieb)

## 7. Speicherung und Löschung

Daten werden nur so lange *gespeichert*, wie es für den Betrieb des Servers **notwendig** ist.
Log-Dateien können automatisch *rotiert* oder *gelöscht* werden.

## 8. Weitergabe von Daten

Eine Weitergabe an Dritte zu **Werbe- oder Analysezwecken** findet nicht statt.
Eine technische Datenübermittlung erfolgt ausschließlich im **erforderlichen Rahmen** an:

- **den E-Mail-Provider** (IONOS SE) zum Versand von System-E-Mails,
- **beteiligte fremde Matrix-Homeserver** bei der Nutzung föderierter Räume,
- **den Dienst Shields.io** beim Abruf eingebundener Status-Badges (siehe Punkt 11).

## 9. Rechte der Nutzer

Autorisierte Nutzer haben folgende **Rechte**:

- **Auskunft**
- **Berichtigung**
- **Löschung**
- **Einschränkung**
- **Widerspruch**
- **Datenübertragbarkeit**

Anfragen können an die oben genannte **Kontaktadresse** gestellt werden.

## 10. Sicherheit

Der Server nutzt:

- **HTTPS**
- **SSH**
- **Firewall**
- **rollenbasierte Berechtigungen und Authentifizierung** (inkl. SSH-Keys und Anubis-Bot-Schutz)
- **regelmäßige Updates**

## 11. Externe Inhalte (Badge-Dienste)

Auf dieser Website werden **Status-Kennzeichnungen** (*Badges*) des externen Dienstes **Shields.io** eingebunden.
Beim Abruf dieser Badges wird eine *Verbindung zu den Servern von Shields.io* hergestellt.
Dabei können *technische Daten* wie die **IP-Adresse** und **Browser-Informationen** übertragen werden.

**Shields.io** ist ein Drittanbieter mit Sitz in den *USA*. Die *Datenverarbeitung* erfolgt auf Grundlage von
**Art. 6 Abs. 1 lit. f DSGVO** (berechtigtes Interesse an der Darstellung von Build-Status-Informationen).

Wenn Sie *nicht* möchten, dass Daten an **Shields.io** übertragen werden, rufen Sie die Website bitte **ohne externe Inhalte auf**
oder **deaktivieren** Sie die Anzeige externer Medien in Ihrem **Browser**.

## 12. Öffentliche Registrierung

Die **Registrierung** auf der **Forgejo-Instanz** (`code.asaeppel.dev`) ist öffentlich *möglich*;
für **Matrix** (`matrix.asaeppel.dev`) und **SFTPGo** ist hingegen **keine** öffentliche Registrierung verfügbar.

Zum **Schutz** vor *automatisierten Registrierungen* können technische **Maßnahmen** wie **Captcha-Abfragen** oder **Rate-Limits** eingesetzt werden.

## 13. Änderungen

Diese **Datenschutzerklärung** kann jederzeit angepasst werden. **Änderungen** treten mit *Veröffentlichung* in Kraft.

*Zuletzt aktualisiert: Januar 2027*
