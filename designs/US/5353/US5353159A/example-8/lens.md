# Zoom lens, 9 elements, 36.2 to 67.55 mm, f/4.49 to 7.86

- lens: US5353159A/example-8
- source: US5353159A
- example: Example 8, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.2 to 67.55
- f_number: 4.49 to 7.86
- half_field_deg: 30.85 to 17.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Three-unit compact zoom lens system". It
has 9 elements and one aspheric surface. The focal length is 36.2 to 67.55 mm at f/4.49 to 7.86,
with a half field of 30.85 to 17.75 degrees. The table gives 3 positions.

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
| 1 | 36.2 | 4.49 | 30.85 | 3.5 | 10.234 | 7.001132 |
| 2 | 49.5 | 5.92 | 23.6 | 7.318 | 6.416 | 17.71373 |
| 3 | 67.55 | 7.86 | 17.75 | 10.234 | 3.5 | 32.188615 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.7959 | 1.4666 | 1.80518 / 25.43 | element 1 |
| 2 | 10.9889 | 2.5186 | 1.48749 / 70.2 | element 2 |
| 3 | 18.643 | d3 | air |  |
| 4 | infinity | 1.8 | air | stop |
| 5 | -10.7884 | 1 | 1.58913 / 60.97 | element 3 |
| 6 | -27.9676 | 1.9813 | air |  |
| 7 | 139.3309 | 2.3392 | 1.6398 / 34.48 | element 4 |
| 8 | -20.0662 | 0.5012 | air |  |
| 9 | 41.5458 | 1.0004 | 1.80518 / 25.43 | element 5 |
| 10 | 15.7488 | 3.9982 | 1.60729 / 59.38 | element 6 |
| 11 | -25.8684 | d11 | air | asphere |
| 12 | -22.3919 | 2.6169 | 1.6398 / 34.48 | element 7 |
| 13 | -15.3974 | 0.2 | air |  |
| 14 | -30.5013 | 1.4 | 1.7725 / 49.66 | element 8 |
| 15 | -448.7953 | 4.6 | air |  |
| 16 | -14.437 | 1.7 | 1.72916 / 54.68 | element 9 |
| 17 | -42.7598 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | 2.8523E-05 | -1.0242E-07 | 4.3313E-09 | -5.3557E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | lens table of Example 8 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7 | mm | 0.051 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 49.5 | mm | 0.198 | printed | lens table of Example 8 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 17.712 | mm | 0.0708 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 67.55 | mm | 0.27 | printed | lens table of Example 8 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 32.187 | mm | 0.129 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
