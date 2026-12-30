# Lithography lens for 157 nm, NA 0.9

- lens: US6992834B2/table-5
- source: US6992834B2
- example: Table 5, in text.md
- type: lithography, lenses
- elements: 30
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.9
- wavelength_um: 0.15763
- reading: AI

## Description

A reduction lens for wafer steppers and scanners with ultraviolet light of 157 nm, by Carl Zeiss,
from the patent "Objective with birefringent lenses". Two kinds of crystal, calcium fluoride and
barium fluoride, are used to cancel the double refraction of the crystals.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 157.6 nm, the wavelength of the lens.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 27.171 from surface 1, in a medium 1.00031429.
- Stop: surface 44.
- Numerical aperture at the object 0.225.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.6027 | 1.00031429 |  |
| 2 | 1061.675826556 | 13.953625578 | 1.55929035 | asphere |
| 3 | -222.590363847 | 11.082142717 | 1.00031429 |  |
| 4 | -157.249356272 | 7.543745668 | 1.55929035 |  |
| 5 | -129.324382164 | 15.230914993 | 1.00031429 |  |
| 6 | -298.401442448 | 9.897431811 | 1.55929035 |  |
| 7 | -152.990410012 | 15.53098047 | 1.00031429 |  |
| 8 | -73.804349727 | 7.511974381 | 1.55929035 |  |
| 9 | -68.772866079 | 2.469611066 | 1.00031429 | asphere |
| 10 | -86.143995548 | 5 | 1.55929035 | asphere |
| 11 | -161.227481163 | 4.725748925 | 1.00031429 |  |
| 12 | -130.938329597 | 5 | 1.55929035 |  |
| 13 | 155.316507259 | 34.191133253 | 1.00031429 |  |
| 14 | -93.255132327 | 5.130318518 | 1.55929035 |  |
| 15 | 7486.670901531 | 19.490322221 | 1.00031429 | asphere |
| 16 | -420.536288297 | 30.454322229 | 1.55929035 |  |
| 17 | -143.722201412 | 0.681802949 | 1.00031429 |  |
| 18 | -3624.350424629 | 50.42802916 | 1.55929035 | asphere |
| 19 | -193.918240338 | 1.648626119 | 1.00031429 |  |
| 20 | -381.431673592 | 21.494074503 | 1.55929035 |  |
| 21 | -235.399633112 | 0.500394232 | 1.00031429 |  |
| 22 | 670.712968508 | 22.239667779 | 1.55929035 |  |
| 23 | -3055.972758241 | 6.194278465 | 1.00031429 |  |
| 24 | -3405.412865559 | 38.831158026 | 1.55929035 |  |
| 25 | -285.128387832 | 2.978032471 | 1.00031429 |  |
| 26 | 138.66812523 | 57.186436823 | 1.55929035 |  |
| 27 | -3173.419655113 | 0.784917089 | 1.00031429 | asphere |
| 28 | 2840.159832729 | 6.872193317 | 1.55929035 |  |
| 29 | 145.833126675 | 16.75983025 | 1.00031429 |  |
| 30 | 296.21192563 | 7.300559586 | 1.55929035 |  |
| 31 | 195.715007323 | 31.346449982 | 1.00031429 |  |
| 32 | -213.690213092 | 5.847699943 | 1.55929035 |  |
| 33 | 101.827276654 | 61.033500873 | 1.00031429 | asphere |
| 34 | -108.150341946 | 5.406942168 | 1.55929035 |  |
| 35 | 1262.605969309 | 20.791804856 | 1.00031429 |  |
| 36 | -411.476339848 | 26.607794783 | 1.55929035 |  |
| 37 | -198.851000275 | 1.066850502 | 1.00031429 |  |
| 38 | -805.359774792 | 26.181501868 | 1.55929035 |  |
| 39 | -251.91069766 | 1.467243822 | 1.00031429 |  |
| 40 | -1008.131874684 | 24.151274039 | 1.55929035 |  |
| 41 | -316.472185448 | 2.185687274 | 1.00031429 |  |
| 42 | 932.984348579 | 40.192256872 | 1.55929035 |  |
| 43 | -392.30392756 | 12.7366 | 1.00031429 |  |
| 44 | infinity | -8.4911 | 1.00031429 | stop |
| 45 | 284.837295967 | 20.896784451 | 1.55929035 | asphere |
| 46 | 486.071969432 | 0.503770121 | 1.00031429 |  |
| 47 | 381.111228515 | 47.237624183 | 1.55929035 |  |
| 48 | -669.908935384 | 31.063729028 | 1.00031429 |  |
| 49 | -228.427422993 | 13.144938673 | 1.55929035 |  |
| 50 | -255.766924263 | 16.107278882 | 1.00031429 | asphere |
| 51 | -195.692064836 | 17.149572861 | 1.55929035 | asphere |
| 52 | -200.536497727 | 2.818541941 | 1.00031429 |  |
| 53 | 201.606747686 | 20.267700093 | 1.55929035 |  |
| 54 | 312.077129121 | 1.754977081 | 1.00031429 |  |
| 55 | 108.598460895 | 24.609082224 | 1.55929035 |  |
| 56 | 160.779335167 | 0.982116925 | 1.00031429 |  |
| 57 | 111.41351434 | 31.169293264 | 1.55929035 |  |
| 58 | 756.917707588 | 7.077400545 | 1.00031429 | asphere |
| 59 | infinity | 20.925 | 1.65671094 |  |
| 60 | infinity | 4.387900541 | 1.00031429 |  |
| 61 | infinity | 19.964 | 1.65671094 |  |
| 62 | infinity | 8.633490536 | 1.00031429 |  |

