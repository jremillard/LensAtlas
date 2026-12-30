# Zoom lens, 8 elements, 4.7 to 17.48 mm, f/2.9 to 5.7

- lens: US7619832B2/example-4
- source: US7619832B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.7 to 17.48
- f_number: 2.9 to 5.7
- half_field_deg: 37.05 to 11.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Imaging apparatus". It has 8 elements and 4
aspheric surfaces. The focal length is 4.7 to 17.48 mm at f/2.9 to 5.7, with a half field of 37.05
to 11.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d14 | d20 |
|---|---|---|---|---|---|---|
| 1 | 4.7 | 2.9 | 37.05 | 21.69 | 1.69 | 1.098627 |
| 2 | 12.37 | not given | not given | 3.96 | 8.37 | 1.094611 |
| 3 | 17.48 | 5.7 | 11.5 | 0.79 | 12.82 | 1.084103 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.182 | 1.2 | 1.883 / 40.8 | element 1 |
| 2 | 12.548 | 4.06 | air |  |
| 3 | infinity | 15 | 1.7725 / 49.6 |  |
| 4 | infinity | 0.46 | air |  |
| 5 | 481.879 | 0.6 | 1.883 / 40.8 | element 2 |
| 6 | 10.074 | 0.85 | air |  |
| 7 | 10.76 | 2.2 | 1.84666 / 23.9 | element 3 |
| 8 | 32.602 | d8 | air |  |
| 9 | infinity | 0.8 | air | stop |
| 10 | 6.238 | 2 | 1.6935 / 53.2 | element 4, asphere |
| 11 | -43.029 | 0.48 | air | asphere |
| 12 | 6.306 | 1.6 | 1.6935 / 53.2 | element 5 |
| 13 | 24.26 | 0.5 | 1.80518 / 25.4 | element 6 |
| 14 | 3.536 | d14 | air |  |
| 15 | -94.68 | 0.8 | 1.5927 / 35.3 | element 7 |
| 16 | 22.419 | 4.6 | air |  |
| 17 | -219.255 | 2 | 1.73077 / 40.5 | element 8, asphere |
| 18 | -8.195 | 1.5 | air | asphere |
| 19 | infinity | 1.25 | 1.51633 / 64.1 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | -2.13082 | 9.70421E-04 | 1.88054E-05 | 7.25651E-07 | 1.47315E-07 |
| 11 | 0.687585 | 5.62449E-04 | 2.90541E-05 | 1.23619E-06 | 2.14543E-07 |
| 17 | -524460 | -1.34953E-03 | 7.75565E-06 | 2.40415E-06 | 6.8285E-08 |
| 18 | -3.8627 | -1.1549E-03 | -1.03846E-05 | 2.39892E-06 | 6.30842E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.7 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 12.37 | mm | 0.0495 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 17.48 | mm | 0.0699 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
