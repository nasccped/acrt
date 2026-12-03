# python runtime to python3 by default.
PYRUN?=python3
SCRIPTS:=./scripts
PY_CALL:=$(PYRUN) $(SCRIPTS)
ARGS:=

ifdef DEBUG
	ARGS+=debug
endif

all: bin

bin:
	$(PY_CALL) $@ $(ARGS)

help:
	$(PY_CALL) $@ $(ARGS)

.PHONY: all bin help
