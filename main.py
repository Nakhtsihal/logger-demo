from simple_logger import Logger, LogLevel, JsonFormatter

logger = Logger(min_level=LogLevel.WARNING, formatter=JsonFormatter())
logger.info({
    'action': "asdsad",
    'rules': object
})
logger.warning("Hello Warning")
logger.error("Hello Error")
def main():
    logger.info("Hello World")


if __name__ == "__main__":
    main()
