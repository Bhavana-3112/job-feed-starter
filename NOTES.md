# Implementation Notes
- Fixed case-insensitive city alias normalization.
- Fixed experience parsing to select the minimum number.
- Fixed duplicate detection to ignore case differences.
- Improved data loading to use a stable project-relative path.
- Added reusable job search with city, role, and fresher filters.
- Results are sorted by posting date, newest first.
- Added a FastAPI GET /jobs endpoint returning JSON.
- Added tests for search filters and sorting.
- Kept original tests unchanged; separated API logic from feed logic.
