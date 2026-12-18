.PHONY: build test demo grafico serve assets check clean
build:
	python3 -m compileall -q src bin/ara1490
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1490 demo
grafico:
	./bin/ara1490 grafico assets/grafico.svg
serve:
	./bin/ara1490 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1490 grafico /tmp/ara1490-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1490-grafico-check.svg
	./bin/ara1490 demo > /dev/null
	./bin/ara1490 glossary exemplo/busca.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
