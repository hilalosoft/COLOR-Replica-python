import os
import re


def find_files_with_locators(directory):
    files_with_locators = []
    extracted_locators=[]
    extracted_variables=[]
    for root, _, files in os.walk(directory):
        for file in files:
            if file.endswith('.robot'):
                file_path = os.path.join(root, file)
                files_with_locators.append(file_path)
                with open(file_path, 'r',encoding='utf-8') as f:
                    content = f.read()

                    # Check if the file contains a variable section
                    if '*** Variables ***' in content:
                    # if '*** Variable ***' in content:
                        # Extract the variable section
                        variable_section = content.split('*** Variables ***', 1)[1]
                        # variable_section = content.split('*** Variable ***', 1)[1]

                        variable_definitions = re.findall(r'\$\{(.+?)\}\s+(.+)', variable_section)

                        for var_name, var_value in variable_definitions:
                            if re.match(r'xpath=(.)*', var_value):
                                extracted_locators.append(var_value)
                                extracted_variables.append(var_name)
                                break
    return extracted_variables,extracted_locators,files_with_locators


def get_indentation(line):
    return len(line) - len(line.lstrip())

# Specify the directory path to search for Robot Framework files
directory_path = os.getcwd()+'\\..\\baseline\\'

# Call the function to find files with locators
variables , locators,files = find_files_with_locators(directory_path)

# Print the files that contain locators
if files:
    print("Files with locators:")
    for file_path in files:
        print(file_path)
    for locator in variables:
        print(locator)
else:
    print("No files with locators found.")

# Iterate over the files in the directory
for filename in files:
    print(filename)
    Insert_library=True
    with open(filename, 'r',encoding='utf-8') as file:
        content = file.readlines()
    for i, line in enumerate(content):
        library_string= 'Library           '
        # for directory in range(0,len(filename.split('\\'))-len(os.getcwd().split('\\'))-1):
        #     library_string+='..//'
        library_string+='../resources/LocatorRepairer.py'
        if library_string in line.strip():
            Insert_library=False
            print("Library already added")

    # Read the content of the Robot Framework file
    with open(filename, 'r',encoding='utf-8') as file:
        content = file.readlines()

    # Iterate over the lines and find the *** Test Cases *** section
    tc_start_index = None
    for i, line in enumerate(content):
        if '*** Settings ***' in line.strip() or '*** Setting ***' in line.strip():
            if Insert_library:
                library_string= 'Library           '
                # for directory in range(0,len(filename.split('\\'))-len(os.getcwd().split('\\'))-1):
                #     library_string+='..//'
                library_string+='../resources/LocatorRepairer.py\n'
                content.insert(i+1, library_string)
        if '*** Test Cases ***' in line.strip() or '*** Keywords ***' in line.strip():
            tc_start_index = i
            break

    if tc_start_index is not None:
        tc_section = content[tc_start_index + 1:]
        # Iterate over locator variables
        for locator_variable in variables:
            # Prepare the line to be inserted
            insert_line = 'LocatorRepairer.insert_element    '+locator_variable+'\n'

            # Iterate over the lines in the test case section
            for i, line in enumerate(tc_section):
                if insert_line in line:
                    break
                # Check if the locator variable is mentioned in the line
                
                if locator_variable in line:
                    indentation = get_indentation(line)
                    # Insert the line before the first mention
                    tc_section.insert(i, ' ' * indentation + insert_line)
                    break  # Stop searching for this locator in this file

        # Write the modified content back to the file
        with open(filename, 'w', encoding='utf-8') as file:
            content[tc_start_index + 1:] = tc_section
            file.writelines(content)
            print

