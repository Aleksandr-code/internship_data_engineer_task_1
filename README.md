##  Task1_Data

How to run:
1) Clone repository `git clone`
2) Install dependecies: `pip install`
3) Edit `env.py`
   
    ```
    host = 'MySQL-8.0'
    port = 3306
    user = 'root'
    password = ''
    database = 'task1_data'
    ```
    
5) Run sql `sql\books_table_create.sql` to create the books database, or write in the RDBMS:
   
    ```
    CREATE TABLE `books` (
        `id` bigint unsigned NOT NULL,
        `title` varchar(255) NOT NULL,
        `author` varchar(255) DEFAULT NULL,
        `genre` varchar(255) DEFAULT NULL,
        `publisher` varchar(255) DEFAULT NULL,
        `year` varchar(4) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci DEFAULT NULL,
        `price` varchar(12) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci DEFAULT NULL,
        PRIMARY KEY (`id`)
    ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
    ```
    
7) Run project `python main.py` for loading data in db
8) Run sql `sql\books_summary_years_count_avgprice.sql` in the RDBMS for create summary table
