import argparse
from validator.parser import ConfigParser
from validator.logger import setup_logger
from validator.exceptions import FileNotFoundError, ValidationError

logger = setup_logger(__name__)

def main():
    parser = argparse.ArgumentParser(description='Validate config file')
    parser.add_argument('--file', required=True, help='Config file path')
    parser.add.argument('--schema', help='Schema file path')
    args = parser.parse_args()

    try:
        config = ConfigParser(args.file)
        data = config.load()
        logger.info(f"Successfully loaded {args.file}")
        print(data)
    except (FileNotFoundError, ValidationError) as e:
        logger.error(f"Validation failed: {e}")
        exit(1)

if __name__=='__main__':
    main()
