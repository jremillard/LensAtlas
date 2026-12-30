# Projection lens with an image inside, 25 elements, -11.1 mm, f/2.19

- lens: US12007678B2/example-1
- source: US12007678B2
- example: Example 1, in text.md
- type: projection lens
- elements: 25
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: -11.1
- f_number: 2.19
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens with an image inside by Seiko Epson from the patent "Projection system and
projector with first optical system and second optical system". It has 25 elements with 4 aspheric
surfaces. The focal length is -11.1 mm at f/2.19.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1507 from surface 1.
- Stop: surface 35.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -150.419 | 7.5 | 1.50919 / 56.32 | asphere |
| 2 | 153.318 | 15.74 | air | asphere |
| 3 | 108.006 | 3.94 | 1.83481 / 42.74 |  |
| 4 | 42.953 | 19.96 | air |  |
| 5 | 170.621 | 3.26 | 1.83481 / 42.74 |  |
| 6 | 39.995 | 21.81 | air |  |
| 7 | -68.348 | 2.86 | 1.497 / 81.61 |  |
| 8 | 127.868 | 32.05 | air |  |
| 9 | 343.939 | 10.41 | 1.883 / 40.81 |  |
| 10 | -115.543 | 0.1 | air |  |
| 11 | 140.12 | 9.13 | 1.883 / 40.81 |  |
| 12 | 1471.152 | 67.17 | air |  |
| 13 | 102.439 | 9.73 | 1.618 / 63.40 |  |
| 14 | -64.102 | 7.61 | air |  |
| 15 | -46.476 | 2.05 | 1.738 / 32.33 |  |
| 16 | 160.859 | 3.82 | air |  |
| 17 | -122.314 | 2.02 | 1.86966 / 20.02 |  |
| 18 | 168.799 | 2.94 | air |  |
| 19 | 345.451 | 14.93 | 1.497 / 81.61 |  |
| 20 | -49.673 | 4.62 | air |  |
| 21 | 326.911 | 12.92 | 1.437 / 95.10 |  |
| 22 | -70.798 | 1.69 | air |  |
| 23 | -187.747 | 6.32 | 1.437 / 95.10 |  |
| 24 | -98.076 | 1.16 | air |  |
| 25 | 3527.093 | 8.19 | 1.58699 / 59.48 | asphere |
| 26 | -119.394 | 164.71 | air | asphere |
| 27 | infinity | 12.45 | 1.83481 / 42.72 |  |
| 28 | -135.95 | 36.16 | air |  |
| 29 | -174.66 | 4.39 | 1.738 / 32.33 |  |
| 30 | 147.713 | 9.21 | air |  |
| 31 | -458.416 | 11.04 | 1.83481 / 42.72 |  |
| 32 | -93.557 | 58.22 | air |  |
| 33 | -114.611 | 8.96 | 1.437 / 95.10 |  |
| 34 | -76.366 | 113.25 | air |  |
| 35 | infinity | 28 | air | stop |
| 36 | -2454.824 | 3.42 | 1.48749 / 70.24 |  |
| 37 | -222.448 | 11.51 | air |  |
| 38 | 128.44 | 11.28 | 1.437 / 95.10 |  |
| 39 | -79.575 | 4.72 | air |  |
| 40 | -71.701 | 2 | 1.738 / 32.33 |  |
| 41 | 860 | 6.02 | air |  |
| 42 | 57.277 | 12.18 | 1.437 / 95.10 |  |
| 43 | -372.69 | 0.45 | air |  |
| 44 | -285.811 | 4.71 | 1.738 / 32.33 |  |
| 45 | 69.14 | 11.4 | air |  |
| 46 | 513.693 | 7.86 | 1.437 / 95.10 |  |
| 47 | -145.3 | 10.8 | air |  |
| 48 | 206.867 | 4.02 | 1.86966 / 20.02 |  |
| 49 | 1107.683 | 15.44 | air |  |
| 50 | -518.953 | 6.68 | 1.86966 / 20.02 |  |
| 51 | -115.57 | 15 | air |  |
| 52 | infinity | 70 | 1.5168 / 64.20 | plane plate |
| 53 | infinity | 32.65 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -111.4649 | 1.366163E-04 | -6.428096E-07 | -1.557642E-08 | 1.019733E-10 | 2.650002E-12 | -1.815933E-14 | -7.229382E-17 | 1.84752E-19 | 4.831431E-22 | -5.668487E-23 | 1.143693E-24 | 1.397605E-26 | -1.429345E-28 | 6.830258E-31 | -1.116066E-32 | 8.680185E-35 | 0 |
| 2 | 1.9322 | 1.860209E-04 | -5.407498E-07 | -2.182229E-08 | -1.781996E-10 | 7.055865E-13 | 9.968883E-15 | 9.849165E-16 | -3.622591E-18 | 1.020132E-19 | -2.945852E-21 | -3.428635E-23 | 1.666661E-25 | 1.03616E-26 | -5.880049E-29 | -1.182233E-31 | -1.714698E-34 | 0 |
| 25 | 0 | 0 | 2.464206E-06 | 0 | -2.336798E-09 | 0 | -5.632634E-13 | 0 | 1.120895E-15 | 0 | -1.57084E-18 | 0 | 1.095355E-21 | 0 | -1.722241E-25 | 0 | -4.289037E-29 | 3.941891E-33 |
| 26 | 0 | 0 | 4.471324E-06 | 0 | -2.779875E-09 | 0 | -2.517168E-13 | 0 | 1.227886E-16 | 0 | 7.31447E-21 | 0 | 1.230487E-22 | 0 | 2.405275E-26 | 0 | -4.068513E-29 | 6.032799E-33 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -11.1 | mm | 0.0444 | printed | Table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light makes a real image inside the lens, between the front and the rear part. A usual sign
  rule makes the focal length negative. The patent prints its absolute value.
- The table was read by an AI from the text of the patent and traced before it was taken.
