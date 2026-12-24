-- Hospital Management System - MySQL 8.x bootstrap
-- Django migrations remain the authoritative schema source:
-- py manage.py migrate
CREATE DATABASE IF NOT EXISTS hospital_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE hospital_db;

CREATE TABLE IF NOT EXISTS core_department (
  id BIGINT AUTO_INCREMENT PRIMARY KEY,
  name VARCHAR(100) NOT NULL,
  code VARCHAR(20) NOT NULL UNIQUE,
  description LONGTEXT NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE IF NOT EXISTS core_patient (
  id BIGINT AUTO_INCREMENT PRIMARY KEY,
  patient_id VARCHAR(20) NOT NULL UNIQUE,
  first_name VARCHAR(100) NOT NULL,
  last_name VARCHAR(100) NOT NULL,
  date_of_birth DATE NOT NULL,
  gender VARCHAR(1) NOT NULL,
  blood_group VARCHAR(3) NOT NULL,
  phone VARCHAR(20) NOT NULL,
  email VARCHAR(254) NOT NULL,
  address LONGTEXT NOT NULL,
  emergency_contact VARCHAR(20) NOT NULL,
  allergies LONGTEXT NOT NULL,
  medical_history LONGTEXT NOT NULL,
  created_at DATETIME(6) NOT NULL,
  updated_at DATETIME(6) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE IF NOT EXISTS core_ward (
  id BIGINT AUTO_INCREMENT PRIMARY KEY,
  ward_number VARCHAR(20) NOT NULL UNIQUE,
  ward_type VARCHAR(30) NOT NULL,
  total_beds INT UNSIGNED NOT NULL,
  available_beds INT UNSIGNED NOT NULL,
  floor INT UNSIGNED NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE IF NOT EXISTS core_staff (
  id BIGINT AUTO_INCREMENT PRIMARY KEY,
  user_id INT NULL UNIQUE,
  staff_id VARCHAR(20) NOT NULL UNIQUE,
  staff_type VARCHAR(20) NOT NULL,
  department_id BIGINT NOT NULL,
  phone VARCHAR(20) NOT NULL,
  specialization VARCHAR(120) NOT NULL,
  is_active BOOLEAN NOT NULL,
  CONSTRAINT core_staff_department_fk FOREIGN KEY (department_id) REFERENCES core_department(id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE IF NOT EXISTS core_appointment (
  id BIGINT AUTO_INCREMENT PRIMARY KEY,
  patient_id BIGINT NOT NULL,
  doctor_id BIGINT NOT NULL,
  department_id BIGINT NOT NULL,
  appointment_date DATE NOT NULL,
  appointment_time TIME(6) NOT NULL,
  status VARCHAR(20) NOT NULL,
  symptoms LONGTEXT NOT NULL,
  diagnosis LONGTEXT NOT NULL,
  notes LONGTEXT NOT NULL,
  created_at DATETIME(6) NOT NULL,
  CONSTRAINT core_appointment_patient_fk FOREIGN KEY (patient_id) REFERENCES core_patient(id),
  CONSTRAINT core_appointment_doctor_fk FOREIGN KEY (doctor_id) REFERENCES core_staff(id),
  CONSTRAINT core_appointment_department_fk FOREIGN KEY (department_id) REFERENCES core_department(id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE IF NOT EXISTS core_invoice (
  id BIGINT AUTO_INCREMENT PRIMARY KEY,
  patient_id BIGINT NOT NULL,
  invoice_number VARCHAR(50) NOT NULL UNIQUE,
  total_amount DECIMAL(10,2) NOT NULL,
  paid_amount DECIMAL(10,2) NOT NULL,
  payment_status VARCHAR(20) NOT NULL,
  due_date DATE NOT NULL,
  items LONGTEXT NOT NULL,
  issued_date DATE NOT NULL,
  CONSTRAINT core_invoice_patient_fk FOREIGN KEY (patient_id) REFERENCES core_patient(id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- Run py manage.py migrate for the full Django auth, admin, sessions,
-- and remaining clinical tables.

