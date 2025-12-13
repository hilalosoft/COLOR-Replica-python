
# from io import StringIO, BytesIO
import sqlite3
import os
import time
import sys
sys.path.append('C:\\Users\\hilal.taha\Anaconda3\\Lib\\site-packages\\SeleniumLibrary')
from robot.libraries.BuiltIn import BuiltIn
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException, InvalidSelectorException, InvalidArgumentException, StaleElementReferenceException
# import Levenshtein
# Selenium2library=BuiltIn().get_library_instance('Selenium2Library')
import re


def get_webdriver_instance():
    seleniumlib = BuiltIn().get_library_instance('SeleniumLibrary')
    return seleniumlib.driver


def insert_element(Variable_name):
    driver = get_webdriver_instance()
    testcase = BuiltIn().get_variable_value('${TEST NAME}')
    dir_path = BuiltIn().get_variable_value('${SUITE SOURCE}')
    locator = BuiltIn().get_variable_value('${'+Variable_name+'}')
    if locator is None:
        print("Cannot find variable")
        print('${'+Variable_name+'}')
        return
    try:
        result=query_locator(testcase,dir_path,Variable_name)
        match = re.search(r'=(.*)', locator)
        if match:
            locator = match.group(1)
        if not result:
            element = driver.find_element(determine_locating_strategy(driver,locator),locator)
            insert_locator(testcase,dir_path,Variable_name,element)
        else:
            element = driver.find_element(determine_locating_strategy(driver,locator),locator)
            update_locator(testcase,dir_path,Variable_name,element)
    except (NoSuchElementException, InvalidSelectorException,InvalidArgumentException) as e:
        e_highest_similarities = repair_locator(driver,testcase,dir_path,Variable_name,locator)
        if not e_highest_similarities:
            print("Failed to repair locator, locator was never in db")
            return
        print("Repair suggestions:")
        for element in e_highest_similarities:
            print(generate_relative_xpath(element[0]))
        
def repair_locator(driver,testcase,dir_path,Variable_name,locator):
    print("Repairing..")
    repair_time_start=time.time()
    element=query_locator(testcase,dir_path,Variable_name)
    if not element:
        return []
    website_elements= driver.find_elements(By.XPATH,"//*")
    similarity_list=[]
    for element_prime in website_elements:
        similarity_list.append((element_prime,calculate_similarity(element,element_prime)))
    similarity_list = sorted(similarity_list,reverse=True ,key=lambda x: x[1])
    repair_time_end=time.time()
    repair_time=repair_time_end-repair_time_start
    insert_repair(testcase,dir_path,Variable_name,locator,generate_relative_xpath(similarity_list[0][0]),repair_time,repair_time_end)
    return similarity_list[0:5]

def insert_locator(testcase,dir_path,locator_identifier,element):
    print("Adding variable to db")
    database =  os.getcwd()+"\\BGLocators.db"
    e_id = str(element.get_attribute("id"))
    e_class = str(element.get_attribute("class"))
    e_name = str(element.get_attribute("name"))
    e_value = str(element.get_attribute("value"))
    e_type = str(element.get_attribute("type"))
    e_alt = str(element.get_attribute("alt"))
    e_src = str(element.get_attribute("src"))
    e_href = str(element.get_attribute("href"))
    e_size = str(element.get_attribute("size"))
    e_onclick = str(element.get_attribute("onclick"))
    e_height = str(element.get_attribute("height"))
    e_width = str(element.get_attribute("width"))
    e_xpath = str(element.get_attribute("xpath"))

    x_axis = str(element.value_of_css_property("x-axis"))
    y_axis = str(element.value_of_css_property("y-axis"))
    img_b64 = str(element.screenshot_as_base64)
    try:
        sqliteConnection = sqlite3.connect(database)
        cursor = sqliteConnection.cursor()
        query = "INSERT INTO locator VALUES('"+testcase+"','"+dir_path+"','"+locator_identifier+"','"+e_id+"', '"+e_class+"','"+e_name+"','"+e_value+"','"+e_type+"','"+e_alt+"','"+e_src+"','"+e_href+"','"+e_size+"','"+e_onclick+"','"+e_height+"','"+e_width+"','"+e_xpath+"','"+x_axis+"','"+y_axis+"','"+img_b64+"');"
        cursor.execute(query)
        sqliteConnection.commit()
    except Exception as e:
        print(e)


