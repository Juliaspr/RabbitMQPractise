import logging
import time

import pika
from typing import TYPE_CHECKING
from pika.adapters.blocking_connection import BlockingChannel

from config import (
    get_connection,
    configure_logging,
    MQ_EXCHANGE,
    MQ_ROUTING_KEY,
)
if TYPE_CHECKING:
    from pika.adapters.blocking_connection import BlockingConnection

log = logging.getLogger(__name__)

def produce_message(channel: "BlockingChannel"):

    message_body = f"Hello World! {time.time()}"
    log.info("Published message %s", message_body)
    queue = channel.queue_declare(queue=MQ_ROUTING_KEY)
    log.debug("Declared queue %s %s", MQ_ROUTING_KEY, queue)

    channel.basic_publish(
        exchange=MQ_EXCHANGE,
        routing_key=MQ_ROUTING_KEY,
        body=message_body,
    )
    log.warning("Published message %s" , message_body)

def main():
    configure_logging(level=logging.WARNING)
    with get_connection() as connection:
        log.info("Created connection: %s", connection)
        with connection.channel() as channel:
            log.info("Created channel: %s", channel)
            produce_message(channel=channel)
            log.info("Produced message: %s", channel)
            time.sleep(30)

        while True:
            pass


if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        log.warning("Bye!")