The number in the material column is the index at 157.6 nm.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 1.27093579E-07 | 7.76927592E-13 | -4.41999773E-17 | 2.78179181E-19 | -1.12372551E-22 | 2.18773879E-26 | -2.1833491E-30 |
| 9 | -1.3312 | -4.02420475E-07 | 2.2058165E-11 | -2.20083645E-14 | 4.39133697E-18 | -7.92600342E-22 | 7.86008305E-26 | -7.49130102E-30 |
| 10 | -1.1417 | 1.31661037E-07 | 1.52909621E-11 | -1.6467355E-14 | 3.578019E-18 | -4.89592608E-22 | 2.43358423E-26 | 5.42673243E-31 |
| 15 | 0 | 1.34746166E-07 | -2.1970798E-11 | 1.19809933E-15 | 4.41304795E-20 | -2.36028272E-23 | 2.8597649E-27 | -1.39202611E-31 |
| 18 | 0 | 6.85758229E-09 | -4.88429053E-13 | -6.40561776E-18 | -3.87529291E-22 | 3.22424045E-26 | 3.42441759E-32 | -4.01546184E-35 |
| 27 | 0 | 2.24065736E-08 | -4.47580423E-13 | -4.08430163E-17 | 4.34954531E-21 | -3.28276786E-25 | 1.42013157E-29 | -2.61180809E-34 |
| 33 | 0 | -2.85549971E-08 | -1.12809529E-11 | -1.98046472E-16 | -1.75029023E-20 | -4.90027056E-24 | 8.60816174E-28 | -8.77108451E-32 |
| 45 | 0.0421 | 7.33394387E-10 | -2.21444405E-14 | -9.51149419E-20 | 2.68776283E-24 | 1.96816684E-27 | -6.3621664E-32 | 2.62484068E-36 |
| 50 | 0 | 3.11597757E-10 | -2.30718484E-14 | -3.44266709E-19 | 1.54982059E-22 | -9.00359911E-27 | 2.05547193E-31 | -4.18679528E-36 |
| 51 | 0 | -4.08421793E-10 | 5.68649142E-14 | 3.49523839E-18 | -4.55232668E-23 | -6.60458404E-27 | 1.30837939E-31 | -8.08769377E-37 |
| 58 | 0 | 4.37943974E-08 | 1.52437255E-12 | -5.29226023E-16 | 6.10946275E-20 | -4.89965852E-24 | 2.89803396E-28 | -8.8809089E-33 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.001 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Look again: the blur at the edge of the field is about 2 um. The patent does not give the field,
  so the one used may be too large.
- Aperture: the patent gives the numerical aperture at the image, 0.9. The one at the object is
  calculated with the magnification.
- Stop: neither text nor table marks it clearly. Surface 44 is a plane without glass in the widest
  group of lenses, so it is taken.
- Table 1 of this patent is not repeated here: it is the lens of table 6 of US6646718B2.
- The spaces between the lenses are filled with gas (nitrogen, helium or air). The material column
  gives its index, a little above 1.
- With NA 0.9 the path difference on the axis is 0.051 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
