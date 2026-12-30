# Zoom lens, 19 elements, 4.54 to 177.69 mm, f/1.65 to 4.94

- lens: US11391932B2/example-1
- source: US11391932B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.54 to 177.69
- f_number: 1.65 to 4.94
- half_field_deg: 35.15 to 1.03
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus having
the same". It has 19 elements and 2 aspheric surfaces. The focal length is 4.54 to 177.69 mm at
f/1.65 to 4.94, with a half field of 35.15 to 1.03 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.075 behind surface 3, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d16 | d17 | d27 | d30 | d33 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.54 | 1.65 | 35.15 | 0.65 | 47.8 | 8.81 | 2.59 | 2.8 | 5.389533 |
| 2 | 50.88 | 3.1 | 3.6 | 38.37 | 10.08 | 1.97 | 8.92 | 3.3 | 5.405807 |
| 3 | 177.69 | 4.94 | 1.03 | 46.65 | 1.8 | 1.4 | 2.59 | 10.21 | 5.38238 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 93.25 | 1.5 | 1.804 / 46.5 | element 1 |
| 2 | 40.879 | 6.15 | 1.497 / 81.5 | element 2 |
| 3 | 4200.432 | 0.15 | air |  |
| 4 | 90.429 | 1.33 | 1.6968 / 55.5 | element 3 |
| 5 | 36.312 | 5.57 | 1.497 / 81.5 | element 4 |
| 6 | 628.261 | 0.15 | air |  |
| 7 | 35.796 | 5.55 | 1.497 / 81.5 | element 5 |
| 8 | 2935.412 | d8 | air |  |
| 9 | 95.409 | 0.72 | 1.804 / 46.5 | element 6 |
| 10 | 8.413 | 3.47 | air |  |
| 11 | -183.818 | 0.52 | 1.804 / 46.5 | element 7 |
| 12 | 16.613 | 2.66 | air |  |
| 13 | -17.705 | 0.51 | 1.6968 / 55.5 | element 8 |
| 14 | 1253.653 | 0.1 | air |  |
| 15 | 29.655 | 2.83 | 1.85478 / 24.8 | element 9 |
| 16 | -28.524 | d16 | air |  |
| 17 | infinity | d17 | air | stop |
| 18 | 14.765 | 5.69 | 1.497 / 81.5 | element 10 |
| 19 | 71.159 | 3.82 | air |  |
| 20 | 13.634 | 4.5 | 1.58313 / 59.4 | element 11, asphere |
| 21 | 144.547 | 0.62 | air | asphere |
| 22 | -95.266 | 0.6 | 1.74951 / 35.3 | element 12 |
| 23 | 9.767 | 4.47 | 1.497 / 81.5 | element 13 |
| 24 | -49.499 | 0.15 | air |  |
| 25 | 18.599 | 3.4 | 1.497 / 81.5 | element 14 |
| 26 | -12.875 | 0.5 | 1.6968 / 55.5 | element 15 |
| 27 | -41.065 | d27 | air |  |
| 28 | -611.566 | 1.37 | 1.95906 / 17.5 | element 16 |
| 29 | -11.884 | 0.5 | 1.91082 / 35.3 | element 17 |
| 30 | 8.236 | d30 | air |  |
| 31 | 11.415 | 4.04 | 1.60311 / 60.6 | element 18 |
| 32 | -8.584 | 0.5 | 1.84666 / 23.8 | element 19 |
| 33 | -14.531 | d33 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 20 | -0.54971 | 8.21141E-06 | 2.35233E-07 | -5.1804E-09 | -1.59477E-11 |
| 21 | 0 | 6.67068E-05 | 3.99007E-07 | -2.09172E-08 | 1.38784E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.54 | mm | 0.0182 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 5.4 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 50.88 | mm | 0.204 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 5.4 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 177.69 | mm | 0.711 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 5.4 | mm | 0.0888 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
