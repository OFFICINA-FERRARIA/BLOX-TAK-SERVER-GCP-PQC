---

<div align="center">

### BLOX-TAK-SERVER-GCP-PQC

</div>

---

<div align="center">

<img src="2027-01-01.png" alt="BLOX-TAK-SERVER-GCP-PQC"/>

<br><br>

**WORK IN PROGRESS - PQC IN NEW REPO:**<br>
<a href="https://github.com/OFFICINA-FERRARIA/BLOX-TAK-SERVER-GCP-PQC">https://github.com/OFFICINA-FERRARIA/BLOX-TAK-SERVER-GCP-PQC</a>

</div>

---

# 🇺🇸 Security Policy — BLOX-TAK-SERVER-GCP-PQC

EN: https://lnkd.in/p/dvpTrsfd

PL: https://lnkd.in/p/dzisPakr

---

## 🇺🇸 Post-Quantum Cryptography (PQC) & HNDL Readiness

Following the **December 30, 2026 Joint Statement on Post-Quantum Cryptography** issued by **NSA, CISA, NIST, ODNI, and ONCD** — together with the updated transition milestones (**2027-12-31, 2028-12-31, 2032-12-31**) — the **#HNDL (Harvest Now, Decrypt Later)** threat is no longer merely theoretical.

The **#BLOX-#TAK-#SERVER-#GCP-#PQC** infrastructure follows a **defense-in-depth** and **crypto-agility** architecture, ensuring immediate protection at the network and access layers while awaiting native PQC integration across upstream components (TAK Server, ATAK, OpenSSH, and FIDO2 hardware tokens).

### Current Security Baseline (Pre-PQC Hardening)

* **Network Perimeter & Tunneling:** All traffic is encapsulated behind a **WireGuard VPN** with strict IP-restricted GCP firewall rules (`admin_ext_ip`). Optional full-tunnel mode is available for mission-critical operations.
* **Hardware-Backed Admin Access:** Mandatory **YubiKey (`ed25519-sk` / FIDO2)** authentication for all SSH administrative access, eliminating password logins. Backup hardware key and encrypted key handle storage are maintained.
* **Application Transport Layer:** EUD ↔ TAK Server communication operates over **mTLS / SSL (port 8089)** using custom Trust Store and Client Certificates (X.509).
* **Automated Auditing & Hygiene:** Continuous verification via automated **ClamAV** scans (`auditor_clamav.py`) and forensic-grade reporting (`auditor_smart.py`, `log_collector.py`, `report_finisher.py`).

### Strategic Migration Plan & Action Order (2026–2032+)

1. **Phase 1 — Immediate Tactical Countermeasure (Q4 2026 / Q1 2027)**
   * **Deploy Unique WireGuard PSKs:** Re-generate client tunnels with unique 256-bit `PresharedKey` (`wg genpsk`) values per EUD to mitigate **#HNDL** at the tunnel handshake layer (`Noise_IKpsk2_25519_ChaChaPoly_BLAKE2s`).
   * **Out-of-Band (OOB) Distribution & Rotation:** Distribute WireGuard configs / QR codes strictly via secure out-of-band channels (physical scan / offline transfer) and plan periodic PSK rotation.
2. **Phase 2 — OS & National Standards Tracking (Jan – Mar 2027)**
   * **Android Network Stack Update (Jan 2027):** Monitor Google Play System updates introducing hybrid **`X25519MLKEM768`** in TLS 1.3 (Conscrypt) and ECDSA P-384 prioritization on Android 12+, noting that raw/custom TLS sockets used for CoT streaming require upstream updates in ATAK.
   * **National PQC Registry (Mar 2027):** Align with Poland's *National Plan for Migration to Post-Quantum Cryptography* (Dec 3, 2026 recommendation), including the public list of quantum-resistant mechanisms launching **March 1, 2027**.
   * **WebPKI Changes (Mar 2027+):** Prepare for Android/Chrome deprecation of trust in public ECDSA P-256 root/intermediate CAs.
3. **Phase 3 — Ecosystem & Hardware Transition (2027 – 2028)**
   * **Cryptographic Inventory & Risk Analysis (by 2027-12-31):** Maintain dependency maps covering TAK Server (Java/OpenSSL), ATAK, OpenSSH, and WireGuard in alignment with **2027-12-31** and **2028-12-31** milestones.
   * **Hardware Key Upgrade:** Monitor the **YubiKey PQC Beta** (ML-DSA / ML-KEM) launched in November 2026 and plan hardware replacement once commercial GA models and OpenSSH PQC `-sk` support (`ML-DSA` / hybrid) mature.
   * **Upstream TAK Server / ATAK Updates:** Adopt native hybrid TLS 1.3 (`ML-KEM`) and post-quantum X.509 certificates (`ML-DSA`) once officially released by TAK Product Center. The existing port 8089 mTLS architecture remains unchanged.
