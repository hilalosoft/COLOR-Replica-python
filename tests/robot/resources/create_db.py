import sqlite3

def create_db():
    # filename to form database
    file = "BGLocators.db"
    conn = sqlite3.connect(file)
    cursor = conn.cursor()
    try:    
        query = """CREATE TABLE repair (testcase varchar, dir_path varchar, locator_identifier varchar ,locator_before varchar,locator_after varchar,status varchar,repair_time time,repair_date time);"""
        cursor.execute(query)
    except Exception as e:
        print(e)
        print("Table repair not created.")

    try: 
        query = """CREATE TABLE locator (testcase varchar, dir_path varchar, locator_identifier varchar, id integer,class varchar,name varchar,value varchar,type varchar,alt varchar,src varchar,href varchar,size varchar,onclick varchar,height varchar,width varchar,xpath varchar,"x-axis" varchar,"y-axis" varchar,img varchar);"""
        cursor.execute(query)
        print("Database BGLocators.db was created the tables locator, repair was created.")
    except Exception as e:
        print(e)
        print("Table locator not created.")

def main():
    create_db()

if __name__=="__main__":
    main()