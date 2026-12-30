# Lithography lens for 365 nm, NA 0.615, embodiment 3

- lens: US5930049A/table-5
- source: US5930049A
- example: Table 5, in text.md
- type: lithography, lenses
- elements: 29
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.2
- numerical_aperture: 0.615
- wavelength_um: 0.365
- reading: AI

## Description

A reduction lens for wafer steppers with the light of the i-line of a mercury lamp (365 nm), by
Nikon, from the patent "Projection optical system and method of using such system for manufacturing
devices". Telecentric on both sides.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 365 nm, the wavelength of the lens.

## System

- Object at a distance of 89.000005 from surface 1.
- Stop: surface 39.
- Numerical aperture at the object 0.123.
- Field: image heights up to 15.6.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1939.55307 | 20 | 1.612652 |  |
| 2 | 281.1139 | 10 | air |  |
| 3 | 449.55943 | 35.270328 | 1.488581 |  |
| 4 | -297.94975 | 0.75 | air |  |
| 5 | 218.50353 | 33.087008 | 1.615481 |  |
| 6 | -14376.50699 | 0.75 | air |  |
| 7 | 244.41294 | 29.787159 | 1.615481 |  |
| 8 | -1864.37795 | 2.687228 | air |  |
| 9 | infinity | 18 | 1.612652 |  |
| 10 | 118.07733 | 18.830325 | air |  |
| 11 | 279.6024 | 27.626374 | 1.488581 |  |
| 12 | -286.15373 | 0.75 | air |  |
| 13 | infinity | 15 | 1.615481 |  |
| 14 | 121.77422 | 29.691393 | air |  |
| 15 | -167.29133 | 15 | 1.488581 |  |
| 16 | 221.37517 | 28.176548 | air |  |
| 17 | -138.14211 | 22.69839 | 1.615481 |  |
| 18 | -694.99352 | 17.324597 | air |  |
| 19 | -185.35363 | 22 | 1.615481 |  |
| 20 | -163.34223 | 0.75 | air |  |
| 21 | -345.59298 | 23 | 1.615481 |  |
| 22 | -212.88125 | 0.75 | air |  |
| 23 | 837.47091 | 26.807371 | 1.615481 |  |
| 24 | -592.54078 | 0.75 | air |  |
| 25 | 459.67736 | 31.017354 | 1.615481 |  |
| 26 | -907.11817 | 0.75 | air |  |
| 27 | 350.77664 | 29.961953 | 1.615481 |  |
| 28 | -2426.68761 | 34.608122 | air |  |
| 29 | 306.42564 | 31.336383 | 1.615481 |  |
| 30 | 852.58779 | 9.33624 | air |  |
| 31 | 1574.58744 | 15 | 1.612652 |  |
| 32 | 153.47868 | 32.327949 | air |  |
| 33 | -218.70659 | 15 | 1.474577 |  |
| 34 | 223.84681 | 32.858042 | air |  |
| 35 | -130.06518 | 34.891416 | 1.612652 |  |
| 36 | infinity | 11.977743 | air |  |
| 37 | -875.00063 | 29.234902 | 1.488581 |  |
| 38 | -197.32427 | 5.753854 | air |  |
| 39 | infinity | 5.75 | air | stop |
| 40 | 10711.4496 | 24.726209 | 1.488581 |  |
| 41 | -362.20077 | 0.75 | air |  |
| 42 | 1119.16124 | 29.083421 | 1.615481 |  |
| 43 | -446.033 | 0.75 | air |  |
| 44 | 406.10622 | 36.912931 | 1.615481 |  |
| 45 | -582.51787 | 10.094086 | air |  |
| 46 | -343.68 | 25 | 1.612652 |  |
| 47 | 405.99622 | 3 | air |  |
| 48 | 419.51179 | 30.258707 | 1.488581 |  |
| 49 | -821.25172 | 0.75 | air |  |
| 50 | 290.40653 | 31.872997 | 1.488581 |  |
| 51 | 5465.29011 | 0.75 | air |  |
| 52 | 193.15728 | 31.609321 | 1.488581 |  |
| 53 | 704.1195 | 0.75 | air |  |
| 54 | 123.03501 | 37.520745 | 1.488581 |  |
| 55 | 456.16128 | 6.394985 | air |  |
| 56 | 615.85448 | 24.530116 | 1.612652 |  |
| 57 | 75.77168 | 19.182042 | air |  |
| 58 | 81.95198 | 50.514912 | 1.615481 |  |
| 59 | 798.82187 | 24.111595 | air |  |

The number in the material column is the index at 365 nm.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.2 |  | 0.0008 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: the patent prints 15.6 mm for the radius of the exposure area on the wafer.
- Aperture: the patent gives the numerical aperture at the image, 0.615. The one at the object is
  calculated with the magnification.
- With NA 0.615 the path difference on the axis is 0.086 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
