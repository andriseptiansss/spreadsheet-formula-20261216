import os

TEXT = """Clean a whole column of messy emails in Google Sheets. Paste this in B2, no dragging down 500 rows:

=ARRAYFORMULA(IF(A2:A500="","",TRIM(LOWER(A2:A500))))

Example, column A in, column B out:
"  Sari@Gmail.com " -> sari@gmail.com
" BUDI@YAHOO.CO.ID" -> budi@yahoo.co.id
(blank) -> (blank)

When to use it: a customer list pasted from WhatsApp or email, caps and stray spaces everywhere, right before you dedupe it or mail-merge it. I used to fix these by hand on a Friday night, never again.

Error checklist:
- #REF! in B2? Something is sitting in B3:B500 and blocking the spill. Clear that range first.
- List longer than row 500? Change both 500s to the same bigger number.
- A space hiding before the @, like "sari @gmail.com", survives TRIM. Eyeball the @ signs once.
- Don't run it on amounts or phone numbers. TRIM turns numbers into text and your SUM stops counting them."""


def main():
    assert 1 <= len(TEXT) <= 1000
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT)
    except OSError:
        pass
    print(TEXT)


if __name__ == "__main__":
    main()
