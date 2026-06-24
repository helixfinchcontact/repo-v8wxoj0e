"""Comprehensive tests for data_processor module (39% -> target 100%)."""

import json

import pytest
from src.utils.data_processor import DataProcessor


class TestFlatten:
    def test_simple_nested(self):
        assert DataProcessor.flatten([1, [2, 3], 4]) == [1, 2, 3, 4]

    def test_deeply_nested(self):
        assert DataProcessor.flatten([1, [2, [3, [4]]]]) == [1, 2, 3, 4]

    def test_already_flat(self):
        assert DataProcessor.flatten([1, 2, 3]) == [1, 2, 3]

    def test_empty(self):
        assert DataProcessor.flatten([]) == []

    def test_mixed_types(self):
        assert DataProcessor.flatten(["a", [1, [True]]]) == ["a", 1, True]


class TestChunk:
    def test_even_split(self):
        assert DataProcessor.chunk([1, 2, 3, 4], 2) == [[1, 2], [3, 4]]

    def test_uneven_split(self):
        assert DataProcessor.chunk([1, 2, 3, 4, 5], 2) == [[1, 2], [3, 4], [5]]

    def test_chunk_size_larger_than_list(self):
        assert DataProcessor.chunk([1, 2], 5) == [[1, 2]]

    def test_empty_list(self):
        assert DataProcessor.chunk([], 3) == []

    def test_chunk_size_one(self):
        assert DataProcessor.chunk([1, 2, 3], 1) == [[1], [2], [3]]

    def test_invalid_chunk_size(self):
        with pytest.raises(ValueError, match="positive"):
            DataProcessor.chunk([1, 2], 0)

    def test_negative_chunk_size(self):
        with pytest.raises(ValueError):
            DataProcessor.chunk([1, 2], -1)


class TestUnique:
    def test_with_duplicates(self):
        assert DataProcessor.unique([1, 2, 2, 3, 3, 1]) == [1, 2, 3]

    def test_no_duplicates(self):
        assert DataProcessor.unique([1, 2, 3]) == [1, 2, 3]

    def test_empty(self):
        assert DataProcessor.unique([]) == []

    def test_preserves_order(self):
        assert DataProcessor.unique([3, 1, 2, 1, 3]) == [3, 1, 2]

    def test_strings(self):
        assert DataProcessor.unique(["a", "b", "a"]) == ["a", "b"]


class TestGroupBy:
    def test_basic_grouping(self):
        data = [
            {"color": "red", "item": "apple"},
            {"color": "red", "item": "cherry"},
            {"color": "blue", "item": "blueberry"},
        ]
        result = DataProcessor.group_by(data, "color")
        assert len(result["red"]) == 2
        assert len(result["blue"]) == 1

    def test_single_group(self):
        data = [{"type": "a", "v": 1}, {"type": "a", "v": 2}]
        result = DataProcessor.group_by(data, "type")
        assert len(result) == 1
        assert len(result["a"]) == 2

    def test_missing_key(self):
        data = [{"a": 1}, {"b": 2}]
        with pytest.raises(KeyError):
            DataProcessor.group_by(data, "a")

    def test_empty(self):
        assert DataProcessor.group_by([], "key") == {}


class TestSortByKey:
    def test_ascending(self):
        data = [{"name": "c"}, {"name": "a"}, {"name": "b"}]
        result = DataProcessor.sort_by_key(data, "name")
        assert [r["name"] for r in result] == ["a", "b", "c"]

    def test_descending(self):
        data = [{"val": 1}, {"val": 3}, {"val": 2}]
        result = DataProcessor.sort_by_key(data, "val", reverse=True)
        assert [r["val"] for r in result] == [3, 2, 1]

    def test_empty(self):
        assert DataProcessor.sort_by_key([], "key") == []


class TestPivot:
    def test_basic_pivot(self):
        data = [
            {"date": "Mon", "metric": "sales", "value": 100},
            {"date": "Mon", "metric": "profit", "value": 50},
            {"date": "Tue", "metric": "sales", "value": 200},
        ]
        result = DataProcessor.pivot(data, "date", "metric", "value")
        assert result["Mon"]["sales"] == 100
        assert result["Mon"]["profit"] == 50
        assert result["Tue"]["sales"] == 200

    def test_missing_key(self):
        with pytest.raises(KeyError):
            DataProcessor.pivot([{"a": 1}], "a", "b", "c")


class TestFrequencyCount:
    def test_basic(self):
        result = DataProcessor.frequency_count([1, 2, 2, 3, 3, 3])
        assert result == {1: 1, 2: 2, 3: 3}

    def test_single_element(self):
        assert DataProcessor.frequency_count(["a"]) == {"a": 1}

    def test_empty(self):
        assert DataProcessor.frequency_count([]) == {}

    def test_strings(self):
        result = DataProcessor.frequency_count(["x", "y", "x"])
        assert result == {"x": 2, "y": 1}


