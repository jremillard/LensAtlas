# Zoom lens, 6 elements, 24.7 to 48.5 mm, f/4.5 to 5.75

- lens: US6844987B2/example-1
- source: US6844987B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.7 to 48.5
- f_number: 4.5 to 5.75
- half_field_deg: 41.2 to 24.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fuji Photo Film Co., Ltd. from the patent "Zoom lens system for covering
superwide-angle area". It has 6 elements and 4 aspheric surfaces. The focal length is 24.7 to 48.5
mm at f/4.5 to 5.75, with a half field of 41.2 to 24.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d11 |
|---|---|---|---|---|---|
| 1 | 24.7 | 4.5 | 41.2 | 6.57 | 7.058123 |
| 2 | 34.8 | 5 | 31.87 | 3.28 | 17.047331 |
| 3 | 48.5 | 5.75 | 24.3 | 0.99 | 30.696136 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -27.598 | 0.9 | 1.72825 / 28.3 | element 1 |
| 2 | 12.388 | 0.15 | air |  |
| 3 | 10.683 | 3 | 1.6841 / 31.3 | element 2, asphere |
| 4 | -29.152 | 3.3 | air | asphere |
| 5 | -166.352 | 1 | 1.84666 / 23.8 | element 3 |
| 6 | 16.913 | 3.6 | 1.72342 / 38 | element 4 |
| 7 | -11.383 | d7 | air |  |
| 8 | -39.993 | 3.1 | 1.5247 / 56.2 | element 5, asphere |
| 9 | -24.276 | 4.15 | air | asphere |
| 10 | -8.94 | 1.3 | 1.8042 / 46.5 | element 6 |
| 11 | -41.979 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0.094724 | -1.1894E-04 | 1.9759E-06 | -7.8997E-08 | 7.0939E-09 | -1.3976E-10 |
| 4 | -1.51134 | 1.747E-04 | 1.1643E-06 | 9.9565E-08 | 3.6439E-09 | -8.2077E-11 |
| 8 | 1.3154 | 3.3866E-05 | 2.1413E-06 | -3.7834E-08 | 3.4864E-10 | -1.6897E-12 |
| 9 | -0.119213 | -8.0904E-05 | 1.8057E-06 | -6.5394E-08 | 9.3279E-10 | -7.8828E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.7 | mm | 0.0988 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.05 | mm | 0.0282 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 34.8 | mm | 0.139 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 17.05 | mm | 0.0682 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 48.5 | mm | 0.194 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 30.65 | mm | 0.123 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
