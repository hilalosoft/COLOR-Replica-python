
*** Settings ***
Library           ../resources/LocatorRepairer.py
Library           SeleniumLibrary
Suite Teardown    Close All Browsers

*** Variables ***
${BROWSER}        Chrome
${TIMEOUT}        3s
${LOCATOR2}    xpath=//button[@id='pay-now']

*** Test Cases ***
Collect descriptors for ID locator
    [Documentation]    Baseline: collect descriptors from v1 page with stable id
    Open Browser    ${BASE_URL}/01-id.html    ${BROWSER}
    LocatorRepairer.insert_element    LOCATOR2
    Wait Until Element Is Visible    ${LOCATOR2}    ${TIMEOUT}
    Click Element    ${LOCATOR2}
