# Analytics Workspace Setup

## Project Description
This project provides a standardized analytics development environment for data teams. It ensures reproducibility, dependency management, secure configuration handling, and a consistent project structure.

## Setup

1. Clone the repository:
   git clone <repository-url>

2. Create virtual environment:
   Windows:
   python -m venv venv
   venv\Scripts\activate

   macOS/Linux:
   python3 -m venv venv
   source venv/bin/activate

3. Install dependencies:
   pip install -r requirements.txt

4. Copy environment variables:
   Windows:
   copy .env.example .env

   macOS/Linux:
   cp .env.example .env

## Project Structure

- data/raw : Stores original source data.
- data/processed : Stores cleaned and transformed datasets.
- notebooks : Contains Jupyter notebooks.
- scripts : Contains reusable Python scripts.
- output : Stores reports and visualizations.

## Notes

Copy `.env.example` to `.env` and fill in your own values.

Never commit `.env` to Git.
Project setup completed for analytics workspace assignment.
GitHub workflow documentation added.