# Zoom lens, 15 elements, 9.3 to 43.7 mm, f/2.06 to 2.65

- lens: US9851582B2/example-1
- source: US9851582B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.3 to 43.7
- f_number: 2.06 to 2.65
- half_field_deg: 42.4 to 10.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 15 elements and 2 aspheric surfaces. The focal length is 9.3 to 43.7 mm
at f/2.06 to 2.65, with a half field of 42.4 to 10.4 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d13 | d14 | d25 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 9.3 | 2.06 | 42.4 | 1.15 | 39.12 | 17.44 | 4.14 | 18.29 |
| 2 | 23.36 | 2.6 | 18.8 | 21.6 | 18.68 | 4.21 | 8.89 | 26.77 |
| 3 | 43.7 | 2.65 | 10.4 | 35.22 | 5.05 | 3.09 | 2.27 | 34.51 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 87.623 | 2.7 | 1.85478 / 24.8 | element 1 |
| 2 | 50.853 | 10.7 | 1.497 / 81.5 | element 2 |
| 3 | 970.631 | 0.17 | air |  |
| 4 | 66.904 | 5.38 | 1.83481 / 42.7 | element 3 |
| 5 | 272.955 | d5 | air |  |
| 6 | 1524.393 | 1.36 | 1.83481 / 42.7 | element 4 |
| 7 | 16.865 | 6.23 | air |  |
| 8 | -175.054 | 1.01 | 1.60311 / 60.6 | element 5 |
| 9 | 50.468 | 3.57 | air |  |
| 10 | -35.069 | 1.21 | 1.48749 / 70.2 | element 6 |
| 11 | 776.374 | 1.88 | air |  |
| 12 | 57.431 | 2.06 | 1.95906 / 17.5 | element 7 |
| 13 | 1309.647 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 19.977 | 4.64 | 1.58313 / 59.4 | element 8, asphere |
| 16 | -46.389 | 4.25 | air | asphere |
| 17 | -3272.901 | 0.67 | 1.60342 / 38 | element 9 |
| 18 | 18.975 | 6.94 | air |  |
| 19 | 1328.858 | 5.13 | 1.48749 / 70.2 | element 10 |
| 20 | -22.78 | 0.17 | air |  |
| 21 | -42.36 | 0.7 | 1.58144 / 40.8 | element 11 |
| 22 | 40.245 | 1.64 | air |  |
| 23 | 37.811 | 4.79 | 1.48749 / 70.2 | element 12 |
| 24 | -18.687 | 0.78 | 1.744 / 44.8 | element 13 |
| 25 | -37.779 | d25 | air |  |
| 26 | 38.676 | 6.52 | 1.497 / 81.5 | element 14 |
| 27 | -17.346 | 1.09 | 1.51742 / 52.4 | element 15 |
| 28 | -59.717 | d28 | air |  |
| 29 | infinity | 2.78 | 1.51633 / 64.1 |  |
| 30 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | -3.30425 | 4.34285E-05 | -1.56281E-07 | 9.39308E-10 | -1.77648E-12 |
| 16 | -29.784 | -1.26495E-05 | 9.80886E-08 | -8.57213E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.3 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 21.12 | mm | 0.0845 | printed | lens table of Example 1 in text.md |
| ih_1 | image height of the chief ray, magnitude | 42.4 deg, position 1 | 7.14 | mm | 0.143 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 23.36 | mm | 0.0934 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 29.6 | mm | 0.118 | printed | lens table of Example 1 in text.md |
| ih_2 | image height of the chief ray, magnitude | 18.8 deg, position 2 | 7.93 | mm | 0.159 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 43.7 | mm | 0.175 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 37.35 | mm | 0.149 | printed | lens table of Example 1 in text.md |
| ih_3 | image height of the chief ray, magnitude | 10.4 deg, position 3 | 7.93 | mm | 0.159 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Corrected on 2026-12-30: the half field is 18.8 at position 2 and 10.4 at position 3; LensAtlas
  had 21.2 and 42.4 before, because the program halved or repeated the first angle; the patent
  prints the half angles of all three positions. Text of the patent.
