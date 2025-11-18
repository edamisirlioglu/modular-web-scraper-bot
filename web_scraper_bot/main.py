#!/usr/bin/env python3
# Import libraries
import argparse # To manage command line arguments (such as scraper name, --once)
import importlib # To dynamically load scraper modules
import json # To read and write config.json file
import time # To add waiting time with sleep function
import os # For operating system functions (not used in this code, but a standard import)

from utils.logger import get_logger # Import logging function
from utils.user_agents import get_random_user_agent # To get random User-Agent (prevents being identified as a bot)
from utils.save import Saver # Import the class to save the captured data


# Load the config.json file and assign it to the CONFIG variable
with open("config.json", "r", encoding="utf-8") as f:
    CONFIG = json.load(f)


logger = get_logger("main") # Create the logger object for the main process


def load_scraper(name):
    # Dynamically loads the scraper module with the specified name
    module_path = f"scrapers.{name}_scraper"
    try:
        module = importlib.import_module(module_path) # Import module
        scraper_class = getattr(module, "Scraper") # Get the "Scraper" class inside the module
        return scraper_class(CONFIG) # Create and return an instance from the Scraper class
    except Exception as e:
        logger.error(f"Scraper failed to load: {e}")
        raise # Throw error




def main():
    # Main entry point of the program
    parser = argparse.ArgumentParser(description="Modular Web Scraper")
    # Argument specifying which scraper the user wants to run
    parser.add_argument("scraper", help="scraper name (ex: quotes)")
    # Optional argument to make Scraper run and stop only once
    parser.add_argument("--once", action="store_true", help="run only once")
    args = parser.parse_args() # Parse command line arguments


    scraper_name = args.scraper # Get the name of the scraper to run

    try:
        scraper = load_scraper(scraper_name) # Load the relevant scraper object
    except Exception:
        # If Scraper fails to load, terminate the program
        return

    saver = Saver(CONFIG) # Create the Saver object

    interval = CONFIG.get("interval", 30) # Get wait time from config (default 30 seconds)

    logger.info(f"Launched: {scraper_name} (interval={interval}s)") # Log startup information



    try:
        while True:
            # Set a random User-Agent if User-Agent rotation is on
            headers = {"User-Agent": get_random_user_agent()} if CONFIG.get("user_agent_rotation", True) else None
            try:
                items = scraper.scrape(headers=headers)
            except Exception as e:
                logger.exception("Scrape error")
            
            items = [] # Create the empty list to hold the retrieved data
            
            try:
                # Run Scraper's main scrape method
                items = scraper.scrape(headers=headers)
            except Exception as e:
                logger.exception("Scrape hatası") # Log if an error occurs during scraping

            if items:
                # If there is captured data, save it with Saver
                saved = saver.save(items)
                logger.info(f"{len(saved)} new item saved.")
            else:
                logger.info("There is no new data or data could not be retrieved due to error.")

            if args.once:
                break # End the loop if the --once argument is given
            
            time.sleep(interval) # Wait for the specified time

    except KeyboardInterrupt:
        # This block runs if the user stops it with Ctrl+C
        logger.info("Stopped by user.")


if __name__ == "__main__":
    main() # Start the program by running the main function
