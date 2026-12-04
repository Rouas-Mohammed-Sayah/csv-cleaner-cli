# CSV Cleaner CLI

A command-line utility built with Python and Pandas to clean, deduplicate, and standardize CSV datasets.

## Features
- Strips leading and trailing whitespace from text values.
- Removes duplicate rows based on content columns.
- Fills missing numeric values using column medians.
- Exports a cleaned CSV file and prints a concise execution summary.

## Setup
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt---

### الخطوة الثانية: نرى ماذا يوجد داخل `src/cleaner.py`

لكي نكتب اختبار الوحدة (`Unit Test`) بشكل صحيح 100% دون تخمين أسماء الدوال أو المتغيرات، الصقي هذا الأمر البسيط في الطرفية وأرسلي لي النتيجة التي تظهر لكِ:

```bash
cat ~/projects/csv-cleaner-cli/src/cleaner.py