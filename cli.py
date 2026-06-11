import argparse
import json
from validator.parser import ConfigParser
from validator.schema import SchemaValidator
from validator.logger import setup_logger
from validator.exceptions import ValidationError, ConfigFileNotFoundError  # renamed for clarity

logger = setup_logger(__name__)

def main():
    parser = argparse.ArgumentParser(description='Validate config files')
    parser.add_argument('--file', required=True, help='Config file path')
    parser.add_argument('--schema', help='Schema file path')
    args = parser.parse_args()
    
    try:
        # Load config
        config = ConfigParser(args.file)
        data = config.load()
        logger.info(f"Successfully loaded {args.file}")
        
        # If schema provided, validate
        if args.schema:
            with open(args.schema) as f:
                schema = json.load(f)
            
            validator = SchemaValidator(data, schema)
            errors = validator.validate()
            
            if errors:
                logger.error(f"Validation failed with {len(errors)} error(s):")
                for error in errors:
                    logger.error(f"  - {error}")
                exit(1)
            else:
                logger.info("Validation passed!")
                print(data)
        else:
            print(data)
    
    except (ConfigFileNotFoundError, ValidationError) as e:
        logger.error(f"Error: {e}")
        exit(1)

if __name__ == '__main__':
    main()

