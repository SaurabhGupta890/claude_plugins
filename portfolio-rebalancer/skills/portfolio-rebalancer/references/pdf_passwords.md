# PDF Password Derivation — Indian financial documents

**Use this only if the person explicitly asks for help opening a locked PDF.** The default in
Phase 2 is to ask them to remove the password and re-upload — that's faster and keeps sensitive
identifiers out of the session. Only fall back to derivation on request.

Indian institutions use predictable password patterns (usually PAN + DOB combinations). Try them
with `qpdf` or PyMuPDF in the bash tool.

## Decryption command

```bash
# qpdf
qpdf --password="PASSWORD" --decrypt input.pdf output_decrypted.pdf && echo "OK: PASSWORD"

# PyMuPDF  (pip install pymupdf --break-system-packages)
python3 -c "
import fitz
doc = fitz.open('input.pdf')
print('OK' if doc.authenticate('PASSWORD') else 'FAIL')
"
```

## Step 0 — scan for an explicit hint first

If the email body or the PDF's own cover text is available, look for "password is…", "to open
this file…", "your PAN followed by date of birth", etc. If a pattern is stated, derive and try it
before brute-listing. If it works, remember the institution + pattern in memory so future runs
skip the loop.

## Patterns by document type (this skill's inputs)

Placeholders: `PAN` = uppercase PAN (e.g. `ABCDE1234F`), `DOB` = `DDMMYYYY`.

### CAS — CDSL / NSDL Consolidated Account Statement
1. `PAN` alone (most common) → e.g. `ABCDE1234F`
2. `PAN` lowercase
3. `DOB`

### CAMS / KFintech (Karvy) MF CAS
1. `PAN` uppercase
2. Email prefix (part before `@`)
3. `DOB`

### AIS / TIS / Form 26AS (Income Tax portal)
1. `PAN`(lowercase) + `DOB` with no separators → e.g. `abcde1234f01011985`
   (the IT portal states: PAN in lowercase + date of birth `DDMMYYYY`)
2. `PAN` uppercase + `DOB`
3. `DOB` alone (`DDMMYYYY`), and `DD/MM/YYYY`

### US broker statements (Schwab, Fidelity, Morgan Stanley at-work)
Usually **not** password-protected when exported from the portal. If one is:
1. It's typically opened at download with no password — re-export as an unprotected PDF or CSV.
2. If a password was set by the person, only they know it — ask.

### Bank statements (if used for cash balances)
- **Axis:** `PAN`+`DOB`, then `DOB`
- **HDFC:** `CustomerID`+`DOB`, then `PAN`+`DOB`, then `DOB`
- **ICICI/SBI:** `DOB` (`DDMMYYYY`), then account-last-4 + `DOB`

## Date-format fallbacks

If `DDMMYYYY` fails, also try `DD/MM/YYYY`, `DD-MM-YYYY`, `MMDDYYYY`, `YYYYMMDD`.

## Batch loop

```bash
PAN="ABCDE1234F"; DOB="01011985"
PWDS=("$PAN" "${PAN,,}" "${PAN,,}${DOB}" "${PAN}${DOB}" "$DOB")
for pdf in *.pdf; do for p in "${PWDS[@]}"; do
  qpdf --password="$p" --decrypt "$pdf" "${pdf%.pdf}_dec.pdf" 2>/dev/null && { echo "$pdf OK: $p"; break; }
done; done
```

## If everything fails

1. `qpdf --check input.pdf` to confirm it's actually encrypted (not corrupt).
2. Tell the person which document it is and what you tried.
3. Ask them to open it manually and either re-upload unlocked, or tell you the pattern (not the
   password itself — just "it's my PAN + DOB"). Then try that and remember it.

*Do not persist PAN or DOB to memory unless the person explicitly asks. They are consent-only
identifiers used for this task.*
