import datetime
import logging
import threading


def lucky_ticket(first_ticket, last_ticket, thread_num, results):
    count_lucky = 0
    for ticket in range(first_ticket, last_ticket):
        digits = list(map(int, str(ticket).zfill(6)))
        if sum(digits[:3]) == sum(digits[3:]):
            count_lucky += 1
    results[thread_num] = count_lucky


if __name__ == "__main__":
    fmt = "%(asctime)s: %(message)s"
    logging.basicConfig(format=fmt, level=logging.INFO,
                        datefmt="%H:%M:%S")
    results = {}

    logging.info("Main    : before creating thread")
    x1 = threading.Thread(target=lucky_ticket, args=(000000, 555556, "Thread-1", results))
    x2 = threading.Thread(target=lucky_ticket, args=(555556, 999999, "Thread-2", results))
    logging.info("Main    : before running thread")
    t1 = datetime.datetime.now()
    x1.start()
    x2.start()
    logging.info("Main    : wait for the thread 1 to finish")
    x1.join()
    logging.info("Main    : wait for the thread 2 to finish")
    x2.join()
    t2 = datetime.datetime.now()
    total_lucky_tickets = results["Thread-1"] + results["Thread-2"]
    logging.info("Main    : all done")
    logging.info(f"Total lucky tickets: {total_lucky_tickets}")
    logging.info(f"Time taken: {t2 - t1}")
