import requests
import pytest
import time
from jsonschema import validate

from schemas import POST_SCHEMA, COMMENT_SCHEMA, USER_SCHEMA

BASE_URL = "https://jsonplaceholder.typicode.com"

# Parameterized test for multiple endpoints
@pytest.mark.parametrize("endpoint,schema", [
    ("/posts", POST_SCHEMA),
    ("/comments", COMMENT_SCHEMA),
    ("/users", USER_SCHEMA)
])
def test_api(endpoint, schema):

    start_time = time.time()
    
    response = requests.get(BASE_URL + endpoint)
    
    end_time = time.time()
    response_time = end_time - start_time

    # Status code validation
    assert response.status_code == 200, f"{endpoint} failed"

    # Response time check (< 2 sec)
    assert response_time < 2, f"{endpoint} slow response: {response_time}s"

    data = response.json()

    # Response structure should be list
    assert isinstance(data, list), f"{endpoint} is not returning list"

    # Schema validation (first 5 items)
    for item in data[:5]:
        validate(instance=item, schema=schema)