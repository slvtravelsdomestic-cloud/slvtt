from playwright.sync_api import sync_playwright

with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path='/usr/bin/chromium')
    page = browser.new_page()
    page.set_default_timeout(3000)
    page.on('pageerror', lambda error: print(error))
    page.on('dialog', lambda dialog: dialog.accept())
    page.goto('http://127.0.0.1:8000')
    page.click('#add')
    for field, value in dict(customer='Test', phone='123456', place='Goa',
                             follow='2020-01-01', value='55000').items():
        page.fill(f'[name={field}]', value)
    page.click('form .primary')
    page.reload()
    assert page.inner_text('#dueCount') == '1'
    page.click('#due')
    page.click('text=Edit')
    page.select_option('[name=stage]', 'Booked')
    page.click('form .primary')
    assert page.inner_text('#total') == '₹55,000'
    page.fill('#search', 'Mumbai')
    assert page.is_visible('#empty')
    page.fill('#search', 'goa')
    with page.expect_download() as download:
        page.click('#backup')
    page.click('text=Edit')
    page.click('#remove')
    assert page.inner_text('#bookCount') == '0'
    page.set_input_files('#file', download.value.path())
    page.wait_for_selector('text=Goa')
    assert page.inner_text('#bookCount') == '1'
    browser.close()
