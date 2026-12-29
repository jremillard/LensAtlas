# Zoom lens, 9 elements, 36.2 to 67.55 mm, f/4.5 to 7.66

- lens: US5353159A/example-7
- source: US5353159A
- example: Example 7, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.2 to 67.55
- f_number: 4.5 to 7.66
- half_field_deg: 30.85 to 17.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Three-unit compact zoom lens system". It
has 9 elements and one aspheric surface. The focal length is 36.2 to 67.55 mm at f/4.5 to 7.66, with
a half field of 30.85 to 17.75 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d11 | d17 |
|---|---|---|---|---|---|---|
| 1 | 36.2 | 4.5 | 30.85 | 3.162 | 7.515 | 7.389937 |
| 2 | 49.5 | 5.85 | 23.6 | 6.246 | 4.431 | 16.479713 |
| 3 | 67.55 | 7.66 | 17.75 | 8.653 | 2.024 | 28.701837 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.1779 | 1.833 | 1.80518 / 25.43 | element 1 |
| 2 | 9.9386 | 3.9356 | 1.48749 / 70.2 | element 2 |
| 3 | 22.3543 | d3 | air |  |
| 4 | infinity | 2.3446 | air | stop |
| 5 | -11.2947 | 1 | 1.58913 / 60.97 | element 3 |
| 6 | -30.8349 | 1.6015 | air |  |
| 7 | -619.4777 | 1.7692 | 1.6398 / 34.48 | element 4 |
| 8 | -19.2825 | 0.9317 | air |  |
| 9 | 35.1756 | 1 | 1.80518 / 25.43 | element 5 |
| 10 | 17.2468 | 3.5688 | 1.60729 / 59.38 | element 6 |
| 11 | -23.2843 | d11 | air | asphere |
| 12 | -18.5834 | 2.5752 | 1.6398 / 34.48 | element 7 |
| 13 | -13.5522 | 0.2 | air |  |
| 14 | -22.5824 | 1 | 1.7725 / 49.66 | element 8 |
| 15 | -175.796 | 4 | air |  |
| 16 | -14.8727 | 1 | 1.72916 / 54.68 | element 9 |
| 17 | -49.727 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | 4.1618E-05 | 6.6939E-09 | 2.3548E-09 | -9.3448E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | lens table of Example 7 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.39 | mm | 0.0296 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 49.5 | mm | 0.198 | printed | lens table of Example 7 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 16.48 | mm | 0.0659 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 67.55 | mm | 0.27 | printed | lens table of Example 7 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 28.704 | mm | 0.115 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
