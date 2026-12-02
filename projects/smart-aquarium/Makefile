.PHONY: test sim

PYTHON ?= python3

test:
	$(PYTHON) -m unittest discover -s sim -v

sim:
	$(PYTHON) sim/aquarium_sim.py --hours 24
