# Lithography lens with a very wide field for 248 nm, NA 0.65

- lens: US7154585B2/embodiment-2
- source: US7154585B2
- example: Embodiment 2, Table 2, in text.md
- type: lithography, lenses
- elements: 23
- surfaces: sphere, even asphere
- materials: fused silica, one index
- configurations: 1
- object: finite
- magnification: -0.25
- numerical_aperture: 0.65
- wavelength_um: 0.2484
- reading: AI

## Description

A four times reducing lens for making chips, by Nikon. It has 23 lenses of fused silica and no
mirror. It was made for a large image field, 42.2 mm across, so that a whole chip can be exposed at
once or in wide strips. Both sides are telecentric, and some surfaces are aspheric.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The index at 248.4 nm, the wavelength of the patent: SiO2 1.50839.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 85 from surface 1.
- Stop: surface 29.
- Numerical aperture at the object 0.1625.
- Field: image heights up to 21.1.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 370.169 | 36.976 | SiO2 |  |
| 2 | -539.027 | 1 | air |  |
| 3 | 260.614 | 35.323 | SiO2 |  |
| 4 | -1805.66 | 1 | air |  |
| 5 | 237.342 | 21.572 | SiO2 |  |
| 6 | 139.323 | 31.377 | air | asphere |
| 7 | -516.888 | 17 | SiO2 |  |
| 8 | 150 | 42.425 | air |  |
| 9 | -147.29 | 15 | SiO2 |  |
| 10 | 816.066 | 35.905 | air | asphere |
| 11 | -147.082 | 27 | SiO2 |  |
| 12 | -225.4 | 1 | air |  |
| 13 | -41392 | 53.976 | SiO2 |  |
| 14 | -227.618 | 1 | air |  |
| 15 | -8608.53 | 50.952 | SiO2 |  |
| 16 | -284.185 | 1 | air |  |
| 17 | 243.06 | 59.2 | SiO2 |  |
| 18 | -37613.5 | 1 | air |  |
| 19 | 203.88 | 49.991 | SiO2 |  |
| 20 | 1553.442 | 32.55 | air |  |
| 21 | -1036.81 | 17 | SiO2 |  |
| 22 | 148.605 | 42.594 | air | asphere |
| 23 | -191.614 | 15 | SiO2 |  |
| 24 | 189.595 | 41.625 | air | asphere |
| 25 | -146.676 | 18.454 | SiO2 |  |
| 26 | -1600.72 | 18.651 | air |  |
| 27 | -759.531 | 35.576 | SiO2 | asphere |
| 28 | -211.058 | 10.001 | air |  |
| 29 | infinity | 7.194 | air | stop |
| 30 | 2974.88 | 48.903 | SiO2 |  |
| 31 | -260.354 | 1 | air |  |
| 32 | 533.226 | 51.054 | SiO2 |  |
| 33 | -497.281 | 16.334 | air |  |
| 34 | -297.478 | 28 | SiO2 |  |
| 35 | -410.191 | 6.962 | air |  |
| 36 | 432.489 | 35.698 | SiO2 |  |
| 37 | 5542.48 | 1 | air |  |
| 38 | 339.32 | 38.398 | SiO2 |  |
| 39 | 2529.767 | 1.073 | air |  |
| 40 | 205.053 | 40.997 | SiO2 |  |
| 41 | 570.26 | 44.016 | air |  |
| 42 | 526.794 | 28.369 | SiO2 |  |
| 43 | 999.637 | 7.316 | air | asphere |
| 44 | 363.9 | 26.929 | SiO2 |  |
| 45 | 80.011 | 6.368 | air |  |
| 46 | 68.127 | 47.548 | SiO2 |  |
| 47 | 333.792 | 13.6933 | air |  |

SiO2 is fused silica with the index 1.50839.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | -2.583E-08 | -1.4132E-12 | -7.1032E-17 | 9.7808E-22 | -3.4814E-25 |
| 10 | 0 | -5.2948E-09 | 1.6031E-12 | -4.113E-17 | -5.8947E-22 | 3.0968E-26 |
| 22 | 0 | 3.2206E-08 | 1.8939E-12 | 9.9966E-17 | 2.8187E-21 | 4.7609E-25 |
| 24 | 0 | 3.8141E-08 | -3.4162E-12 | 1.2024E-19 | 9.969E-21 | -2.2108E-25 |
| 27 | 0 | 1.2927E-09 | 1.7523E-13 | 3.6435E-18 | 1.1104E-22 | 1.033E-26 |
| 43 | 0 | 2.3875E-08 | 1.3965E-12 | -4.3074E-17 | 3.1012E-21 | -1.9832E-26 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.65 |  | 0.0065 | printed | text |
| image | paraxial image behind the last surface of the table |  | 13.6933 | mm | 0.05 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Correction: two aspheric terms have a misprinted exponent. The term C4 of surface 24 is e-8 and
  not e-6, and the term C6 of surface 27 is e-13 and not e-18. Then the path difference is about
  0.01 wavelength.
- The whole length from reticle to wafer is 1250 mm, as printed.
- Aperture: the numerical aperture 0.65 at the image is printed. The one at the object is this times
  the magnification.
- Field: the greatest image height Y0 is printed.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.01 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
