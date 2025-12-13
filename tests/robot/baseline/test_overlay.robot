
*** Settings ***
Library           ../resources/LocatorRepairer.py
Library           SeleniumLibrary
Suite Teardown    Close All Browsers

*** Variables ***
${BROWSER}        Chrome
${TIMEOUT}        3s
${LOCATOR3}    xpath=//button[@id='checkout']

*** Test Cases ***
Collect descriptors for overlay scenario
    [Documentation]    Baseline: element is clickable; changed page will add overlay
    Open Browser     ${BASE_URL}/03-overlay.html    ${BROWSER}
    LocatorRepairer.insert_element    LOCATOR3
    Wait Until Element Is Visible    ${LOCATOR3}    ${TIMEOUT}
    Click Element    ${LOCATOR3}
