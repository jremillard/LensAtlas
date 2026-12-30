# Zoom lens, 19 elements, 4.51 to 176.16 mm, f/1.65 to 4.94

- lens: US11391932B2/example-2
- source: US11391932B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.51 to 176.16
- f_number: 1.65 to 4.94
- half_field_deg: 35.38 to 1.04
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus having
the same". It has 19 elements and 2 aspheric surfaces. The focal length is 4.51 to 176.16 mm at
f/1.65 to 4.94, with a half field of 35.38 to 1.04 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d16 | d27 | d30 | d33 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.51 | 1.65 | 35.38 | 0.7 | 53.58 | 2.58 | 3.61 | 5.406692 |
| 2 | 53.49 | 3.1 | 3.42 | 38.42 | 8.55 | 10.82 | 2.68 | 5.417261 |
| 3 | 176.16 | 4.94 | 1.04 | 46.7 | 1.8 | 2.33 | 9.64 | 5.364047 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 83.647 | 1.38 | 1.804 / 46.5 | element 1 |
| 2 | 42.555 | 6.23 | 1.497 / 81.5 | element 2 |
| 3 | -1070.31 | 0.15 | air |  |
| 4 | 115.528 | 1.22 | 1.6968 / 55.5 | element 3 |
| 5 | 34.752 | 5.74 | 1.497 / 81.5 | element 4 |
| 6 | 1129.387 | 0.15 | air |  |
| 7 | 34.713 | 5.82 | 1.497 / 81.5 | element 5 |
| 8 | 566.508 | d8 | air |  |
| 9 | 113.683 | 0.72 | 1.83481 / 42.7 | element 6 |
| 10 | 7.887 | 4.02 | air |  |
| 11 | -36.303 | 0.52 | 1.7725 / 49.6 | element 7 |
| 12 | 28.652 | 1.95 | air |  |
| 13 | -18.97 | 0.51 | 1.6968 / 55.5 | element 8 |
| 14 | 79.912 | 0.1 | air |  |
| 15 | 28.826 | 4.79 | 1.85478 / 24.8 | element 9 |
| 16 | -25.913 | d16 | air |  |
| 17 | 14.579 | 5.38 | 1.497 / 81.5 | element 10 |
| 18 | 129.112 | 1.8 | air |  |
| 19 | infinity | 1.4 | air | stop |
| 20 | 14.799 | 3.62 | 1.58913 / 61.1 | element 11, asphere |
| 21 | 54.168 | 0.7 | air | asphere |
| 22 | 1535.991 | 0.6 | 1.74951 / 35.3 | element 12 |
| 23 | 9.712 | 5.28 | 1.497 / 81.5 | element 13 |
| 24 | -57.935 | 0.15 | air |  |
| 25 | 23.823 | 3.43 | 1.497 / 81.5 | element 14 |
| 26 | -12.979 | 0.5 | 1.713 / 53.9 | element 15 |
| 27 | -33.534 | d27 | air |  |
| 28 | -157.96 | 2 | 1.95906 / 17.5 | element 16 |
| 29 | -10.076 | 0.5 | 1.91082 / 35.3 | element 17 |
| 30 | 9.874 | d30 | air |  |
| 31 | 11.812 | 4.37 | 1.60311 / 60.6 | element 18 |
| 32 | -7.354 | 0.5 | 1.84666 / 23.8 | element 19 |
| 33 | -13.671 | d33 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 20 | -0.0837374 | -1.43773E-05 | 1.23413E-07 | -5.97861E-09 | -3.48654E-12 |
| 21 | 0 | 5.66176E-05 | 7.26902E-07 | -2.23059E-08 | 1.62997E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.51 | mm | 0.018 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 5.4 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 53.49 | mm | 0.214 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 5.4 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 176.16 | mm | 0.705 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 5.4 | mm | 0.0881 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