def update_locator(testcase,dir_path,locator_identifier,element):
    print("Variable already in the database, updating values")
    database =  os.getcwd()+"\\BGLocators.db"
    e_id = str(element.get_attribute("id"))
    e_class = str(element.get_attribute("class"))
    e_name = str(element.get_attribute("name"))
    e_value = str(element.get_attribute("value"))
    e_type = str(element.get_attribute("type"))
    e_alt = str(element.get_attribute("alt"))
    e_src = str(element.get_attribute("src"))
    e_href = str(element.get_attribute("href"))
    e_size = str(element.get_attribute("size"))
    e_onclick = str(element.get_attribute("onclick"))
    e_height = str(element.get_attribute("height"))
    e_width = str(element.get_attribute("width"))
    e_xpath = str(element.get_attribute("xpath"))

    x_axis = str(element.value_of_css_property("x-axis"))
    y_axis = str(element.value_of_css_property("y-axis"))
    img_b64 = str(element.screenshot_as_base64)
    try:
        sqliteConnection = sqlite3.connect(database)
        cursor = sqliteConnection.cursor()
        query = "UPDATE locator SET id = '"+e_id+"', class = '"+e_class+"', name = '"+e_name+"', value = '"+e_value+"', type = '"+e_type+"', alt = '"+e_alt+"', src = '"+e_src+"', href = '"+e_href+"', size = '"+e_size+"', onclick = '"+e_onclick+"', height = '"+e_height+"', width = '"+e_width+"', xpath = '"+e_xpath+"', `x-axis` = '"+x_axis+"', `y-axis` = '"+y_axis+"', img = '"+img_b64+"' WHERE testcase = '"+testcase+"' AND dir_path = '"+dir_path+"' AND locator_identifier = '"+locator_identifier+"';"

        cursor.execute(query)
        sqliteConnection.commit()
    except Exception as e:
        print(e)

def insert_repair(testcase,dir_path,locator_identifier,locator_before,locator_after,repair_time,repair_date):
    database =  "BGLocators.db"
    try:
        sqliteConnection = sqlite3.connect(database)
        cursor = sqliteConnection.cursor()
        query = "INSERT INTO repair VALUES (?, ?, ?, ?, ?, 'REPAIRED', ?, ?)"
        values = (testcase, dir_path, locator_identifier, locator_before, locator_after, repair_time,repair_date)
        cursor.execute(query, values)
        sqliteConnection.commit()
    except Exception as e:
        print("failed to insert into repair table:"+e)


def query_locator(testcase,dir_path,variable_name):
    database =  "BGLocators.db"
    try:
        sqliteConnection = sqlite3.connect(database)
        cursor = sqliteConnection.cursor()
        query = "SELECT * FROM locator WHERE '"+testcase+"' = testcase AND '"+dir_path+"' = dir_path AND '"+variable_name+"' = locator_identifier;"
        cursor.execute(query)
        sqliteConnection.commit()
        result_row = cursor.fetchone()
        if result_row:
            columns = [description[0] for description in cursor.description]
            result_indices = {column: index for index, column in enumerate(columns)}
            
            # Create a dictionary to hold the values of the row
            result_values = {}
            for column, index in result_indices.items():
                result_values[column] = result_row[index]
        return result_values
    except Exception as e:
        return None

def calculate_similarity(e,e_prime):
    empty_strings=["None",""]
    similarity_score = 0
    properties=["id","class","name","value","type","alt","src","href","size","onclick","height","width","xpath","x-axis","y-axis","img"]
    properties_stability=[0.86,0.90,0.87,0.70,0.93,0.57,0.62,0.81,0.83,0.75,1.00,0.99,0.72,0.95,0.91,0.12]
    count_properties=0
    for i in range(0,len(properties)):
        if str(e[properties[i]]) not in empty_strings and str(e_prime.get_attribute(properties[i])) not in empty_strings:
            try:
                sc= similarity(e, e_prime,properties[i]) * properties_stability[i]
                similarity_score+=sc
                count_properties+=properties_stability[i]
            except Exception as e:
                print(e)
    return similarity_score


