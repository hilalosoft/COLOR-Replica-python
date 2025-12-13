
*** Settings ***
Library           ../resources/LocatorRepairer.py
Library           SeleniumLibrary
Suite Teardown    Close All Browsers

*** Variables ***
${BROWSER}        Chrome
${TIMEOUT}        3s
${LOCATOR6}        xpath=//button[@id='save']

*** Test Cases ***
Collect descriptors for stale element scenario
    Open Browser    ${BASE_URL}/06-stale.html    ${BROWSER}
    LocatorRepairer.insert_element    LOCATOR6
    Wait Until Element Is Visible    ${LOCATOR6}    ${TIMEOUT}
    Click Element    ${LOCATOR6}
