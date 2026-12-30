# Zoom lens, 5 elements, 38.57 to 69.58 mm, f/5.6 to 10.09

- lens: US5786945A/example-7
- source: US5786945A
- example: Example 7, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.57 to 69.58
- f_number: 5.6 to 10.09
- half_field_deg: 28.64 to 17.22
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 5 elements and 2
aspheric surfaces. The focal length is 38.57 to 69.58 mm at f/5.6 to 10.09, with a half field of
28.64 to 17.22 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d11 |
|---|---|---|---|---|---|
| 1 | 38.57 | 5.6 | 28.64 | 13.619 | 6.529349 |
| 2 | 51.58 | 7.48 | 22.47 | 6.808 | 21.002017 |
| 3 | 69.58 | 10.09 | 17.22 | 1.582 | 41.036512 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.6033 | 2.3741 | 1.51633 / 64.15 | element 1 |
| 2 | 63.5331 | 0.2 | air |  |
| 3 | 13.5809 | 1.1727 | 1.71736 / 29.51 | element 2, asphere |
| 4 | 9.6274 | 4.592 | air |  |
| 5 | -60.2607 | 8.4198 | 1.48749 / 70.21 | element 3 |
| 6 | -11.4005 | 1 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -52.7977 | 1.5739 | 1.60311 / 60.68 | element 4, asphere |
| 9 | -55 | 8.3789 | air |  |
| 10 | -11.0544 | 1.7399 | 1.51633 / 64.15 | element 5 |
| 11 | -30.1186 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -6.0805E-05 | -6.7642E-07 | -7.4438E-09 | -5.5893E-11 |
| 8 | 0 | 3.2131E-05 | 4.815E-07 | -3.6242E-09 | 2.4886E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.57 | mm | 0.154 | printed | lens table of Example 7 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 6.529 | mm | 0.0261 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 51.58 | mm | 0.206 | printed | lens table of Example 7 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 21.003 | mm | 0.084 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 69.58 | mm | 0.278 | printed | lens table of Example 7 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 41.037 | mm | 0.164 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
