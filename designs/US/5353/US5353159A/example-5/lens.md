# Zoom lens, 9 elements, 36.2 to 67.55 mm, f/4.5 to 7.86

- lens: US5353159A/example-5
- source: US5353159A
- example: Example 5, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.2 to 67.55
- f_number: 4.5 to 7.86
- half_field_deg: 30.85 to 17.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Three-unit compact zoom lens system". It
has 9 elements and one aspheric surface. The focal length is 36.2 to 67.55 mm at f/4.5 to 7.86, with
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
| 1 | 36.2 | 4.5 | 30.85 | 3.5 | 9.991 | 6.999307 |
| 2 | 49.5 | 5.9 | 23.6 | 7.176 | 6.315 | 17.472051 |
| 3 | 67.55 | 7.86 | 17.75 | 9.991 | 3.5 | 31.617183 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.6452 | 1.4695 | 1.80518 / 25.43 | element 1 |
| 2 | 10.8335 | 2.5091 | 1.48749 / 70.2 | element 2 |
| 3 | 18.9729 | d3 | air |  |
| 4 | infinity | 1.8 | air | stop |
| 5 | -10.8293 | 1 | 1.58913 / 60.97 | element 3 |
| 6 | -28.1982 | 1.9787 | air |  |
| 7 | 157.63 | 2.3351 | 1.6398 / 34.48 | element 4 |
| 8 | -20.0441 | 0.4943 | air |  |
| 9 | 40.9546 | 1.0004 | 1.80518 / 25.43 | element 5 |
| 10 | 16.0579 | 3.9815 | 1.60729 / 59.38 | element 6 |
| 11 | -25.7306 | d11 | air | asphere |
| 12 | -21.1326 | 2.4384 | 1.6398 / 34.48 | element 7 |
| 13 | -15.3146 | 0.2 | air |  |
| 14 | -30.6754 | 1.4 | 1.7725 / 49.66 | element 8 |
| 15 | -448.7953 | 4.6 | air |  |
| 16 | -14.6285 | 1.7 | 1.72916 / 54.68 | element 9 |
| 17 | -43.8083 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | 2.8521E-05 | -1.1137E-07 | 4.6633E-09 | -5.5713E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 49.5 | mm | 0.198 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 17.473 | mm | 0.0699 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 67.55 | mm | 0.27 | printed | lens table of Example 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 31.617 | mm | 0.126 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
