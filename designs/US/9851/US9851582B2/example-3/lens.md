# Zoom lens, 12 elements, 10.82 to 50.14 mm, f/2.06 to 2.73

- lens: US9851582B2/example-3
- source: US9851582B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.82 to 50.14
- f_number: 2.06 to 2.73
- half_field_deg: 36.9 to 9.16
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 12 elements and 2 aspheric surfaces. The focal length is 10.82 to 50.14
mm at f/2.06 to 2.73, with a half field of 36.9 to 9.16 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d13 | d14 | d22 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 10.82 | 2.06 | 36.9 | 0.97 | 19.99 | 13.42 | 5.73 | 11.24 |
| 2 | 27.08 | 2.65 | 16.8 | 11.85 | 9.1 | 4.44 | 7.98 | 17.97 |
| 3 | 50.14 | 2.73 | 9.16 | 19.11 | 1.85 | 3.11 | 5.88 | 21.4 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.772 | 1.79 | 1.85478 / 24.8 | element 1 |
| 2 | 30.857 | 7.43 | 1.497 / 81.5 | element 2 |
| 3 | 226.066 | 0.17 | air |  |
| 4 | 32.737 | 5.61 | 1.804 / 46.6 | element 3 |
| 5 | 150.152 | d5 | air |  |
| 6 | 299.071 | 1.02 | 1.83481 / 42.7 | element 4 |
| 7 | 12.332 | 4.56 | air |  |
| 8 | -1004.015 | 0.76 | 1.6779 / 50.7 | element 5 |
| 9 | 32.378 | 3.03 | air |  |
| 10 | -23.635 | 1.81 | 1.48749 / 70.2 | element 6 |
| 11 | 485.846 | 0.17 | air |  |
| 12 | 39.503 | 2.03 | 1.95906 / 17.5 | element 7 |
| 13 | 1587.304 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 16.911 | 5.5 | 1.61272 / 58.7 | element 8, asphere |
| 16 | -55.232 | 5.53 | air | asphere |
| 17 | 37.723 | 0.6 | 1.80809 / 22.8 | element 9 |
| 18 | 14.941 | 8.71 | air |  |
| 19 | 24.258 | 4.63 | 1.49782 / 67 | element 10 |
| 20 | -21.73 | 0.93 | air |  |
| 21 | -18.52 | 0.73 | 1.78472 / 25.7 | element 11 |
| 22 | -31.451 | d22 | air |  |
| 23 | 45.599 | 2.27 | 1.497 / 81.5 | element 12 |
| 24 | -219.269 | d24 | air |  |
| 25 | infinity | 2.78 | 1.51633 / 64.1 |  |
| 26 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | -2.96251 | 5.61609E-05 | -1.4837E-07 | 1.11808E-09 | -1.64773E-14 |
| 16 | -39.8851 | -7.23135E-06 | 1.29213E-07 | 2.28035E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.82 | mm | 0.0433 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 14.07 | mm | 0.0563 | printed | lens table of Example 3 in text.md |
| ih_1 | image height of the chief ray, magnitude | 36.9 deg, position 1 | 7.14 | mm | 0.143 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 27.08 | mm | 0.108 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 20.8 | mm | 0.0832 | printed | lens table of Example 3 in text.md |
| ih_2 | image height of the chief ray, magnitude | 16.8 deg, position 2 | 7.93 | mm | 0.159 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 50.14 | mm | 0.201 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 24.23 | mm | 0.0969 | printed | lens table of Example 3 in text.md |
| ih_3 | image height of the chief ray, magnitude | 9.16 deg, position 3 | 7.93 | mm | 0.159 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Corrected on 2026-12-30: the half field is 16.8 at position 2 and 9.16 at position 3; LensAtlas
  had 18.45 and 36.9 before, because the program halved or repeated the first angle; the patent
  prints the half angles of all three positions. Text of the patent.
