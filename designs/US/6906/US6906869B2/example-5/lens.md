# Zoom lens, 8 elements, 29.007 to 101.535 mm, f/4.96 to 13

- lens: US6906869B2/example-5
- source: US6906869B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.007 to 101.535
- f_number: 4.96 to 13
- half_field_deg: 37.38 to 12.12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom optical system and camera comprising the
same". It has 8 elements and 2 aspheric surfaces. The focal length is 29.007 to 101.535 mm at f/4.96
to 13, with a half field of 37.38 to 12.12 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d15 |
|---|---|---|---|---|---|
| 1 | 29.007 | 4.96 | 37.385 | 13.26 | 6.485697 |
| 2 | 54.152 | 8 | 22.115 | 5.7 | 31.664372 |
| 3 | 101.535 | 13 | 12.115 | 1.63 | 79.122247 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -16.974 | 2 | 1.804 / 46.57 | element 1 |
| 2 | 11.536 | 4.04 | 1.70154 / 41.24 | element 2 |
| 3 | -85.814 | 0.2 | air |  |
| 4 | 16.721 | 1.5 | 1.69895 / 30.13 | element 3 |
| 5 | 10.591 | 3.65 | 1.48749 / 70.23 | element 4 |
| 6 | -171.561 | 1.44 | air |  |
| 7 | 24.827 | 3.32 | 1.58313 / 59.38 | element 5 |
| 8 | -21.646 | 1 | air | asphere |
| 9 | infinity | d9 | air | stop |
| 10 | -31.693 | 1.9 | 1.52542 / 55.8 | element 6, asphere |
| 11 | -34.642 | 0.2 | air |  |
| 12 | -52.288 | 2.2 | 1.6398 / 34.46 | element 7 |
| 13 | -26.183 | 4.6 | air |  |
| 14 | -10.58 | 1.6 | 1.741 / 52.64 | element 8 |
| 15 | -68.737 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | 4.98676E-05 | 2.77166E-07 | -1.09047E-08 | 8.59224E-11 |
| 10 | -11.373 | 1.12656E-05 | 8.2017E-08 | 1.04489E-08 | -4.67672E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.007 | mm | 0.116 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 6.48 | mm | 0.0259 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 54.152 | mm | 0.217 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 31.66 | mm | 0.127 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 101.535 | mm | 0.406 | printed | lens table of Example 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 79.09 | mm | 0.316 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
