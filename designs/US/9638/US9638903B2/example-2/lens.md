# Zoom projection lens, 14 elements, 13 to 19.6 mm, f/2.55 to 3.34

- lens: US9638903B2/example-2
- source: US9638903B2
- example: Example 2, in text.md
- type: zoom projection lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 13 to 19.6
- f_number: 2.55 to 3.34
- half_field_deg: 42.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom projection lens by RICOH COMPANY, LTD. from the patent "Projection zoom lens". It has 14
elements and 4 aspheric surfaces. The focal length is 13 to 19.6 mm at f/2.55 to 3.34, with a half
field of 42.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 20.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d13 | d15 | d20 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 13 | 2.55 | 42.1 | 6.15 | 9.79 | 8.9 | 1.43 | 32.63655 |
| 2 | not given | not given | not given | 9.34 | 3.34 | 5.38 | 2.22 | 38.54436 |
| 3 | 19.6 | 3.34 | not given | 9.63 | 0.8 | 0.8 | 3.02 | 44.437018 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.925 | 2.3 | 1.834 / 37.35 | element 1 |
| 2 | 27.025 | 6.68 | air |  |
| 3 | -50.899 | 4 | 1.53159 / 55.7 | element 2, asphere |
| 4 | -100.04 | 4.62 | air | asphere |
| 5 | 122.391 | 2 | 1.84666 / 23.78 | element 3 |
| 6 | 30.005 | d6 | air |  |
| 7 | 77.762 | 5.81 | 1.7847 / 26.29 | element 4 |
| 8 | -54.705 | 0.3 | air |  |
| 9 | -155.918 | 1.6 | 1.497 / 81.55 | element 5 |
| 10 | 18.674 | 6.59 | air |  |
| 11 | -48.419 | 5.93 | 1.64769 / 33.79 | element 6 |
| 12 | -17.96 | 3.73 | 1.7725 / 49.6 | element 7 |
| 13 | -102.424 | d13 | air |  |
| 14 | 81.589 | 3.49 | 1.697 / 48.52 | element 8 |
| 15 | -486.914 | d15 | air |  |
| 16 | 32.258 | 3.78 | 1.6935 / 50.81 | element 9 |
| 17 | 200.172 | 11.56 | air |  |
| 18 | 20.135 | 4.13 | 1.497 / 81.55 | element 10 |
| 19 | -110.425 | 0.3 | air |  |
| 20 | infinity | d20 | air | stop |
| 21 | -117.692 | 1.6 | 1.834 / 37.35 | element 11 |
| 22 | 12.966 | 4.53 | 1.48749 / 70.44 | element 12 |
| 23 | -65.449 | 2.42 | air |  |
| 24 | -16.005 | 1.55 | 1.8061 / 40.93 | element 13 |
| 25 | -29.327 | 0.25 | air |  |
| 26 | 62.689 | 4.94 | 1.48749 / 70.24 | element 14, asphere |
| 27 | -17.74 | d27 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 7.5167E-05 | -1.3938E-07 | 1.9731E-10 | -2.1512E-14 | -3.1062E-16 | 5.5741E-19 | -3.7441E-22 |
| 4 | 0 | 7.236E-05 | -7.1757E-08 | -1.0107E-10 | 5.0654E-13 | 6.3442E-16 | -3.0366E-18 | 1.9049E-21 |
| 26 | 0 | -1.1005E-05 | 8.1058E-08 | -2.5836E-10 | 5.844E-12 | 0 | 0 | 0 |
| 27 | 0 | 1.9459E-05 | 8.9295E-08 | -7.0144E-10 | 9.6074E-12 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 13 | mm | 0.5 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 19.6 | mm | 0.0784 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
