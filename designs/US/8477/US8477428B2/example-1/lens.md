# Zoom lens, 20 elements, 3.4 to 33.26 mm, f/1.65 to 2.88

- lens: US8477428B2/example-1
- source: US8477428B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.4 to 33.26
- f_number: 1.65 to 2.88
- half_field_deg: 41.39 to 5.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the zoom lens". It has 20 elements and one aspheric surface. The focal length is 3.4 to 33.26 mm at
f/1.65 to 2.88, with a half field of 41.39 to 5.15 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 22 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d13 | d21 | d30 | d40 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.4 | 1.65 | 41.39 | 0.5 | 0.67 | 39.48 | 9.86 | 4.2 |
| 2 | 8.94 | 2.17 | 18.55 | 9.73 | 15.64 | 15.28 | 7.18 | 6.88 |
| 3 | 33.26 | 2.88 | 5.15 | 10.5 | 27.91 | 2.25 | 9.86 | 4.2 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 85.331 | 2.5 | 1.883 / 40.8 | element 1 |
| 2 | 31.859 | 12.68 | air |  |
| 3 | -228.03 | 2.93 | 1.92286 / 18.9 | element 2 |
| 4 | -86.36 | 3.96 | air |  |
| 5 | -51.285 | 1.85 | 1.90366 / 31.3 | element 3 |
| 6 | -156.673 | d6 | air |  |
| 7 | 100.266 | 7 | 1.804 / 46.6 | element 4 |
| 8 | -74.83 | 0.2 | air |  |
| 9 | 62.701 | 1.49 | 2.00069 / 25.5 | element 5 |
| 10 | 31.584 | 7.01 | 1.497 / 81.5 | element 6 |
| 11 | -226.654 | 0.2 | air |  |
| 12 | 32.089 | 4.2 | 1.60311 / 60.6 | element 7 |
| 13 | 191.381 | d13 | air |  |
| 14 | 99.1 | 1 | 1.883 / 40.8 | element 8 |
| 15 | 10.315 | 3.35 | air |  |
| 16 | 74.292 | 0.8 | 1.7725 / 49.6 | element 9 |
| 17 | 18.909 | 2.07 | air |  |
| 18 | -59.384 | 0.8 | 1.713 / 53.9 | element 10 |
| 19 | 65.102 | 1 | air |  |
| 20 | 22.133 | 1.98 | 1.92286 / 18.9 | element 11 |
| 21 | 115.082 | d21 | air |  |
| 22 | infinity | 2.75 | air | stop |
| 23 | 43.028 | 1.29 | 1.92286 / 18.9 | element 12 |
| 24 | -159.642 | 0.7 | air |  |
| 25 | -128.856 | 0.9 | 2.00069 / 25.5 | element 13 |
| 26 | 18.938 | 5 | air |  |
| 27 | 20.986 | 3.43 | 1.68893 / 31.1 | element 14, asphere |
| 28 | -34.495 | 3.06 | air |  |
| 29 | -156.327 | 0.9 | 1.6968 / 55.5 | element 15 |
| 30 | 43.583 | d30 | air |  |
| 31 | 33.344 | 4 | 1.497 / 81.5 | element 16 |
| 32 | -24.923 | 0.5 | air |  |
| 33 | 37.517 | 1.85 | 1.59282 / 68.6 | element 17 |
| 34 | -107.865 | 0.68 | air |  |
| 35 | -31.636 | 0.8 | 2.00069 / 25.5 | element 18 |
| 36 | 26.065 | 0.69 | air |  |
| 37 | 63.525 | 2.32 | 1.51633 / 64.1 | element 19 |
| 38 | -29.766 | 0.49 | air |  |
| 39 | 29.808 | 2.57 | 1.65844 / 50.9 | element 20 |
| 40 | -48.254 | d40 | air |  |
| 41 | infinity | 20 | 1.58913 / 61.2 |  |
| 42 | infinity | 3.85 | 1.51633 / 64.1 |  |
| 43 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 27 | -0.879901 | -1.40973E-05 | 6.54251E-09 | -8.95308E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.4 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 20.32 | mm | 0.0813 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 8.94 | mm | 0.0358 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 23 | mm | 0.092 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 33.26 | mm | 0.133 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 20.32 | mm | 0.0813 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
