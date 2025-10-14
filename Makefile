install:
	pip install --use-feature=in-tree-build .

unit_tests:
	poetry run python3 -m pytest tests

package_build:
	poetry build

publish_test:
	poetry config repositories.testpypi https://test.pypi.org/legacy/
	poetry publish -r testpypi

publish:
	poetry publish