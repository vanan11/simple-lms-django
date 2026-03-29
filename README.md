# 🎓 Simple LMS — Django ORM Project

## 📌 Deskripsi Project

Project ini merupakan implementasi **Simple Learning Management System (LMS)** menggunakan Django ORM.

Tujuan project:

* Mendesain database schema LMS
* Mengimplementasikan relasi antar model
* Mengoptimasi query database
* Menggunakan Django Admin untuk manajemen data

---

## 🎯 Learning Objectives

* Mendesain database LMS
* Menggunakan relasi di Django ORM
* Mengatasi N+1 Query Problem
* Menggunakan `select_related` dan `prefetch_related`
* Menggunakan Django Admin

---

## 🧱 Data Models

### 👤 User (Custom User)

* Menggunakan `AbstractUser`
* Role:

  * Admin
  * Instructor
  * Student

---

### 📂 Category

* Self-referencing (parent-child)
* Mendukung hierarchy kategori

---

### 📚 Course

* Relasi:

  * Instructor → User
  * Category → Category
* Custom QuerySet:

  * `for_listing()`

---

### 📖 Lesson

* Relasi ke Course
* Memiliki ordering

---

### 📝 Enrollment

* Relasi:

  * Student ↔ Course
* Constraint:

  * Tidak boleh duplicate

---

### 📊 Progress

* Tracking progress tiap lesson
* Menyimpan status completion

---

## ⚡ Query Optimization

### ❌ Naive Query

Tanpa optimasi → terjadi N+1 problem

### ✅ Optimized Query

Menggunakan:

* `select_related`
* `prefetch_related`

### 📊 Perbandingan

| Query Type | Query Count |
| ---------- | ----------- |
| Naive      | 2           |
| Optimized  | 1           |

---

## 🛠️ Teknologi

* Python 3
* Django
* SQLite (Development)

---

## ⚙️ Cara Menjalankan

### 1. Clone Repository

```bash
git clone https://github.com/vanan11/simple-lms-django.git
cd simple-lms-django
```

### 2. Buat Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Install Dependency

```bash
pip install django
```

### 4. Migration

```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Buat Superuser

```bash
python manage.py createsuperuser
```

### 6. Jalankan Server

```bash
python manage.py runserver
```

Akses:
http://127.0.0.1:8000/admin

---

## 🧪 Demo Query Optimization

Masuk ke shell:

```bash
python manage.py shell
```

```python
from lms.scripts.demo_queries import naive, optimized

naive()
optimized()
```

---

## 👨‍💻 Author

Nama: GEDE PRADISTYA EVAN ARYAPUTRA
NIM: A11.2023.14886
Mata Kuliah: Pemrograman Sisi Server