4. **Phase 4 — Full Hybrid / PQC Compliance (2030 – 2032+)**
   * **Crypto-Agile Rollout:** Gradually replace classical cryptographic layers with hybrid and native PQC solutions **by June 30, 2030** (Polish KSC recommendation) and complete full alignment with **2032-12-31** international milestones without rebuilding the core infrastructure.

<details>

<summary>🇵🇱</summary>

## 🇵🇱 Gotowość na Kryptografię Postkwantową (PQC) i Zagrożenie HNDL

Po **wspólnym komunikacie z 2026-12-30 ws. kryptografii postkwantowej (PQC)** wydanym przez **#NSA, #CISA, #NIST, #ODNI oraz #ONCD** i zaktualizowanym harmonogramie (**2027-12-31, 2028-12-31, 2032-12-31**), zagrożenie **#HNDL (Harvest Now, Decrypt Later — „zbieraj teraz, odszyfruj później”)** przestało być wyłącznie teorią na przyszłość.

Infrastruktura **#BLOX-#TAK-#SERVER-#GCP-#PQC** została zaprojektowana w oparciu o podejście **defense-in-depth** oraz zasadę **kryptozwinności (*crypto-agility*)**, co zapewnia skuteczną ochronę na warstwie sieciowej i dostępowej już dziś — w oczekiwaniu na natywne wsparcie PQC po stronie dostawców oprogramowania (TAK Server, ATAK, OpenSSH oraz klucze sprzętowe FIDO2).

### Aktualny Stan Zabezpieczeń (Baza Pre-PQC)

* **Perymetr Sieciowy i Tunelowanie:** Cały ruch jest zamknięty za tunelem **WireGuard VPN** z rygorystycznymi regułami zapory GCP ograniczonymi do IP (`admin_ext_ip`). Dla operacji o znaczeniu krytycznym dostępny jest tryb *full-tunnel*.
* **Sprzętowy Dostęp Administracyjny:** Wymuszone uwierzytelnianie kluczem **YubiKey (`ed25519-sk` / FIDO2)** dla całego dostępu SSH (brak logowania hasłem). Utrzymywana jest kopia zapasowa klucza sprzętowego oraz zaszyfrowane uchwyty kluczy (*key handles*).
* **Warstwa Transportowa Aplikacji:** Komunikacja EUD ↔ TAK Server odbywa się przez **mTLS / SSL (port 8089)** z wykorzystaniem własnego *Trust Store* oraz certyfikatów klienta (X.509).
* **Zautomatyzowany Audyt i Higiena:** Ciągła weryfikacja środowiska za pomocą skanów **ClamAV** (`auditor_clamav.py`) oraz pakietu audytowego klasy *forensic* (`auditor_smart.py`, `log_collector.py`, `report_finisher.py`).

### Strategiczny Plan Działania i Kolejność Zmian (2026–2032+)

1. **Etap 1 — Natychmiastowa Ochrona Taktyczna (Q4 2026 / Q1 2027)**
   * **Wdrożenie unikalnych kluczy PSK w WireGuardzie:** Ponowne wygenerowanie tuneli dla każdego urządzenia końcowego (EUD) z unikalnym 256-bitowym kluczem `PresharedKey` (`wg genpsk`), co zamyka lukę **#HNDL** na poziomie uścisku dłoni (`Noise_IKpsk2_25519_ChaChaPoly_BLAKE2s`).
   * **Bezpieczna dystrybucja (Out-of-Band) i rotacja:** Przekazywanie konfiguracji / kodów QR wyłącznie bezpiecznym kanałem poza pasmem (fizyczne skanowanie offline) oraz okresowa rotacja kluczy PSK.
2. **Etap 2 — Monitorowanie Stosu Androida i Wykazów Krajowych (Styczeń – Marzec 2027)**
   * **Aktualizacje stosu sieciowego Androida (styczeń 2027):** Śledzenie aktualizacji systemu Google Play wprowadzających hybrydowe **`X25519MLKEM768`** w TLS 1.3 (Conscrypt) i priorytetyzację P-384 na Androidzie 12+ (z uwagą, że własne stosy TLS i surowe gniazda używane do strumieniowania CoT w ATAK wymagają aktualizacji po stronie twórców aplikacji).
   * **Krajowy wykaz mechanizmów PQC (marzec 2027):** Zgodność z *Krajowym planem migracji do kryptografii postkwantowej* (rekomendacja z 3 grudnia 2026 r.), w tym uruchomieniem publicznego wykazu bezpiecznych mechanizmów kwantoodpornych od **1 marca 2027 r.**
   * **Zmiany w zaufaniu WebPKI (marzec 2027+):** Przygotowanie na wycofanie zaufania w Androidzie/Chrome do publicznych certyfikatów głównych i pośrednich CA opartych na ECDSA P-256.
