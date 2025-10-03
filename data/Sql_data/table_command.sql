USE student_db;


-- Create table
CREATE TABLE chemistry_department (
    sno INT NOT NULL,
    roll_number VARCHAR(20) NOT NULL,
    student_name VARCHAR(100) NOT NULL,
    department VARCHAR(50) NOT NULL,
    class INT NOT NULL,
    section VARCHAR(5) NOT NULL,
    score INT NOT NULL,
    total_mark INT NOT NULL,
    percentage FLOAT NOT NULL,
    result VARCHAR(10) NOT NULL,
    PRIMARY KEY (sno, roll_number)
);




CREATE TABLE computer_department (
    sno INT NOT NULL,
    roll_number VARCHAR(20) NOT NULL,
    student_name VARCHAR(100) NOT NULL,
    department VARCHAR(50) NOT NULL,
    class INT NOT NULL,
    section VARCHAR(5) NOT NULL,
    score INT NOT NULL,
    total_mark INT NOT NULL,
    percentage FLOAT NOT NULL,
    result VARCHAR(10) NOT NULL,
    PRIMARY KEY (sno, roll_number)
);


CREATE TABLE statistics_department (
    sno INT NOT NULL,
    roll_number VARCHAR(20) NOT NULL,
    student_name VARCHAR(100) NOT NULL,
    department VARCHAR(50) NOT NULL,
    class INT NOT NULL,
    section VARCHAR(5) NOT NULL,
    score INT NOT NULL,
    total_mark INT NOT NULL,
    percentage FLOAT NOT NULL,
    result VARCHAR(10) NOT NULL,
    PRIMARY KEY (sno, roll_number)
);


CREATE TABLE geography_department (
    sno INT NOT NULL,
    roll_number VARCHAR(20) NOT NULL,
    student_name VARCHAR(100) NOT NULL,
    department VARCHAR(50) NOT NULL,
    class INT NOT NULL,
    section VARCHAR(5) NOT NULL,
    score INT NOT NULL,
    total_mark INT NOT NULL,
    percentage FLOAT NOT NULL,
    result VARCHAR(10) NOT NULL,
    PRIMARY KEY (sno, roll_number)
);


CREATE TABLE student_information (
    sno INT NOT NULL,
    roll_number VARCHAR(20) NOT NULL,
    student_name VARCHAR(100) NOT NULL,
    class INT NOT NULL,
    section VARCHAR(5) NOT NULL,
    department VARCHAR(50) NOT NULL,
    father_name VARCHAR(100) NOT NULL,
    mother_name VARCHAR(100) NOT NULL,
    phone VARCHAR(30),
    blood_group VARCHAR(5),
    height INT,
    weight INT,
    PRIMARY KEY (sno, roll_number)
);



ALTER TABLE student_information
MODIFY COLUMN phone VARCHAR(30);
