#-*-Makefile-*-
##
plotvalley.eps: plotvalley.gp bto.dat Makefile
	./$<  -41.29250337175599 "2023-12-03-mace-128-L1_epoch-199.model" "with D3 van der Waals correction"
bto.dat:
	./bto.sh
clean:
	rm -f *.log bto*.py *dat *.eps *.pdf
