# Lithography lens for 157 nm, NA 0.82, table 3

- lens: US6556353B2/table-3
- source: US6556353B2
- example: Tables 3 and 4, in text.md
- type: lithography, lenses
- elements: 27
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.82
- wavelength_um: 0.15762
- reading: AI

## Description

A reduction lens for wafer scanners with ultraviolet light of 157 nm, by Nikon, from the patent
"Projection optical system, projection exposure apparatus, and projection exposure method". Lenses
of calcium fluoride and barium fluoride.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 157.6 nm, the wavelength of the lens.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 50.8015 from surface 1.
- Stop: surface 41.
- Numerical aperture at the object 0.205.
- Field: image heights up to 10.3.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -347.5929 | 13.537 | 1.5593067 |  |
| 2 | 302.2015382058 | 20.7597 | air | asphere |
| 3 | -110 | 50 | 1.5593067 |  |
| 4 | -2422.5818 | 1.7471 | air |  |
| 5 | -2557.3485410327 | 50 | 1.5593067 | asphere |
| 6 | -207.0381 | 1.0688 | air |  |
| 7 | 2275.8968 | 37.3056 | 1.5593067 |  |
| 8 | -321.1111 | 1.7501 | air |  |
| 9 | 406.1096 | 36.325 | 1.5593067 |  |
| 10 | -1319.2733 | 111.4377 | air |  |
| 11 | 363.1627 | 32.132 | 1.5593067 |  |
| 12 | -5758.5764 | 2.7021 | air |  |
| 13 | 249.7397 | 41.8375 | 1.5593067 |  |
| 14 | 607.9173 | 1.1264 | air |  |
| 15 | 163.5659 | 50 | 1.5593067 |  |
| 16 | 148.5034564179 | 16.1258 | air | asphere |
| 17 | infinity | 13 | 1.65669 |  |
| 18 | 125.8 | 28.5996 | air |  |
| 19 | -132.263 | 50 | 1.5593067 |  |
| 20 | -200 | 1.0311 | air | asphere |
| 21 | -204.6707 | 30 | 1.65669 |  |
| 22 | 360.1149 | 26.866 | air |  |
| 23 | -141.2335 | 50 | 1.65669 |  |
| 24 | 1284.6424 | 1 | air |  |
| 25 | 1167.0109348925 | 43.1926 | 1.5593067 | asphere |
| 26 | -194.508 | 1 | air |  |
| 27 | 2953.2036 | 38.5362 | 1.5593067 |  |
| 28 | -289.007 | 1 | air |  |
| 29 | 938.5634 | 42.5674 | 1.5593067 |  |
| 30 | -327.2097 | 1 | air |  |
| 31 | -471.4329 | 20 | 1.65669 |  |
| 32 | 288.9697 | 4.2221 | air |  |
| 33 | 259.9177 | 32.6625 | 1.5593067 |  |
| 34 | 845.9434 | 1 | air |  |
| 35 | 357.3411 | 53.9026 | 1.5593067 |  |
| 36 | -361.0948 | 8.2291 | air |  |
| 37 | -273.6992 | 20 | 1.65669 |  |
| 38 | 518.028 | 1 | air |  |
| 39 | 362.2033 | 45.0799 | 1.5593067 |  |
| 40 | -584.1011 | 5 | air |  |
| 41 | infinity | 28.8776 | air | stop |
| 42 | -372.1126 | 20.2571 | 1.65669 |  |
| 43 | 345.993 | 1.4781 | air |  |
| 44 | 355.4385 | 38.2789 | 1.5593067 |  |
| 45 | -1275.1287 | 1 | air |  |
| 46 | 250 | 41.8111 | 1.5593067 |  |
| 47 | 1545.4839 | 20.7769 | air |  |
| 48 | 189.9749 | 40 | 1.5593067 |  |
| 49 | 517.611 | 3.3286 | air |  |
| 50 | 174.8289 | 50 | 1.5593067 |  |
| 51 | 696.0056237254 | 2.2748 | air | asphere |
| 52 | 109.128 | 45.4321 | 1.5593067 |  |
| 53 | 255.1554151634 | 7.6757 | air | asphere |
| 54 | -2268.6099 | 50 | 1.5593067 |  |
| 55 | infinity | 10.0487 | air |  |

The number in the material column is the index at 157.6 nm.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | -1.55401E-07 | 9.80748E-12 | -5.91884E-16 | 7.78132E-20 | -5.93033E-24 | 0 |
| 5 | 0 | -2.46491E-08 | 8.92562E-13 | -2.49615E-17 | 1.52447E-21 | -4.75574E-26 | 0 |
| 16 | 0 | -2.26886E-08 | -1.15109E-12 | -2.48542E-17 | -9.06227E-23 | 6.0621E-25 | 0 |
| 20 | 0 | 4.34229E-08 | -1.65895E-12 | -1.73872E-16 | -1.73641E-20 | 3.77326E-24 | 0 |
| 25 | 0 | -1.8645E-08 | 4.92544E-13 | -1.10213E-17 | 3.66735E-22 | 8.85589E-27 | 0 |
| 51 | 0 | 5.59146E-08 | -8.39865E-13 | 7.21048E-17 | -1.69616E-21 | 1.32821E-25 | 0 |
| 53 | 0 | -4.52005E-08 | 4.93162E-13 | -1.09591E-15 | 1.89066E-20 | 3.84582E-24 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.001 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.82. The one at the object is
  calculated with the magnification.
- Index: printed in the text, 1.5593067 for calcium fluoride and 1.65669 for barium fluoride at
  157.62 nm.
- Field: the round image field has a diameter of 20.6 mm.
- Aspheres: the curvatures at the axis and the terms are in table 4.
- With NA 0.82 the path difference on the axis is below 0.01 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
