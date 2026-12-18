TEXINPUTS := ./tex//:$(TEXINPUTS)
export TEXINPUTS

.PHONY: doc test lint dist clean

doc:
	pdflatex -interaction=nonstopmode -output-directory=out doc/cantoornament-doc.tex
	pdflatex -interaction=nonstopmode -output-directory=out doc/cantoornament-doc.tex

test: lint
	pdflatex -interaction=nonstopmode -halt-on-error -output-directory=out tests/test-engines.tex
	xelatex -interaction=nonstopmode -halt-on-error -output-directory=out tests/test-engines.tex
	lualatex -interaction=nonstopmode -halt-on-error -output-directory=out tests/test-engines.tex

lint:
	python3 tools/check-primitives.py

dist: doc
	rm -rf out/cantoornament
	mkdir -p out/cantoornament/tex out/cantoornament/doc
	cp README.md LICENSE Makefile out/cantoornament/
	cp tex/*.sty tex/*.tex out/cantoornament/tex/
	cp doc/cantoornament-doc.tex out/cantoornament/doc/
	cp out/cantoornament-doc.pdf out/cantoornament/doc/
	cd out && zip -r cantoornament.zip cantoornament

clean:
	rm -f out/*.aux out/*.log out/*.pdf out/*.toc out/*.out out/*.png
