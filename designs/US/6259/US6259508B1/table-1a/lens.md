# Lithography lens for 248 nm, NA 0.8, working example 1

- lens: US6259508B1/table-1a
- source: US6259508B1
- example: Tables 1A and 1B, in text.md
- type: lithography, lenses
- elements: 28
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.8
- wavelength_um: 0.2484
- reading: AI

## Description

A reduction lens for wafer steppers and scanners with ultraviolet light of 248 nm, by Nikon, from
the patent "Projection optical system and exposure apparatus and method". A high numerical aperture
with a few aspheric surfaces. All lenses are of quartz.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 248.4 nm, the wavelength of the lens.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 56.938 from surface 1.
- Stop: surface 42.
- Numerical aperture at the object 0.2.
- Field: image heights up to 13.2.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -255.627 | 13 | 1.50839 |  |
| 2 | 306.419 | 8.567 | air |  |
| 3 | 1565.905 | 26.363 | 1.50839 |  |
| 4 | -286.322 | 1 | air |  |
| 5 | 828.381 | 24.476 | 1.50839 |  |
| 6 | -314.474 | 1 | air |  |
| 7 | 332.392 | 29.451 | 1.50839 |  |
| 8 | -407.364 | 1 | air |  |
| 9 | 271.626 | 17 | 1.50839 |  |
| 10 | 204.642 | 6.844 | air |  |
| 11 | 311.458 | 31.538 | 1.50839 |  |
| 12 | -295.797 | 1 | air |  |
| 13 | -2000 | 12.436 | 1.50839 |  |
| 14 | 152.723 | 25.832 | air |  |
| 15 | -224.897 | 12 | 1.50839 |  |
| 16 | 194.016 | 23.075 | air |  |
| 17 | -228.159 | 12.5 | 1.50839 |  |
| 18 | 750 | 29.56 | air |  |
| 19 | -125.249 | 18 | 1.50839 |  |
| 20 | -456.292 | 6.197 | air |  |
| 21 | -316.444 | 29.551 | 1.50839 |  |
| 22 | -168.563 | 1 | air |  |
| 23 | infinity | 40.572 | 1.50839 |  |
| 24 | -267.422 | 1 | air |  |
| 25 | 2178.298 | 44.226 | 1.50839 |  |
| 26 | -317.5 | 1 | air |  |
| 27 | 309.182 | 47.253 | 1.50839 |  |
| 28 | -1355.659 | 1 | air |  |
| 29 | 171.033 | 46.299 | 1.50839 |  |
| 30 | 475.084 | 20.092 | air |  |
| 31 | 465.958 | 20.807 | 1.50839 |  |
| 32 | 118.116 | 46.763 | air |  |
| 33 | -211.023 | 12 | 1.50839 | asphere |
| 34 | 186.008 | 44.783 | air |  |
| 35 | -120.544 | 12.85 | 1.50839 |  |
| 36 | infinity | 11.955 | air |  |
| 37 | -477.419 | 39.938 | 1.50839 | asphere |
| 38 | -169.642 | 4.108 | air |  |
| 39 | infinity | 8.892 | air |  |
| 40 | 684.757 | 40.83 | 1.50839 |  |
| 41 | -391.691 | 0 | air |  |
| 42 | infinity | 9.043 | air | stop |
| 43 | 1500 | 49.893 | 1.50839 |  |
| 44 | -274.486 | 12.401 | air |  |
| 45 | -214.316 | 27.25 | 1.50839 |  |
| 46 | -282.306 | 10 | air |  |
| 47 | 260.941 | 40.402 | 1.50839 |  |
| 48 | 1227.057 | 1 | air |  |
| 49 | 188 | 39.918 | 1.50839 |  |
| 50 | 444.771 | 1 | air |  |
| 51 | 178 | 29.205 | 1.50839 |  |
| 52 | 308.876 | 1 | air |  |
| 53 | 149.162 | 33.19 | 1.50839 |  |
| 54 | 476.624 | 3.871 | air | asphere |
| 55 | 613.189 | 24.077 | 1.50839 |  |
| 56 | 65.511 | 6.493 | air |  |
| 57 | 66.07 | 60 | 1.50839 |  |
| 58 | 367.843 | 8.558 | air |  |

The number in the material column is the index at 248.4 nm.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 33 | 1.212633 | -1.37869E-08 | 3.11693E-12 | 5.04656E-17 | 6.46573E-22 | -3.20804E-25 | 1.66371E-29 |
| 37 | -0.419761 | -3.03031E-09 | -3.82761E-13 | 4.92647E-18 | -1.27524E-21 | 1.11209E-25 | -4.75978E-30 |
| 54 | 0 | 6.78816E-09 | 9.68697E-13 | -5.23581E-17 | 1.18829E-21 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.001 | printed | table header |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.8. The one at the object is
  calculated with the magnification.
- Field: 26.4 mm is the diameter on the wafer. The height is half of it.
- The curvatures c printed next to the aspheric terms of some surfaces do not agree with the radii
  of the main table. The radii are right.
- With NA 0.8 the path difference on the axis is 0.0081 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
