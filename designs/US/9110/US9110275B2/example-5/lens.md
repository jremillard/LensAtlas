# Zoom lens, 13 elements, 4.41 to 137.37 mm, f/3.5 to 5.98

- lens: US9110275B2/example-5
- source: US9110275B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.41 to 137.37
- f_number: 3.5 to 5.98
- half_field_deg: 37.06 to 1.62
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image-pickup apparatus". It has
13 elements and 2 aspheric surfaces. The focal length is 4.41 to 137.37 mm at f/3.5 to 5.98, with a
half field of 37.06 to 1.62 degrees. The table gives 3 positions.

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
| 1 | 4.41 | 3.5 | 37.06 | 0.78 | 31.67 | 8.9 | 2.48 | 6.16 | 7.58 | 0.494952 |
| 2 | 13.88 | 5.1 | 15.6 | 14.6 | 13.43 | 1 | 9.3 | 7.3 | 9.61 | 0.490907 |
| 3 | 137.37 | 5.98 | 1.62 | 57.95 | 0.92 | 0.51 | 11.75 | 11.6 | 6.16 | 0.4559 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 101.746 | 1.3 | 1.8061 / 33.3 | element 1 |
| 2 | 44.631 | 4.67 | 1.497 / 81.5 | element 2 |
| 3 | -548.753 | 0.18 | air |  |
| 4 | 44.214 | 3.53 | 1.60311 / 60.6 | element 3 |
| 5 | 224.141 | d5 | air |  |
| 6 | 129.574 | 0.7 | 1.83481 / 42.7 | element 4 |
| 7 | 8.389 | 4.81 | air |  |
| 8 | -31.707 | 0.55 | 1.7725 / 49.6 | element 5 |
| 9 | 25.971 | 0.2 | air |  |
| 10 | 16.564 | 2.07 | 1.92286 / 18.9 | element 6 |
| 11 | 81.904 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 9.527 | 3.15 | 1.55332 / 71.7 | element 7, asphere |
| 14 | -97.262 | 2.37 | air | asphere |
| 15 | 25.154 | 0.55 | 1.64769 / 33.8 | element 8 |
| 16 | 9.108 | 0.29 | air |  |
| 17 | 12.859 | 0.5 | 1.84666 / 23.9 | element 9 |
| 18 | 9.599 | 1.91 | 1.51633 / 64.1 | element 10 |
| 19 | -32.721 | d19 | air |  |
| 20 | -43.951 | 0.7 | 1.48749 / 70.2 | element 11 |
| 21 | 13.977 | d21 | air |  |
| 22 | 16.862 | 2.64 | 1.83481 / 42.7 | element 12 |
| 23 | -24.481 | 0.45 | 1.94595 / 18 | element 13 |
| 24 | -77.267 | d24 | air |  |
| 25 | infinity | 0.6 | 1.51633 / 64.1 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 0.0366103 | -1.78814E-05 | 3.37557E-06 | 1.32227E-08 | 2.62605E-10 |
| 14 | 47.9111 | 1.76302E-04 | 5.9289E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.41 | mm | 0.0176 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.49 | mm | 0.006 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 13.88 | mm | 0.0555 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 137.37 | mm | 0.549 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
