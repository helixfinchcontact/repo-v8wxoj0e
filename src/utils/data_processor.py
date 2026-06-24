"""Data transformation and processing utility module."""

import json
import csv
import io
from collections import Counter
from typing import Any, Callable, Dict, List, Optional, Tuple, TypeVar

T = TypeVar("T")


class DataProcessor:
    """Provides data transformation and processing operations."""

    @staticmethod
    def flatten(nested: List) -> List:
        """Flatten a nested list structure into a single-level list."""
        result: List = []
        for item in nested:
            if isinstance(item, list):
                result.extend(DataProcessor.flatten(item))
            else:
                result.append(item)
        return result

    @staticmethod
    def chunk(data: List[T], size: int) -> List[List[T]]:
        """Split a list into chunks of the specified size.

        Raises:
            ValueError: If size is not positive.
        """
        if size <= 0:
            raise ValueError("Chunk size must be positive")
        return [data[i : i + size] for i in range(0, len(data), size)]

    @staticmethod
    def unique(data: List) -> List:
        """Return unique elements preserving insertion order."""
        seen: set = set()
        result: List = []
        for item in data:
            if item not in seen:
                seen.add(item)
                result.append(item)
        return result

    @staticmethod
    def group_by(data: List[Dict], key: str) -> Dict[Any, List[Dict]]:
        """Group a list of dictionaries by a common key.

        Raises:
            KeyError: If any dictionary is missing the specified key.
        """
        groups: Dict[Any, List[Dict]] = {}
        for item in data:
            group_key = item[key]
            if group_key not in groups:
                groups[group_key] = []
            groups[group_key].append(item)
        return groups

    @staticmethod
    def sort_by_key(
        data: List[Dict], key: str, reverse: bool = False
    ) -> List[Dict]:
        """Sort a list of dictionaries by a specified key.

        Raises:
            KeyError: If any dictionary is missing the specified key.
        """
        return sorted(data, key=lambda x: x[key], reverse=reverse)

    @staticmethod
    def pivot(data: List[Dict], index: str, columns: str, values: str) -> Dict:
        """Create a pivot table from a list of dictionaries.

        Raises:
            KeyError: If any dictionary is missing required keys.
        """
        result: Dict = {}
        for row in data:
            idx = row[index]
            col = row[columns]
            val = row[values]
            if idx not in result:
                result[idx] = {}
            result[idx][col] = val
        return result

    @staticmethod
    def frequency_count(data: List) -> Dict[Any, int]:
        """Return frequency count of elements in a list."""
        return dict(Counter(data))

    @staticmethod
    def merge_dicts(*dicts: Dict) -> Dict:
        """Merge multiple dictionaries. Later values override earlier ones."""
        result: Dict = {}
        for d in dicts:
            result.update(d)
        return result

    @staticmethod
    def deep_merge(base: Dict, override: Dict) -> Dict:
        """Deep merge two dictionaries, with override taking precedence."""
        result = base.copy()
        for key, value in override.items():
            if (
                key in result
                and isinstance(result[key], dict)
                and isinstance(value, dict)
            ):
                result[key] = DataProcessor.deep_merge(result[key], value)
            else:
                result[key] = value
        return result

    @staticmethod
    def filter_by(
        data: List[Dict], predicate: Callable[[Dict], bool]
    ) -> List[Dict]:
        """Filter a list of dictionaries by a predicate function."""
        return [item for item in data if predicate(item)]

    @staticmethod
    def pluck(data: List[Dict], key: str) -> List:
        """Extract a single key's values from a list of dictionaries.

        Raises:
            KeyError: If any dictionary is missing the specified key.
        """
        return [item[key] for item in data]

    @staticmethod
    def zip_dict(keys: List[str], values: List) -> Dict:
        """Create a dictionary from parallel lists of keys and values."""
        return dict(zip(keys, values))

    @staticmethod
    def invert_dict(d: Dict) -> Dict:
        """Swap keys and values in a dictionary.

        Note: If values are not unique, later keys overwrite earlier ones.
        """
        return {v: k for k, v in d.items()}

    @staticmethod
    def dict_to_csv(data: List[Dict], fieldnames: Optional[List[str]] = None) -> str:
        """Convert a list of dictionaries to a CSV string."""
        if not data:
            return ""
        if fieldnames is None:
            fieldnames = list(data[0].keys())
        output = io.StringIO()
        writer = csv.DictWriter(output, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(data)
        return output.getvalue()

    @staticmethod
    def csv_to_dicts(csv_string: str) -> List[Dict[str, str]]:
        """Parse a CSV string into a list of dictionaries."""
        reader = csv.DictReader(io.StringIO(csv_string))
        return list(reader)

    @staticmethod
    def to_json(data: Any, pretty: bool = False) -> str:
        """Convert data to a JSON string."""
        if pretty:
            return json.dumps(data, indent=2, sort_keys=True)
        return json.dumps(data, sort_keys=True)

    @staticmethod
    def from_json(json_string: str) -> Any:
        """Parse a JSON string into a Python object.

        Raises:
            json.JSONDecodeError: If the string is not valid JSON.
        """
        return json.loads(json_string)
