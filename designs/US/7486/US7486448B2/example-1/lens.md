# Zoom lens, 7 elements, 4.71 to 16.98 mm, f/2.89 to 5.93

- lens: US7486448B2/example-1
- source: US7486448B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.71 to 16.98
- f_number: 2.89 to 5.93
- half_field_deg: 37.15 to 11.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus". It has
7 elements and 3 aspheric surfaces. The focal length is 4.71 to 16.98 mm at f/2.89 to 5.93, with a
half field of 37.15 to 11.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d11 | d13 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 4.71 | 2.89 | 37.15 | 12.3 | 3.22 | 4.02 | 0.526711 |
| 2 | 10.66 | not given | not given | 3.32 | 10.86 | 3.67 | 0.546922 |
| 3 | 16.98 | 5.93 | 11.9 | 0.79 | 19.14 | 2.7 | 0.581209 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.382 | 1.35 | 1.86 / 40 | element 1, asphere |
| 2 | 4.471 | 2.37 | air | asphere |
| 3 | 8.531 | 1.55 | 1.92286 / 18.9 | element 2 |
| 4 | 15.401 | d4 | air |  |
| 5 | infinity | -0.49 | air | stop |
| 6 | 4.121 | 1.9 | 1.76614 / 49.1 | element 3, asphere |
| 7 | 6.575 | 0.62 | 1.72825 / 28.5 | element 4 |
| 8 | 3.619 | 0.51 | air |  |
| 9 | 8.089 | 0.5 | 1.805181 / 25.4 | element 5 |
| 10 | 4.135 | 2.2 | 1.620411 / 60.3 | element 6 |
| 11 | -12.553 | d11 | air |  |
| 12 | 14.99 | 1.35 | 1.622992 / 58.2 | element 7 |
| 13 | 89.039 | d13 | air |  |
| 14 | infinity | 0.22 | 1.54427 / 70.6 |  |
| 15 | infinity | 0.5 | air |  |
| 16 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 1.73311 | 4.70062E-05 | 1.09574E-06 | -1.2488E-08 | -1E-10 |
| 2 | -1.78382 | 1.65677E-03 | -8.711E-06 | 5.06153E-07 | -6.61065E-09 |
| 6 | -0.313943 | -1.6025E-04 | 1.59248E-06 | 0 | -3.5E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.71 | mm | 0.0188 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 10.66 | mm | 0.0426 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 16.98 | mm | 0.0679 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
