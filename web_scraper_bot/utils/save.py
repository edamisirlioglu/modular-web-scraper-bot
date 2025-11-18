import os
import pandas as pd
from pathlib import Path
from .logger import get_logger


logger = get_logger("save")


class Saver:
    def __init__(self, config: dict):
        # Store configuration settings
        self.config = config
        # File paths for CSV and Excel outputs
        self.csv_path = Path(config.get("csv_file", "data.csv"))
        self.excel_path = Path(config.get("excel_file", "data.xlsx"))
        # Column used to detect and ignore duplicates
        self.dedup_key = config.get("dedup_key", "text")
        # Load existing data for dedup if any
        self._load_seen()


    def _load_seen(self):
        self.seen = set()
        if self.csv_path.exists():
            try:
                df = pd.read_csv(self.csv_path)
                if self.dedup_key in df.columns:
                    # Convert to string and add to a set for fast lookup
                    self.seen = set(df[self.dedup_key].astype(str).tolist())
                    logger.info(f"{len(self.seen)} record has been seen before (loading from CSV).")
            except Exception as e:
                logger.warning(f"Could not read existing CSV: {e}")


    def save(self, items: list) -> list:
        """items: list of dict
        Return: list of saved (new) items
        """
        if not items:
            return []


        new_items = []

        # Deduplication logic
        for it in items:
            key_val = str(it.get(self.dedup_key, ""))
            # Skip if already saved before
            if key_val and key_val in self.seen:
                continue

            # Add new unique item
            new_items.append(it)

            # Update seen set
            if key_val:
                self.seen.add(key_val)

        # If nothing new to save
        if not new_items:
            return []

        # Convert to DataFrame for saving
        df_new = pd.DataFrame(new_items)


        # ---- Save to CSV ----
        try:
            if self.csv_path.exists():
                 # Append without header
                df_new.to_csv(self.csv_path, mode="a", index=False, header=False, encoding="utf-8-sig")
            else:
                # Create new file with header
                df_new.to_csv(self.csv_path, index=False, encoding="utf-8-sig")
                logger.info(f"Added {len(df_new)} record to CSV: {self.csv_path}")
        except Exception as e:
            logger.exception(f"CSV save error: {e}")


        # ---- Save to Excel ----
        try:
            if self.excel_path.exists():
                df_old = pd.read_excel(self.excel_path)
                df_concat = pd.concat([df_old, df_new], ignore_index=True)
                df_concat.to_excel(self.excel_path, index=False)
            else:
                df_new.to_excel(self.excel_path, index=False)
                logger.info(f"{len(df_new)} record added to Excel: {self.excel_path}")
        except Exception as e:
            logger.exception(f"Excel save error: {e}")


        return new_items