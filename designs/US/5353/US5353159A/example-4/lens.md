# Zoom lens, 9 elements, 36.2 to 67.55 mm, f/4.47 to 7.7

- lens: US5353159A/example-4
- source: US5353159A
- example: Example 4, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.2 to 67.55
- f_number: 4.47 to 7.7
- half_field_deg: 30.85 to 17.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Three-unit compact zoom lens system". It
has 9 elements and one aspheric surface. The focal length is 36.2 to 67.55 mm at f/4.47 to 7.7, with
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
| 1 | 36.2 | 4.47 | 30.85 | 3.5 | 9.811 | 6.99862 |
| 2 | 49.5 | 5.85 | 23.6 | 7.059 | 6.252 | 17.074476 |
| 3 | 67.55 | 7.7 | 17.75 | 9.811 | 3.5 | 30.650793 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.4718 | 1.4979 | 1.80518 / 25.43 | element 1 |
| 2 | 10.6506 | 2.7238 | 1.48749 / 70.2 | element 2 |
| 3 | 20.152 | d3 | air |  |
| 4 | infinity | 1.8 | air | stop |
| 5 | -10.8115 | 1 | 1.58913 / 60.97 | element 3 |
| 6 | -24.3782 | 1.9453 | air |  |
| 7 | -59.646 | 2.2517 | 1.6398 / 34.48 | element 4 |
| 8 | -18.0044 | 0.1 | air | asphere |
| 9 | 40.4117 | 1.0004 | 1.80518 / 25.43 | element 5 |
| 10 | 18.5561 | 3.8955 | 1.60729 / 59.38 | element 6 |
| 11 | -21.372 | d11 | air |  |
| 12 | -16.268 | 2.0194 | 1.6398 / 34.48 | element 7 |
| 13 | -14.0288 | 0.2 | air |  |
| 14 | -48.3696 | 1.4 | 1.7725 / 49.66 | element 8 |
| 15 | 296.6189 | 5 | air |  |
| 16 | -14.3611 | 1.7 | 1.72916 / 54.68 | element 9 |
| 17 | -44.1027 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | 1.9134E-05 | 3.0956E-07 | 2.0235E-09 | 2.1753E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 49.5 | mm | 0.198 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 17.075 | mm | 0.0683 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 67.55 | mm | 0.27 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 30.653 | mm | 0.123 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
