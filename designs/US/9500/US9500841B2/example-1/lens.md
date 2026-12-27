# Zoom lens, 8 elements, 5.1 to 19.89 mm

- lens: US9500841B2/example-1
- source: US9500841B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.1 to 19.89
- f_number: not given
- half_field_deg: 19.77 to 10.26
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens, and imaging apparatus incorporating
the same". It has 8 elements and 7 aspheric surfaces. The focal length is 5.1 to 19.89 mm, with a
half field of 19.77 to 10.26 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table for every position.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 5.1 | not given | not given | 18.67 | 4.72 | 3.02 | 1.17 |
| 2 | 10.09 | not given | 19.77 | 10.28 | 3.01 | 13.63 | 0.66 |
| 3 | 19.89 | not given | 10.26 | 1 | 5.33 | 20.96 | 0.3 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -19.996 | 0.88 | 1.6935 / 53.21 | element 1, asphere |
| 2 | 7.242 | 2.04 | air | asphere |
| 3 | infinity | 8.8 | 1.83481 / 42.71 |  |
| 4 | infinity | 0.83 | air |  |
| 5 | 30.343 | 1.88 | 1.84666 / 23.78 | element 2 |
| 6 | 314.221 | d6 | air |  |
| 7 | infinity | 0.3 | air | stop |
| 8 | 8.846 | 3.01 | 1.497 / 81.61 | element 3, asphere |
| 9 | -19.703 | 0.2 | air | asphere |
| 10 | 12.828 | 2.12 | 1.51633 / 64.14 | element 4 |
| 11 | -40.316 | 1.84 | 1.883 / 40.76 | element 5 |
| 12 | 7.472 | 0.6 | air |  |
| 13 | 10.995 | 2.64 | 1.497 / 81.61 | element 6 |
| 14 | -13.641 | d14 | air |  |
| 15 | 32.583 | 0.8 | 1.52542 / 55.78 | element 7, asphere |
| 16 | 7 | d16 | air | asphere |
| 17 | 177.038 | 2.31 | 1.52542 / 55.78 | element 8 |
| 18 | -5.8 | d18 | air | asphere |
| 19 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.5 | air |  |
| 21 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A16 | A18 |
|---|---|---|---|---|---|---|
| 1 | 0 | -7.76207E-05 | 1.07789E-06 | 0 | 0 | 0 |
| 2 | 0 | -6.11238E-04 | 8.19472E-07 | -9.3422E-08 | 0 | 0 |
| 8 | 0 | -1.32252E-04 | -1.0512E-06 | 0 | 0 | 0 |
| 9 | 0 | 2.00471E-04 | -1.41408E-06 | 1.61251E-08 | 0 | 0 |
| 15 | 0 | 3.408E-04 | -1.74875E-05 | 1.1955E-06 | 0 | 0 |
| 16 | 0 | 3.66164E-04 | -2.04341E-05 | 1.51914E-06 | 0 | 0 |
| 18 | -0.643 | 3.79772E-03 | -1.76528E-04 | 5.12058E-06 | 3.02E+00 | 1.17E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.1 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 10.09 | mm | 0.0404 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 19.89 | mm | 0.0796 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
