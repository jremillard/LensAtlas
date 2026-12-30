# Zoom lens, 20 elements, 3.4 to 19.95 mm, f/1.65 to 2.88

- lens: US8477428B2/example-4
- source: US8477428B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.4 to 19.95
- f_number: 1.65 to 2.88
- half_field_deg: 41.39 to 8.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the zoom lens". It has 20 elements and one aspheric surface. The focal length is 3.4 to 19.95 mm at
f/1.65 to 2.88, with a half field of 41.39 to 8.55 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 21 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d12 | d20 | d29 | d39 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.4 | 1.65 | 41.39 | 6.23 | 0.69 | 28.73 | 4.32 | 4.2 |
| 2 | 8.58 | 2.17 | 19.26 | 10.75 | 12.57 | 11.17 | 2.41 | 7.27 |
| 3 | 19.95 | 2.88 | 8.55 | 11.33 | 20.83 | 2.69 | 2.95 | 6.37 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.429 | 2.5 | 1.883 / 40.8 | element 1 |
| 2 | 22.513 | 8.49 | air |  |
| 3 | 382.913 | 2 | 1.84666 / 23.9 | element 2 |
| 4 | -179.884 | 1.5 | 1.90366 / 31.3 | element 3 |
| 5 | 40.101 | d5 | air |  |
| 6 | 40.878 | 6.62 | 1.60342 / 38 | element 4 |
| 7 | -55.4 | 0.2 | air |  |
| 8 | 41.431 | 1.5 | 1.84666 / 23.9 | element 5 |
| 9 | 18.625 | 5.58 | 1.48749 / 70.2 | element 6 |
| 10 | 387.123 | 0.2 | air |  |
| 11 | 33.478 | 3.08 | 1.744 / 44.8 | element 7 |
| 12 | -240.224 | d12 | air |  |
| 13 | 687.031 | 1 | 1.883 / 40.8 | element 8 |
| 14 | 9.777 | 2.25 | air |  |
| 15 | 68.652 | 0.8 | 1.7725 / 49.6 | element 9 |
| 16 | 19.413 | 1.35 | air |  |
| 17 | -70.965 | 0.8 | 1.713 / 53.9 | element 10 |
| 18 | 44.502 | 0.65 | air |  |
| 19 | 18.575 | 1.75 | 1.92286 / 18.9 | element 11 |
| 20 | 97.695 | d20 | air |  |
| 21 | infinity | 2.38 | air | stop |
| 22 | 21.325 | 1.68 | 1.92286 / 18.9 | element 12 |
| 23 | -387.249 | 0.7 | air |  |
| 24 | -29.767 | 0.9 | 2.0033 / 28.3 | element 13 |
| 25 | 21.954 | 5 | air |  |
| 26 | 20.801 | 3.65 | 1.68893 / 31.1 | element 14, asphere |
| 27 | -28.138 | 2.94 | air |  |
| 28 | -238.258 | 0.9 | 1.834 / 37.2 | element 15 |
| 29 | 23.346 | d29 | air |  |
| 30 | 19.45 | 4.01 | 1.48749 / 70.2 | element 16 |
| 31 | -25.408 | 0.49 | air |  |
| 32 | 33.338 | 1.85 | 1.60311 / 60.6 | element 17 |
| 33 | -96.142 | 0.68 | air |  |
| 34 | -27.65 | 0.8 | 2.00069 / 25.5 | element 18 |
| 35 | 21.446 | 0.7 | air |  |
| 36 | 48.563 | 2.45 | 1.60311 / 60.6 | element 19 |
| 37 | -26.652 | 0.49 | air |  |
| 38 | 21.395 | 2.65 | 1.6968 / 55.5 | element 20 |
| 39 | -87.853 | d39 | air |  |
| 40 | infinity | 20 | 1.58913 / 61.2 |  |
| 41 | infinity | 3.85 | 1.51633 / 64.1 |  |
| 42 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 26 | -0.626476 | -1.35973E-05 | -3.81927E-09 | -1.15496E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.4 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 20.33 | mm | 0.0813 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 8.58 | mm | 0.0343 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 23.39 | mm | 0.0936 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 19.95 | mm | 0.0798 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 22.49 | mm | 0.09 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
