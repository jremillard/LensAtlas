# Zoom lens, 13 elements, 68 to 36 mm, f/2.83

- lens: US5000550A/example-6
- source: US5000550A
- example: Example 6, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 68 to 36
- f_number: 2.83
- half_field_deg: 17.5 to 31
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Wide-angle type zoom lens having inner-focus
lens". It has 13 elements and one aspheric surface. The focal length is 68 to 36 mm at f/2.83, with
a half field of 17.5 to 31 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d15 | d19 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 68 | 2.828 | 17.5 | 0.53 | 19.62 | 2.25 | 65.380908 |
| 2 | 52.15 | 2.828 | not given | 14.35 | 11.23 | 10.64 | 59.146316 |
| 3 | 36 | 2.828 | 31 | 41.57 | 2.84 | 19.03 | 52.902519 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 170.401 | 2.2 | 1.7725 / 49.6 | element 1, asphere |
| 2 | 38.654 | 6.72 | air |  |
| 3 | 27914.496 | 2.61 | 1.59551 / 39.2 | element 2 |
| 4 | -199.923 | 9.49 | air |  |
| 5 | -227.614 | 1.88 | 1.883 / 40.8 | element 3 |
| 6 | 74.754 | 2 | air |  |
| 7 | 76.89 | 3.43 | 1.84666 / 23.9 | element 4 |
| 8 | 1029.569 | d8 | air |  |
| 9 | 137.971 | 1.5 | 1.84666 / 23.9 | element 5 |
| 10 | 45.733 | 5.23 | 1.71299 / 55.8 | element 6 |
| 11 | -215.202 | 0.15 | air |  |
| 12 | 57.161 | 3.51 | 1.816 / 46.6 | element 7 |
| 13 | 260.207 | 0.15 | air |  |
| 14 | 54.11 | 3.56 | 1.6968 / 55.5 | element 8 |
| 15 | 130.159 | d15 | air |  |
| 16 | -390.802 | 2.78 | 1.84666 / 23.9 | element 9 |
| 17 | -79.177 | 2 | 1.6968 / 55.5 | element 10 |
| 18 | 66.96 | 2.94 | air |  |
| 19 | infinity | d19 | air | stop |
| 20 | -180.697 | 1.3 | 1.84666 / 23.9 | element 11 |
| 21 | 42.99 | 2.18 | air |  |
| 22 | -183.268 | 1.96 | 1.7725 / 49.6 | element 12 |
| 23 | -70.432 | 0.15 | air |  |
| 24 | 62.463 | 4.44 | 1.7725 / 49.6 | element 13 |
| 25 | -65.548 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.08E-06 | -3.95E-10 | 8.48E-13 | -7.06E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 68 | mm | 0.272 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 52.15 | mm | 0.209 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 36 | mm | 0.144 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