class TestMergeDicts:
    def test_basic_merge(self):
        result = DataProcessor.merge_dicts({"a": 1}, {"b": 2})
        assert result == {"a": 1, "b": 2}

    def test_override(self):
        result = DataProcessor.merge_dicts({"a": 1}, {"a": 2})
        assert result == {"a": 2}

    def test_multiple(self):
        result = DataProcessor.merge_dicts({"a": 1}, {"b": 2}, {"c": 3})
        assert result == {"a": 1, "b": 2, "c": 3}

    def test_empty(self):
        assert DataProcessor.merge_dicts() == {}


class TestDeepMerge:
    def test_basic(self):
        base = {"a": 1, "b": {"c": 2}}
        override = {"b": {"d": 3}}
        result = DataProcessor.deep_merge(base, override)
        assert result == {"a": 1, "b": {"c": 2, "d": 3}}

    def test_override_value(self):
        base = {"a": {"b": 1}}
        override = {"a": {"b": 2}}
        result = DataProcessor.deep_merge(base, override)
        assert result == {"a": {"b": 2}}

    def test_override_dict_with_scalar(self):
        base = {"a": {"b": 1}}
        override = {"a": "string"}
        result = DataProcessor.deep_merge(base, override)
        assert result == {"a": "string"}

    def test_new_keys(self):
        base = {"a": 1}
        override = {"b": 2}
        result = DataProcessor.deep_merge(base, override)
        assert result == {"a": 1, "b": 2}


class TestFilterBy:
    def test_basic_filter(self):
        data = [{"val": 1}, {"val": 2}, {"val": 3}]
        result = DataProcessor.filter_by(data, lambda x: x["val"] > 1)
        assert result == [{"val": 2}, {"val": 3}]

    def test_no_match(self):
        data = [{"val": 1}]
        result = DataProcessor.filter_by(data, lambda x: x["val"] > 10)
        assert result == []

    def test_all_match(self):
        data = [{"val": 5}, {"val": 6}]
        result = DataProcessor.filter_by(data, lambda x: x["val"] > 0)
        assert result == data


class TestPluck:
    def test_basic(self):
        data = [{"name": "a"}, {"name": "b"}]
        assert DataProcessor.pluck(data, "name") == ["a", "b"]

    def test_missing_key(self):
        with pytest.raises(KeyError):
            DataProcessor.pluck([{"a": 1}], "b")

    def test_empty(self):
        assert DataProcessor.pluck([], "key") == []


class TestZipDict:
    def test_basic(self):
        result = DataProcessor.zip_dict(["a", "b"], [1, 2])
        assert result == {"a": 1, "b": 2}

    def test_unequal_lengths(self):
        result = DataProcessor.zip_dict(["a", "b", "c"], [1, 2])
        assert result == {"a": 1, "b": 2}

    def test_empty(self):
        assert DataProcessor.zip_dict([], []) == {}


class TestInvertDict:
    def test_basic(self):
        result = DataProcessor.invert_dict({"a": 1, "b": 2})
        assert result == {1: "a", 2: "b"}

    def test_empty(self):
        assert DataProcessor.invert_dict({}) == {}


class TestDictToCsv:
    def test_basic(self):
        data = [{"name": "Alice", "age": "30"}, {"name": "Bob", "age": "25"}]
        result = DataProcessor.dict_to_csv(data)
        assert "name,age" in result
        assert "Alice,30" in result
        assert "Bob,25" in result

    def test_custom_fieldnames(self):
        data = [{"name": "Alice", "age": "30"}]
        result = DataProcessor.dict_to_csv(data, fieldnames=["age", "name"])
        lines = result.strip().splitlines()
        assert lines[0].strip() == "age,name"

    def test_empty(self):
        assert DataProcessor.dict_to_csv([]) == ""


class TestCsvToDicts:
    def test_basic(self):
        csv_string = "name,age\nAlice,30\nBob,25\n"
        result = DataProcessor.csv_to_dicts(csv_string)
        assert len(result) == 2
        assert result[0]["name"] == "Alice"
        assert result[1]["age"] == "25"

    def test_roundtrip(self):
        data = [{"name": "Alice", "age": "30"}]
        csv_str = DataProcessor.dict_to_csv(data)
        result = DataProcessor.csv_to_dicts(csv_str)
        assert result[0]["name"] == "Alice"


class TestToJson:
    def test_basic(self):
        result = DataProcessor.to_json({"b": 2, "a": 1})
        assert result == '{"a": 1, "b": 2}'

    def test_pretty(self):
        result = DataProcessor.to_json({"a": 1}, pretty=True)
        assert "\n" in result

    def test_list(self):
        result = DataProcessor.to_json([1, 2, 3])
        assert result == "[1, 2, 3]"


class TestFromJson:
    def test_object(self):
        result = DataProcessor.from_json('{"a": 1}')
        assert result == {"a": 1}

    def test_array(self):
        result = DataProcessor.from_json("[1, 2, 3]")
        assert result == [1, 2, 3]

    def test_invalid(self):
        with pytest.raises(json.JSONDecodeError):
            DataProcessor.from_json("{invalid}")
