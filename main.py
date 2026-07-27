from models import Bank, BankAccount, InsufficientFundsError, logger


def run_demo() -> None:
    account = BankAccount("Farooq", 1500.0)
    account.deposit(2500.0)
    logger.info("Balance after deposit: %.2f", account.get_balance())

    bank = Bank()
    bank.open_account("Farooq", 1000.0)

    try:
        account.deposit("fifty")
    except TypeError as exc:
        logger.warning("Wrong type caused a runtime error: %s", exc)

    try:
        account.withdraw(10000.0)
    except InsufficientFundsError:
        logger.error("Insufficient funds error raised for %s", account.owner)

    logger.info("Available balance: %.2f", account.get_balance())


if __name__ == "__main__":
    run_demo()

