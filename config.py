import pika
import logging

RMQ_HOST = 'amqp://guest:guest@localhost:5672/'
RMQ_PORT = 5672
RMQ_USER = "guest"
RMQ_PASSWORD = "guest"

MQ_EXCHANGE = ""
MQ_ROUTING_KEY = "message"

connection_params = pika.URLParameters(RMQ_HOST)



def get_connection() -> pika.BlockingConnection:
    return pika.BlockingConnection(
        parameters=connection_params
    )

def configure_logging(level: int = logging.INFO):
    logging.basicConfig(
        level=level,
        datefmt='%Y-%m-%d %H:%M:%S',
        format="[%(asctime)s.%(msecs)03d] %(funcName)20s %(module)s:%(lineno)d %(levelname)s: %(message)s", )