3. **Etap 3 — Przejście Ekosystemu i Sprzętu (2027 – 2028)**
   * **Inwentaryzacja zasobów kryptograficznych i analiza ryzyka (do 2027-12-31):** Utrzymanie mapy zależności dla TAK Server (Java/OpenSSL), ATAK, OpenSSH i WireGuard w zgodzie z terminami **2027-12-31** oraz **2028-12-31**.
   * **Wymiana kluczy sprzętowych (YubiKey PQC):** Monitorowanie programu **YubiKey PQC Beta** (ML-DSA / ML-KEM) uruchomionego w listopadzie 2026 r. oraz zaplanowanie fizycznej wymiany kluczy po premierze stabilnych modeli i dodaniu wsparcia `ML-DSA` / hybryd w OpenSSH.
   * **Aktualizacje TAK Server / ATAK:** Wdrożenie natywnego hybrydowego TLS 1.3 (`ML-KEM`) oraz certyfikatów X.509 (`ML-DSA`) po ich oficjalnym udostępnieniu przez TAK Product Center. Obecna architektura mTLS na porcie 8089 pozostaje bez zmian.
4. **Etap 4 — Pełna Zgodność Hybrydowa / PQC (2030 – 2032+)**
   * **Modułowa migracja (*crypto-agility*):** Stopniowa wymiana warstw klasycznych na rozwiązania hybrydowe i natywnie kwantoodporne **do 30 czerwca 2030 r.** (polska rekomendacja KSC) oraz pełne dostosowanie do międzynarodowych kamieni milowych **2032-12-31** bez przebudowy całej infrastruktury.

</details>

---

## 🇺🇸 Official References & Sources / 🇵🇱 Oficjalne Źródła i Odniesienia

* **USG Follow-up Joint Statement on Post-Quantum Cryptography (2026-12-30 — NSA, CISA, NIST, ODNI, ONCD):**  
  https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4687735/usg-follow-up-joint-statement-on-post-quantum-cryptography/
* **Krajowy plan migracji do kryptografii postkwantowej (PL — Ministerstwo Cyfryzacji / gov.pl, 2026-12-03):**  
  https://www.gov.pl/web/baza-wiedzy/krajowy-plan-migracji-do-kryptografii-postkwantowej
* **Securing Android's Network Connections for the Quantum Era (Android Developers Blog, 2026-12-29):**  
  https://developer.android.com/blog/posts/securing-androids-network-connections-for-the-quantum-era?hl=pl
* **BLOX-TAK-SERVER-GCP-PQC Repository README:**  
  https://github.com/OFFICINA-FERRARIA/BLOX-TAK-SERVER-GCP-PQC/blob/master/README.md

`#PQC` `#HNDL` `#YubiKey` `#Cybersecurity` `#TAKServer` `#GCP` `#InfoSec`

---

### Supported Versions

| Version | Supported |
| :--- | :--- |
| 1.0.0.1 | :white_check_mark: |

### Reporting a Vulnerability

#### [INCIDENT DOCS - GitHUB](https://github.com/LukeStriderGM/BLOX-TAK-SERVER-GCP_Early_Stage_Access/tree/master/INCIDENTS)
#### [INCIDENT DOCS - GoogleDrive](https://drive.google.com/drive/folders/1DIs_7qLvylskWJz5AfjN15lrO8ZnhSQx)

EN: https://www.linkedin.com/posts/lukebluelox_security-incident-analysis-and-action-plan-activity-7355203415456595968-vCLE

PL: https://www.linkedin.com/posts/lukebluelox_analiza-incydentu-bezpiecze%C5%84stwa-i-plan-dzia%C5%82ania-activity-7355204039061516288-Kf-P

<details>

<summary>🇵🇱 [Kliknij Trójkąt Po Lewej Stronie Aby Rozwinąć Opis w Języku Polskim]</summary>

# 🇵🇱 Polityka Bezpieczeństwa — BLOX-TAK-SERVER-GCP

### Wspierane Wersje

| Wersja | Wsparcie |
| :--- | :--- |
| 1.0.0.1 | :white_check_mark: |

### Zgłaszanie Podatności i Incydentów

#### [DOKUMENTACJA INCYDENTÓW - GitHUB](https://github.com/LukeStriderGM/BLOX-TAK-SERVER-GCP_Early_Stage_Access/tree/master/INCIDENTS)
#### [DOKUMENTACJA INCYDENTÓW - GoogleDrive](https://drive.google.com/drive/folders/1DIs_7qLvylskWJz5AfjN15lrO8ZnhSQx)

EN: https://www.linkedin.com/posts/lukebluelox_security-incident-analysis-and-action-plan-activity-7355203415456595968-vCLE

PL: https://www.linkedin.com/posts/lukebluelox_analiza-incydentu-bezpiecze%C5%84stwa-i-plan-dzia%C5%82ania-activity-7355204039061516288-Kf-P

</details>