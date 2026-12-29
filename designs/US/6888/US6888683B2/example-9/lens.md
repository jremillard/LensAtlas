# Zoom lens, 7 elements, 6.95 to 19.82 mm, f/2.8 to 4.9

- lens: US6888683B2/example-9
- source: US6888683B2
- example: Example 9, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.95 to 19.82
- f_number: 2.8 to 4.9
- half_field_deg: 33.2 to 12.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and camera". It has 7 elements and
4 aspheric surfaces. The focal length is 6.95 to 19.82 mm at f/2.8 to 4.9, with a half field of 33.2
to 12.95 degrees. The table gives 3 positions.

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
| 1 | 6.95 | 2.8 | 33.2 | 15.86 | 4.96 | 1.71 | 2.104232 |
| 2 | 10.62 | not given | not given | 8.6 | 6.2 | 5.23 | 2.099385 |
| 3 | 19.82 | 4.9 | 12.95 | 1.53 | 2.4 | 16.16 | 2.101094 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.193 | 1.5 | 1.7433 / 49.3 | element 1 |
| 2 | 6.445 | 3.07 | air | asphere |
| 3 | 10.523 | 1.37 | 1.92286 / 18.9 | element 2 |
| 4 | 15.012 | d4 | air |  |
| 5 | infinity | 0.34 | air | stop |
| 6 | 8.697 | 1.68 | 1.730022 / 52.8 | element 3, asphere |
| 7 | -73.414 | 0.23 | air | asphere |
| 8 | 8.028 | 1.91 | 1.585982 / 61.3 | element 4 |
| 9 | -91.083 | 0.47 | air |  |
| 10 | -589.742 | 0.91 | 1.850011 / 24.9 | element 5 |
| 11 | 5.055 | d11 | air |  |
| 12 | 19.896 | 1.55 | 1.586021 / 40.2 | element 6 |
| 13 | -70.648 | d13 | air |  |
| 14 | 18.366 | 1.66 | 1.73077 / 40.6 | element 7, asphere |
| 15 | 100.005 | 0.75 | air |  |
| 16 | infinity | 3.42 | 1.51633 / 64.2 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -2.4501E-04 | -6.228E-06 | 1.48644E-07 | -8.12579E-09 |
| 6 | 0 | -6.14955E-05 | -6.39531E-07 | 1.80803E-06 | -5.98804E-08 |
| 7 | 0 | 1.31188E-04 | 1.56612E-05 | 3.93817E-07 | 0 |
| 14 | 0 | -1.38609E-04 | 1.35937E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.95 | mm | 0.0278 | printed | lens table of Example 9 in text.md |
| f_2 | focal length | position 2 | 10.62 | mm | 0.0425 | printed | lens table of Example 9 in text.md |
| f_3 | focal length | position 3 | 19.82 | mm | 0.0793 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
