# Lithography lens for 193 nm, NA 0.65, example 7

- lens: US6459534B1/example-7
- source: US6459534B1
- example: Numerical example 7, in text.md
- type: lithography, lenses
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.65
- wavelength_um: 0.1934
- reading: AI

## Description

A reduction lens for wafer scanners with ultraviolet light of 193 nm, by Canon, from the patent
"Projection optical system and projection exposure apparatus with the same, and device manufacturing
method". All lenses are quartz glass.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 193.4 nm, the wavelength of the lens.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 59.534 from surface 1.
- Stop: surface 29.
- Numerical aperture at the object 0.1625.
- Field: image heights up to 13.65.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 16.6 | 1.56020 |  |
| 2 | -202.38 | 0.8 | air | asphere |
| 3 | 280.147 | 18.709 | 1.56020 |  |
| 4 | -445.924 | 22.855 | air |  |
| 5 | infinity | 18.941 | 1.56020 |  |
| 6 | 107.558 | 15.137 | air | asphere |
| 7 | infinity | 11 | 1.56020 |  |
| 8 | 106.669 | 39.484 | air | asphere |
| 9 | infinity | 22.061 | 1.56020 |  |
| 10 | -180.483 | 0.8 | air | asphere |
| 11 | 187.38 | 24.573 | 1.56020 |  |
| 12 | -623.254 | 10 | air |  |
| 13 | 140.566 | 23.964 | 1.56020 |  |
| 14 | 107.526 | 29.179 | air |  |
| 15 | -151.972 | 11 | 1.56020 |  |
| 16 | 171.516 | 30.143 | air |  |
| 17 | -112.343 | 11 | 1.56020 | asphere |
| 18 | infinity | 30.281 | air |  |
| 19 | -435.825 | 46.381 | 1.56020 |  |
| 20 | -127 | 0.8 | air |  |
| 21 | 325.622 | 46.741 | 1.56020 |  |
| 22 | -410.69 | 0.8 | air |  |
| 23 | 187.578 | 45.209 | 1.56020 | asphere |
| 24 | infinity | 46.773 | air |  |
| 25 | -482.595 | 11 | 1.56020 |  |
| 26 | 157.836 | 41.196 | air |  |
| 27 | -175.762 | 11 | 1.56020 |  |
| 28 | 253.867 | 15.534 | air |  |
| 29 | infinity | 31.669 | air | stop |
| 30 | infinity | 40.31 | 1.56020 |  |
| 31 | -213.855 | 1.457 | air | asphere |
| 32 | 794.896 | 33.225 | 1.56020 |  |
| 33 | -385.054 | 0.8 | air |  |
| 34 | 308.035 | 38.589 | 1.56020 |  |
| 35 | -847.571 | 0.8 | air |  |
| 36 | 145.851 | 47 | 1.56020 |  |
| 37 | 284.015 | 70.097 | air |  |
| 38 | 232.327 | 44.283 | 1.56020 | asphere |
| 39 | infinity | 30.275 | air |  |

The number in the material column is the index at 193.4 nm.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | 3.441391E-08 | -2.616189E-12 | 9.175226E-17 | -2.861419E-20 | 8.10447E-24 | -7.296145E-28 |
| 6 | 0 | -7.554035E-08 | -8.11344E-12 | 4.32058E-15 | 6.0999E-19 | -1.472017E-22 | 2.367379E-26 |
| 8 | 0 | -1.174998E-07 | 1.010874E-11 | -5.601546E-15 | -5.325149E-19 | 1.095341E-22 | -7.413466E-27 |
| 10 | 0 | -7.107743E-08 | -5.995307E-12 | -3.259545E-16 | 3.02966E-21 | -4.964934E-24 | 2.870385E-28 |
| 17 | 0 | -6.901972E-08 | -6.690174E-12 | -3.236268E-16 | 7.966691E-20 | -2.373952E-23 | 5.464713E-27 |
| 23 | 0 | 3.462617E-10 | 2.376572E-13 | 1.798095E-18 | 4.781755E-22 | -1.877552E-26 | 1.18918E-30 |
| 31 | 0 | 1.055515E-09 | -3.651336E-14 | -1.317019E-18 | 7.398814E-23 | -1.02599E-26 | 6.116071E-31 |
| 38 | 0 | 7.064793E-09 | -9.877785E-12 | -4.240566E-17 | -3.792715E-20 | -1.452718E-24 | 1.117639E-27 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.001 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.65. The one at the object is
  calculated with the magnification.
- Misprint: the index of row 5 is printed as 0.56020. 1.56020 is used.
- Field: the image field has a diameter of 27.3 mm.
- Last thickness: from the printed distance of 1000 mm between mask and wafer.
- With this correction the path difference on the axis at NA 0.65 is 0.013 of a wavelength, so the
  rest of the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