def determine_locating_strategy(driver, s_string):
    strategies = [
        By.ID,
        By.CLASS_NAME,
        By.NAME,
        By.LINK_TEXT,
        By.PARTIAL_LINK_TEXT,
        By.TAG_NAME,
        By.XPATH
    ]
    
    for strategy in strategies:
        try:
            if driver.find_elements(strategy, s_string):
                return strategy
        except (NoSuchElementException, InvalidSelectorException,InvalidArgumentException ) as e:
            continue
    # If no strategy found, return None
    return None

def generate_direct_xpath(element):
    xpath = ''
    # Traverse the DOM hierarchy from the element to the root
    while element is not None:
        # Get the tag name of the element
        tag_name = element.tag_name.lower()
        # Get the index of the element among its siblings
        index = get_element_index(element)
        # Construct a segment of the XPath expression for the current element
        segment = f'/{tag_name}[{index}]'
        # Append the segment to the XPath expression
        xpath = segment + xpath
        # Move up to the parent element
        element = element.find_element_by_xpath('..')
    return xpath

def get_element_index(element):
    index = 1
    # Get all siblings of the element
    siblings = element.find_elements_by_xpath('preceding-sibling::*')
    # Count the number of preceding siblings with the same tag name
    for sibling in siblings:
        if sibling.tag_name == element.tag_name:
            index += 1
    return index

def generate_relative_xpath(element):
    xpath = ''
    # Traverse the DOM hierarchy from the element to the root
    while element is not None:
        # Check if the current element has an ID
        element_id = element.get_attribute('id')
        if element_id:
            # Construct a relative XPath expression to locate the original element
            return f'//*[@id="{element_id}"]{xpath}'
        # Check if the current element is the <html> element
        if element.tag_name.lower() == 'html':
            return '/html' + xpath  # Return the full XPath if we've reached the <html> element
        # Find the index of the current element among its siblings with the same tag name
        siblings = element.find_elements(By.XPATH, './preceding-sibling::' + element.tag_name)
        index = len(siblings) + 1  # XPath is 1-based, not 0-based
        # Move up to the parent element and update the XPath
        parent_element = element.find_element(By.XPATH, '..')
        xpath = f'/{element.tag_name.lower()}[{index}]' + xpath
        element = parent_element
        
    return xpath



def levenshtein_distance(s1, s2):
    if len(s1) < len(s2):
        return levenshtein_distance(s2, s1)

    if len(s2) == 0:
        return len(s1)

    previous_row = range(len(s2) + 1)
    for i, c1 in enumerate(s1):
        current_row = [i + 1]
        for j, c2 in enumerate(s2):
            insertions = previous_row[j + 1] + 1
            deletions = current_row[j] + 1
            substitutions = previous_row[j] + (c1 != c2)
            current_row.append(min(insertions, deletions, substitutions))
        previous_row = current_row

    return previous_row[-1]

def similarity(e, e_prime, property):
    if property in ['height', 'width', 'x-axis', 'y-axis']:
        if max(float(e[property]), float(e_prime.get_attribute(property)))==0:
            return 0
        return 1 - (abs(float(e[property]) - float(e_prime.get_attribute(property))) / max(float(e[property]), float(e_prime.get_attribute(property))))
    elif property in ['img', 'tag name', 'size']:
        if property == "img":
            return 1 if e[property] == e_prime.screenshot_as_base64 else 0
        else:
            return 1 if e[property] == e_prime.get_attribute(property) else 0
    elif isinstance(e[property], str) and isinstance(e_prime.get_attribute(property), str):
        s1 = e[property]
        s2 = e_prime.get_attribute(property)
        if max(len(s1), len(s2)) == 0:
            return 0
        return 1 - (levenshtein_distance(s1, s2) / max(len(s1), len(s2)))
    else:
        raise ValueError("Invalid property type")
