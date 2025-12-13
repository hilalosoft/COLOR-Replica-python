
*** Settings ***
Library           ../resources/LocatorRepairer.py
Library           SeleniumLibrary
Suite Teardown    Close All Browsers

*** Variables ***
${BROWSER}        Chrome
${TIMEOUT}        3s
${LOCATOR4}        xpath=//div[@id='actions']/button[1]

*** Test Cases ***
Collect descriptors for sibling button
    Open Browser    ${BASE_URL}/02-siblings.html    ${BROWSER}
    LocatorRepairer.insert_element    LOCATOR4
    Wait Until Element Is Visible    ${LOCATOR4}    ${TIMEOUT}
    Click Element    ${LOCATOR4}
     
