# Zoom lens, 13 elements, 10.82 to 48.96 mm, f/2.06 to 2.62

- lens: US9851582B2/example-2
- source: US9851582B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.82 to 48.96
- f_number: 2.06 to 2.62
- half_field_deg: 36.9 to 9.34
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 13 elements and 2 aspheric surfaces. The focal length is 10.82 to 48.96
mm at f/2.06 to 2.62, with a half field of 36.9 to 9.34 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d14 | d23 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 10.82 | 2.06 | 36.9 | 0.98 | 19.47 | 12.48 | 7.6 | 13 |
| 2 | 26.92 | 2.6 | 16.8 | 11.67 | 8.78 | 3.56 | 7.27 | 22.24 |
| 3 | 48.96 | 2.62 | 9.34 | 18.8 | 1.65 | 3.11 | 4.75 | 25.21 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.427 | 1.75 | 1.85478 / 24.8 | element 1 |
| 2 | 31.43 | 7.31 | 1.497 / 81.5 | element 2 |
| 3 | 411.755 | 0.17 | air |  |
| 4 | 32.292 | 5.38 | 1.804 / 46.6 | element 3 |
| 5 | 149.281 | d5 | air |  |
| 6 | 413.905 | 0.98 | 1.83481 / 42.7 | element 4 |
| 7 | 11.808 | 4.38 | air |  |
| 8 | 1535.89 | 0.73 | 1.63854 / 55.4 | element 5 |
| 9 | 30.494 | 3.01 | air |  |
| 10 | -22.344 | 0.7 | 1.48749 / 70.2 | element 6 |
| 11 | 288.871 | 0.17 | air |  |
| 12 | 34.927 | 1.76 | 1.95906 / 17.5 | element 7 |
| 13 | 518.903 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 16.479 | 5.62 | 1.62229 / 53.3 | element 8, asphere |
| 16 | -50.071 | 4.07 | air | asphere |
| 17 | 83.026 | 0.6 | 1.72825 / 28.5 | element 9 |
| 18 | 14.396 | 0.72 | air |  |
| 19 | 18.635 | 2.24 | 1.49782 / 67 | element 10 |
| 20 | 21.104 | 5.69 | air |  |
| 21 | 28.087 | 5.48 | 1.48749 / 70.2 | element 11 |
| 22 | -14.695 | 0.76 | 1.74 / 28.3 | element 12 |
| 23 | -28.69 | d23 | air |  |
| 24 | 40.5 | 3.29 | 1.497 / 81.5 | element 13 |
| 25 | -83.504 | d25 | air |  |
| 26 | infinity | 2.78 | 1.51633 / 64.1 |  |
| 27 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | -2.6923 | 5.45306E-05 | -1.48901E-07 | 1.17373E-09 | -6.90052E-13 |
| 16 | -33.2947 | -9.75944E-06 | 1.17407E-07 | 2.14739E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.82 | mm | 0.0433 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 15.83 | mm | 0.0633 | printed | lens table of Example 2 in text.md |
| ih_1 | image height of the chief ray, magnitude | 36.9 deg, position 1 | 7.14 | mm | 0.143 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 26.92 | mm | 0.108 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 25.07 | mm | 0.1 | printed | lens table of Example 2 in text.md |
| ih_2 | image height of the chief ray, magnitude | 16.8 deg, position 2 | 7.93 | mm | 0.159 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 48.96 | mm | 0.196 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 28.04 | mm | 0.112 | printed | lens table of Example 2 in text.md |
| ih_3 | image height of the chief ray, magnitude | 9.34 deg, position 3 | 7.93 | mm | 0.159 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Corrected on 2026-12-30: the half field is 16.8 at position 2 and 9.34 at position 3; LensAtlas
  had 18.45 and 36.9 before, because the program halved or repeated the first angle; the patent
  prints the half angles of all three positions. Text of the patent.
