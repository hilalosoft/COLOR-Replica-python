
*** Settings ***
Library           ../resources/LocatorRepairer.py
Library           SeleniumLibrary
Suite Teardown    Close All Browsers

*** Variables ***
${BROWSER}        Chrome
${TIMEOUT}        3s
${LOCATOR5}        xpath=//a[contains(@class,'cta') and text()='View Details']

*** Test Cases ***
Collect descriptors for sparse attributes
    Open Browser   ${BASE_URL}/04-sparse.html    ${BROWSER}
    LocatorRepairer.insert_element    LOCATOR5
    Wait Until Element Is Visible    ${LOCATOR5}    ${TIMEOUT}
    Click Element    ${LOCATOR5}
