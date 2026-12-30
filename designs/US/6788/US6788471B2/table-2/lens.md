# Lithography lens for 157 nm, NA 0.75, table 2

- lens: US6788471B2/table-2
- source: US6788471B2
- example: Table 2, in text.md
- type: lithography, lenses
- elements: 29
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.75
- wavelength_um: 0.1576
- reading: AI

## Description

A reduction lens for wafer scanners with ultraviolet light of 157 nm, by Carl Zeiss, from the patent
"Projection exposure apparatus for microlithography". All lenses are of calcium fluoride.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 157.6 nm, the wavelength of the lens.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 42.9432 from surface 1.
- Stop: surface 41.
- Numerical aperture at the object 0.1875.
- Field: image heights up to 13.6.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -174.6035 | 7 | 1.5584 |  |
| 2 | 321.54 | 6.3958 | air |  |
| 3 | 1194.9899 | 18.5952 | 1.5584 |  |
| 4 | -205.8222 | 0.5 | air |  |
| 5 | 1609.4638 | 16.7329 | 1.5584 |  |
| 6 | -274.1701 | 0.5 | air |  |
| 7 | 570.435 | 17.3278 | 1.5584 |  |
| 8 | -400.5643 | 0.5 | air |  |
| 9 | 338.8401 | 19.5696 | 1.5584 |  |
| 10 | -566.1937061908 | 0.5 | air | asphere |
| 11 | 201.4588 | 20.6507 | 1.5584 |  |
| 12 | 107.1093 | 23.6421 | air |  |
| 13 | -509.2957 | 7 | 1.5584 |  |
| 14 | 165.7732 | 21.192 | air |  |
| 15 | -198.6045 | 7 | 1.5584 |  |
| 16 | 227.4791 | 31.4588 | air |  |
| 17 | -156.9194 | 7 | 1.5584 |  |
| 18 | -499.3707928011 | 9.3437 | air | asphere |
| 19 | -216.9046 | 15.3058 | 1.5584 |  |
| 20 | -140.7311 | 0.9474 | air |  |
| 21 | 9003.1181 | 29.8608 | 1.5584 |  |
| 22 | -203.3927 | 0.5 | air |  |
| 23 | 397.8494 | 36.7732 | 1.5584 |  |
| 24 | -325.4837 | 72.6784 | air |  |
| 25 | 171.5806 | 31.149 | 1.5584 |  |
| 26 | -4452.8009 | 2.7428 | air |  |
| 27 | 185.1372 | 21.8943 | 1.5584 |  |
| 28 | 113.4055 | 29.1156 | air |  |
| 29 | -304.4895 | 7 | 1.5584 |  |
| 30 | 320.8446 | 18.1845 | air |  |
| 31 | -180.9001 | 7 | 1.5584 |  |
| 32 | 211.4019 | 39.844 | air |  |
| 33 | -113.4193 | 7.0775 | 1.5584 |  |
| 34 | 3227.6629 | 12.3152 | air |  |
| 35 | -411.2396 | 18.8966 | 1.5584 |  |
| 36 | -173.5699 | 0.7069 | air |  |
| 37 | -8314.1361 | 35.6647 | 1.5584 |  |
| 38 | -218.2659 | 0.6914 | air |  |
| 39 | 1464.1097 | 22.5136 | 1.5584 |  |
| 40 | -413.4902 | -25 | air |  |
| 41 | infinity | 35.8416 | air | stop |
| 42 | 862.4532 | 17.7633 | 1.5584 |  |
| 43 | -1051.3889 | 0.5 | air |  |
| 44 | 454.8759 | 34.6186 | 1.5584 |  |
| 45 | -413.2828 | 16.3664 | air |  |
| 46 | -221.0089 | 31.449 | 1.5584 |  |
| 47 | -533.8549 | 19.329 | air |  |
| 48 | -321.5987 | 18.0032 | 1.5584 |  |
| 49 | -220.0639 | 0.5008 | air |  |
| 50 | 169.701 | 29.2723 | 1.5584 |  |
| 51 | 436.215 | 0.7849 | air |  |
| 52 | 133.5588 | 27.452 | 1.5584 |  |
| 53 | 247.3219 | 14.4389 | air |  |
| 54 | 959.5639741302 | 12.1128 | 1.5584 | asphere |
| 55 | 415.3065 | 0.9617 | air |  |
| 56 | 135.8181 | 75.7667 | 1.5584 |  |
| 57 | 299.6517 | 6.1253 | air |  |
| 58 | infinity | 3 | 1.5584 |  |
| 59 | infinity | 12 | air |  |

The number in the material column is the index at 157.6 nm.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | -3.40187E-08 | -6.38908E-13 | 5.96171E-17 | -2.74461E-21 |
| 18 | 4.40349 | -5.63445E-09 | -6.61216E-13 | 9.93728E-19 | -2.08941E-21 |
| 54 | 0 | -1.99954E-09 | -3.86786E-13 | 2.34708E-17 | -5.44979E-22 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.001 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.75. The one at the object is
  calculated with the magnification.
- Missing number: the thickness behind surface 55 is not printed. 0.9617 is used. The distance from
  object to image is then the printed 1000 mm, and the magnification is -0.2500.
- Field: 26 mm x 8 mm on the wafer. Half the diagonal is 13.6 mm.
- Index of the calcium fluoride: 1.5584, the value that Carl Zeiss prints in US6683729B1. The
  magnification and the image distance follow from it.
- With this correction the path difference on the axis at NA 0.75 is 0.048 of a wavelength, so the
  rest of the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
