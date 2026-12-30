# Zoom lens, 13 elements, 4.33 to 152.52 mm, f/3.5 to 5.98

- lens: US9110275B2/example-4
- source: US9110275B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.33 to 152.52
- f_number: 3.5 to 5.98
- half_field_deg: 37.6 to 1.46
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image-pickup apparatus". It has
13 elements and 2 aspheric surfaces. The focal length is 4.33 to 152.52 mm at f/3.5 to 5.98, with a
half field of 37.6 to 1.46 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d12 | d19 | d21 | d24 | d26 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.33 | 3.5 | 37.6 | 0.78 | 32.35 | 9.8 | 2.69 | 3.78 | 8.24 | 0.535261 |
| 2 | 14.13 | 5.1 | 15.3 | 15.56 | 13.63 | 1.04 | 9.67 | 5.19 | 10.41 | 0.526516 |
| 3 | 152.52 | 5.98 | 1.46 | 61.89 | 1.12 | 0.51 | 7.43 | 14.18 | 6.17 | 0.551751 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 97.666 | 1.3 | 1.8061 / 33.3 | element 1 |
| 2 | 45.645 | 5.82 | 1.497 / 81.5 | element 2 |
| 3 | -753.469 | 0.18 | air |  |
| 4 | 44.267 | 4.23 | 1.60311 / 60.6 | element 3 |
| 5 | 169.632 | d5 | air |  |
| 6 | 74.581 | 0.7 | 1.83481 / 42.7 | element 4 |
| 7 | 8.461 | 5.55 | air |  |
| 8 | -31.973 | 0.55 | 1.7725 / 49.6 | element 5 |
| 9 | 26.091 | 0.2 | air |  |
| 10 | 17.445 | 2.15 | 1.92286 / 18.9 | element 6 |
| 11 | 94.135 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 9.546 | 3.03 | 1.55332 / 71.7 | element 7, asphere |
| 14 | -131.855 | 2.5 | air | asphere |
| 15 | 24.58 | 0.55 | 1.64769 / 33.8 | element 8 |
| 16 | 9.271 | 0.33 | air |  |
| 17 | 13.889 | 0.5 | 1.84666 / 23.9 | element 9 |
| 18 | 9.931 | 1.96 | 1.51633 / 64.1 | element 10 |
| 19 | -32.77 | d19 | air |  |
| 20 | -41.168 | 0.7 | 1.48749 / 70.2 | element 11 |
| 21 | 17.486 | d21 | air |  |
| 22 | 18.316 | 2.36 | 1.83481 / 42.7 | element 12 |
| 23 | -29.617 | 0.45 | 1.94595 / 18 | element 13 |
| 24 | -94.215 | d24 | air |  |
| 25 | infinity | 0.6 | 1.51633 / 64.1 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 0.118186 | -2.29486E-05 | 9.60724E-07 | 1.5701E-07 | 2.62605E-10 |
| 14 | 455.788 | 1.91119E-04 | 4.23256E-06 | 1.38735E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.33 | mm | 0.0173 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.53 | mm | 0.006 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 14.13 | mm | 0.0565 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 152.52 | mm | 0.61 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
