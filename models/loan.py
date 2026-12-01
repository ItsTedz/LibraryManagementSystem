from datetime import date, timedelta


class Loan:
    def __init__(self, loan_id, isbn, borrower_name, borrow_date=None):
        self.loan_id = loan_id
        self.isbn = isbn
        self.borrower_name = borrower_name

        self.borrow_date = borrow_date or date.today()
        self.due_date = self.borrow_date + timedelta(days=14)
        self.return_date = None

    def mark_returned(self):
        self.return_date = date.today()

    def is_returned(self):
        return self.return_date is not None
