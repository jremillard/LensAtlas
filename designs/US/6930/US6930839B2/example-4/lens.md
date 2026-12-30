# Zoom lens, 6 elements, 6 to 17.3 mm, f/2.95 to 4.24

- lens: US6930839B2/example-4
- source: US6930839B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6 to 17.3
- f_number: 2.95 to 4.24
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens device". It has 6 elements and 5
aspheric surfaces. The focal length is 6 to 17.3 mm at f/2.95 to 4.24. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 3 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d7 | d9 | d13 | d15 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6 | 2.95 | not given | 22.102 | 3.742 | 1 | 2.55 | 1.099996 |
| 2 | 10.8 | 3.46 | not given | 8.977 | 4.916 | 6.985 | 2.46 | 1.100441 |
| 3 | 17.3 | 4.24 | not given | 3.301 | 4.596 | 16.317 | 1.116 | 1.100236 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -180.565 | 1 | 1.4931 / 83.58 | element 1, asphere |
| 2 | 8.101 | d2 | air | asphere |
| 3 | infinity | 0.6 | air | stop |
| 4 | 6.286 | 2.725 | 1.74159 / 43.17 | element 2 |
| 5 | -29.861 | 1.3 | air |  |
| 6 | -11.145 | 1 | 1.84666 / 23.82 | element 3, asphere |
| 7 | 10.004 | d7 | air | asphere |
| 8 | 21.104 | 2.414 | 1.80513 / 44.41 | element 4 |
| 9 | -20.523 | d9 | air |  |
| 10 | 10.089 | 3.566 | 1.48749 / 70.44 | element 5 |
| 11 | -8.086 | 0.1 | air |  |
| 12 | -7.873 | 0.8 | 1.5834 / 30.23 | element 6 |
| 13 | 25.439 | d13 | air | asphere |
| 14 | infinity | 2 | 1.51633 / 64.14 |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -7.5826E-04 | 3.4105E-05 | -5.0991E-07 | 2.5871E-09 |
| 2 | 0 | -1.0941E-03 | 2.6338E-05 | 5.1284E-07 | -1.6952E-08 |
| 6 | 0 | -3.1416E-04 | 9.3704E-06 | 4.3331E-06 | -3.4297E-07 |
| 7 | 0 | 5.5006E-04 | 4.3702E-05 | 2.9782E-06 | -2.6895E-07 |
| 13 | 0 | 5.5321E-04 | -2.3535E-05 | 1.122E-06 | -9.3429E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 10.8 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 17.3 | mm | 0.0692 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
