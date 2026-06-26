# 📚 Relational Library Management System

A robust, enterprise-grade backend management system built with Python and an integrated relational SQLite database. This system implements core relational database schemas, transaction constraints, and dynamic console application flows to handle modern institutional library asset workflows.

---

## 🛠️ Tech Stack & Key Paradigms

* **Language Engine:** Python 3
* **Database Architecture:** SQLite3 (Embedded Relational Database Engine)
* **Core Libraries:** `sqlite3`, `datetime`
* **Software Implementation:** Object-Oriented Programming (OOP), Relational Schema Layout, Data Integrity Constraints, Automated Seeding Algorithms.

---

## 🚀 Architectural Blueprint & Database Design

The ecosystem operates on three strictly coupled database entities managed through SQL data integrity pipelines:

1. **`Books Table`:** Tracks real-time shelf inventory with unique tracking IDs, title strings, author data, and binary availability indicators.
2. **`Students Table`:** Handles reader entity registration constraints, ensuring absolute data integrity by enforcing structured `UNIQUE` value tracking for member emails.
3. **`Issue_Records Table`:** Serves as an transactional bridging table linking books and students dynamically via mapped `FOREIGN KEY` configurations. Traces live checkout timestamps and dynamic return windows.

---

## 🌟 Core System Functional Elements

The system successfully resolves all foundational administrative operational criteria specified in the product engineering details:

* **➕ Add New Books:** Dynamically scales physical inventory records using safe, query-parameterized inputs to guard against SQL injection vulnerabilities.
* **🔍 Smart Search Logic:** Implements fuzzy text-matching processing using the SQL `LIKE` operator with wildcard parameters (`%`). Allows immediate partial matches over large text records for both book titles and authors.
* **📂 Issue Books to Students:** Employs explicit operational inventory validation logic. The system validates the real-time availability indicator before mapping an active loan and stamping transactional entry records.
* **🔄 Return Processing:** Resets asset availability variables and cleanly terminates open loan states with absolute system precision.
* **📊 Dual-Channel Tracking Interfaces:**
  * **Track Available Books:** Instantly filters and projects in-store inventory currently shelved for user consumption.
  * **Track Issued Books:** Integrates advanced multi-table relational SQL `INNER JOIN` operations to synthesize raw transactional rows into a clean, human-readable display of member names, resource titles, and checked-out timestamps.
* **🌱 Automated Data Seeding:** Features a built-in boot sequence validator that evaluates current table dimensions on startup and selectively generates realistic mockup data vectors for seamless runtime evaluation.

---

## 🖥️ Getting Started

### 1. Prerequisites
The database infrastructure utilizes Python's built-in `sqlite3` subsystem. No external data wrappers or environment downloads are needed.

### 2. Launching the System
Navigate to the directory from your shell environment and run the application script:
```bash
python library_system.py
