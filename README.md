# SLV Travels CRM

Run `python3 -m http.server 8000 --bind 127.0.0.1` from this directory and open http://127.0.0.1:8000 in a regular browser profile. No application dependencies required.

Add an enquiry for each trip. Edit the stage as the enquiry progresses. Booked value sums booked trips in INR. Follow-ups include today and earlier dates except lost enquiries. Clear or reschedule dates after contact.

Records stay in local storage for this browser profile and origin. Use the same address each time. Export regular backups before changing devices or clearing site data. Restore replaces all records. Keep backups private and outside the repository. This single-user prototype has no login, encryption or team sync. Use test data until appropriate access controls and storage protections are in place.

For the browser smoke test, run the server as above and run `python smoke.py` with Python Playwright and Chromium at /usr/bin/chromium.

## WhatsApp marketing

Open campaigns.html from the CRM or select WhatsApp beside an enquiry. The selection passes through session storage and does not establish consent. Check opt-ins and STOP requests separately. Drafts are local to this browser and destination. Staff link devices on the official WhatsApp Web site and send individually.

For a separate production deployment set businessNumber in config.js to a verified international number (digits only). Keep staff pages behind access controls. Review the sample offers. GitHub Pages serves only the non-sending demo in docs. Do not enter customer data there.
