
*** Settings ***
Library           ../resources/LocatorRepairer.py
Library           SeleniumLibrary
Suite Teardown    Close All Browsers


*** Variables ***
${BROWSER}        Chrome
${TIMEOUT}        3s
${LOCATOR1}        xpath=//li[@data-item='order-123']

*** Test Cases ***
Collect descriptors for dynamic-generated target
    [Documentation]
    Open Browser   ${BASE_URL}/05-dynamic.html    ${BROWSER}
    LocatorRepairer.insert_element    LOCATOR1
    Wait Until Element Is Visible    ${LOCATOR1}    ${TIMEOUT}
    Click Element    ${LOCATOR1}
