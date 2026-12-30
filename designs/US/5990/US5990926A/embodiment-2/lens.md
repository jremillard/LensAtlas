# Lithography lens for 248 nm, NA 0.6, embodiment 2

- lens: US5990926A/embodiment-2
- source: US5990926A
- example: Table 2, in text.md
- type: lithography, lenses
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.6
- wavelength_um: 0.2484
- reading: AI

## Description

A reduction lens for wafer steppers and scanners with ultraviolet light of 248 nm, by Nikon, from
the patent "Projection lens systems for excimer laser exposure lithography". All lenses are quartz
glass, a few surfaces are aspheric.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 248.4 nm, the wavelength of the lens.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 100 from surface 1.
- Stop: surface 27.
- Numerical aperture at the object 0.15.
- Field: image heights up to 13.2.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 33.948263 | 1.508379 |  |
| 2 | -334.35529 | 1.078791 | air |  |
| 3 | 371.01033 | 21.177078 | 1.508379 |  |
| 4 | -590.19655 | 0.5 | air |  |
| 5 | 249.20108 | 23.691747 | 1.508379 |  |
| 6 | -580.93892 | 0.5 | air |  |
| 7 | 212.90881 | 38.012588 | 1.508379 |  |
| 8 | 90.63568 | 19.820913 | air |  |
| 9 | -223.85301 | 12.5 | 1.508379 |  |
| 10 | 103.70537 | 23.2604 | air |  |
| 11 | -101.61325 | 12.5 | 1.508379 |  |
| 12 | 432.01891 | 38.781754 | air |  |
| 13 | -362.46092 | 26.770591 | 1.508379 |  |
| 14 | -133.94643 | 0.519919 | air |  |
| 15 | infinity | 32.479806 | 1.508379 |  |
| 16 | -178.44584 | 0.5 | air |  |
| 17 | 191.54849 | 38.998626 | 1.508379 | asphere |
| 18 | -382.82415 | 3.093245 | air |  |
| 19 | 150.30578 | 42.539416 | 1.508379 |  |
| 20 | 73.366 | 36.991882 | air | asphere |
| 21 | -200.4261 | 12.5 | 1.508379 |  |
| 22 | 173.80717 | 30.169201 | air |  |
| 23 | -106.68301 | 45 | 1.508379 | asphere |
| 24 | -178.61121 | 0.758889 | air |  |
| 25 | 1082.82136 | 28.701498 | 1.508379 |  |
| 26 | -253.21379 | 15 | air |  |
| 27 | infinity | 39.663403 | air | stop |
| 28 | 283.43403 | 30.880092 | 1.508379 |  |
| 29 | -1831.68207 | 43.80289 | air |  |
| 30 | 221.87446 | 29.452265 | 1.508379 |  |
| 31 | 1111.11119 | 3.79481 | air |  |
| 32 | 199.98231 | 27.115077 | 1.508379 | asphere |
| 33 | 933.09671 | 47.43535 | air |  |
| 34 | 91.69502 | 43.957072 | 1.508379 |  |
| 35 | 220.21678 | 13.95739 | air | asphere |
| 36 | infinity | 36.611774 | 1.508379 |  |
| 37 | infinity | 21.535202 | air |  |

The number in the material column is the index at 248.4 nm.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 17 | -3.385884 | 0 | -1.66654E-12 | 1.48325E-16 | -3.48675E-21 |
| 20 | -0.520717 | 0 | -7.10503E-12 | -5.60191E-16 | 3.24131E-20 |
| 23 | -0.617002 | 0 | -1.37383E-12 | -5.41984E-17 | -4.20549E-21 |
| 32 | -1.523628 | 0 | 2.8431E-13 | -1.55055E-17 | -4.06815E-22 |
| 35 | 5.379822 | 0 | -5.28964E-12 | -4.8813E-16 | -1.06529E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.001 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.6. The one at the object is
  calculated with the magnification.
- Misprint: the name of the second term A_4 of the aspheric surface is printed as A_3 a second time.
  A_4 is used.
- Field: the image field has a diameter of 26.45 mm.
- With this correction the path difference on the axis at NA 0.6 is 0.018 of a wavelength, so the
  rest of the table is right.
- Misprint: the radius of surface 9 is printed as -223/85301. -223.85301 is used.
- The table was read by an AI from the text of the patent and traced before it was taken.
