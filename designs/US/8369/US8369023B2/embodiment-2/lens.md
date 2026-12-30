# Zoom lens, 10 elements, 4.380 to 41.172 mm, f/3.259 to 5.938

- lens: US8369023B2/embodiment-2
- source: US8369023B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.380 to 41.172
- f_number: 3.259 to 5.938
- half_field_deg: 41.682 to 5.411
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Samsung Electronics Co., Ltd. from the patent "Lens system and image capturing device
having the same". It has 10 elements and 6 aspheric surfaces. The focal length is 4.380 to 41.172 mm
at f/3.259 to 5.938, with a half field of 41.682 to 5.411 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 4.380 | 3.259 | 41.682 | 0.594 | 13.705 | 4.268 | 3.178 |
| 2 | 13.140 | 4.879 | 16.531 | 8.552 | 5.685 | 10.526 | 3.000 |
| 3 | 41.172 | 5.938 | 5.411 | 18.765 | 1.050 | 14.662 | 2.100 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.422 | 0.9 | 1.931046 / 21.9041 | element 1 |
| 2 | 17.154 | 2.73 | 1.497601 / 81.4466 | element 2 |
| 3 | 56.05 | 0.1 | air |  |
| 4 | 26.563 | 1.89 | 1.821618 / 45.1887 | element 3 |
| 5 | 91 | d5 | air |  |
| 6 | 94.751 | 0.6 | 1.873083 / 40.8521 | element 4 |
| 7 | 6.046 | 2.69 | air |  |
| 8 | -76.812 | 0.61 | 1.79876 / 47.2795 | element 5, asphere |
| 9 | 8.596 | 0.27 | air | asphere |
| 10 | 9.764 | 1.66 | 1.92286 / 20.8804 | element 6 |
| 11 | 95.084 | d11 | air |  |
| 12 | infinity | 0.3 | air |  |
| 13 | 4.644 | 1.54 | 1.579702 / 60.2527 | element 7, asphere, stop |
| 14 | -14.698 | 0.1 | air | asphere |
| 15 | 5.63 | 1.14 | 1.651626 / 58.4018 | element 8 |
| 16 | 8.875 | 0.45 | 1.856598 / 24.7347 | element 9 |
| 17 | 3.205 | d17 | air |  |
| 18 | 49.377 | 1.71 | 1.49706 / 81.5914 | element 10, asphere |
| 19 | -11.633 | d19 | air | asphere |
| 20 | infinity | 0.3 | 1.516798 / 64.1983 |  |
| 21 | infinity | 0.3 | air |  |
| 22 | infinity | 0.5 | 1.516798 / 64.1983 |  |
| 23 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -50 | -2.060463E-03 | 1.216407E-04 | -2.701659E-06 | 1.605631E-08 |
| 9 | -6.61109 | -9.372677E-04 | 1.074454E-04 | -2.192468E-06 | 0 |
| 13 | -0.92312 | 2.542013E-04 | -1.709538E-05 | 1.210068E-05 | -2.86037E-07 |
| 14 | -9.33196 | 5.287963E-04 | -1.292466E-05 | 1.078911E-05 | 0 |
| 18 | -2.26545 | 4.565649E-05 | 0 | 0 | 0 |
| 19 | -10.8915 | -3.893052E-04 | -4.814758E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.380 | mm | 0.0175 | printed | embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.4 | mm | 0.0447 | printed | embodiment 2 in text.md |
| f_2 | focal length | position 2 | 13.140 | mm | 0.0526 | printed | embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.4 | mm | 0.0877 | printed | embodiment 2 in text.md |
| f_3 | focal length | position 3 | 41.172 | mm | 0.165 | printed | embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.4 | mm | 0.156 | printed | embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent names a second state, "single focus", in which other lenses stand in place of surfaces
  13 to 16. It is not in this file.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
