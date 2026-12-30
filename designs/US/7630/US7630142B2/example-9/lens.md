# Zoom lens, 13 elements, 5.93 to 57.17 mm, f/3.29 to 5.12

- lens: US7630142B2/example-9
- source: US7630142B2
- example: Example 9, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.93 to 57.17
- f_number: 3.29 to 5.12
- half_field_deg: 33.235 to 3.635
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Bent type zoom optical system and imaging
system using the same". It has 13 elements and 6 aspheric surfaces. The focal length is 5.93 to
57.17 mm at f/3.29 to 5.12. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d10 | d14 | d19 | d22 | d24 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.93 | 3.29 | 33.235 | 0.53 | 15.11 | 8.16 | 0.71 | 4.36 | 8.85 |
| 2 | 17.72 | 3.74 | 11.315 | 10.81 | 4.51 | 1.5 | 4.07 | 4.96 | 11.58 |
| 3 | 57.17 | 5.12 | 3.635 | 18.72 | 0.49 | 1 | 8.96 | 10.54 | 1.57 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 633.665 | 1.22 | 1.84666 / 23.78 | element 1 |
| 2 | 50.904 | 2.71 | 1.48749 / 70.23 | element 2 |
| 3 | -97.884 | 0.15 | air |  |
| 4 | 20.036 | 3.27 | 1.58913 / 61.28 | element 3, asphere |
| 5 | -424.57 | d5 | air | asphere |
| 6 | -154.607 | 0.85 | 1.7432 / 49.34 | element 4 |
| 7 | 7.037 | 3.13 | air | asphere |
| 8 | -13.249 | 0.65 | 1.72916 / 54.68 | element 5 |
| 9 | -400.246 | 1.44 | 1.92286 / 20.88 | element 6 |
| 10 | -31.893 | d10 | air |  |
| 11 | infinity | 0.99 | air | stop |
| 12 | -2601.62 | 1.14 | 1.90366 / 31.31 | element 7 |
| 13 | -48.956 | 11 | air |  |
| 14 | infinity | d14 | air |  |
| 15 | 11.696 | 4.3 | 1.497 / 81.61 | element 8, asphere |
| 16 | -13.542 | 0.15 | air | asphere |
| 17 | -186.492 | 0.75 | 1.883 / 40.76 | element 9 |
| 18 | 18.191 | 1.76 | 1.6727 / 32.1 | element 10 |
| 19 | 88.947 | d19 | air |  |
| 20 | 13.139 | 3.44 | 1.497 / 81.61 | element 11 |
| 21 | -22.439 | 0.7 | 1.90366 / 31.31 | element 12 |
| 22 | 12.447 | d22 | air |  |
| 23 | 37.219 | 2.4 | 1.58913 / 61.28 | element 13 |
| 24 | -15.857 | d24 | air | asphere |
| 25 | infinity | 0.85 | 1.54771 / 62.84 |  |
| 26 | infinity | 0.5 | air |  |
| 27 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 28 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0.597 | -5.42983E-06 | 1.38492E-08 | -1.14651E-10 | -1.8423E-11 |
| 5 | 0.597 | 4.7265E-06 | 8.65089E-08 | -2.41488E-09 | -1.57422E-12 |
| 7 | 0.597 | -2.92122E-04 | 4.31976E-06 | -2.28965E-07 | 3.36891E-10 |
| 15 | 0.597 | -1.90173E-04 | 1.68973E-06 | -4.82919E-08 | -2.13859E-11 |
| 16 | 0 | 9.02659E-05 | 2.98286E-06 | -7.15741E-08 | 4.04396E-10 |
| 24 | 0 | 1.14189E-04 | -4.67268E-06 | 1.49193E-07 | -1.97043E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.93 | mm | 0.0237 | printed | lens table of Example 9 in text.md |
| f_2 | focal length | position 2 | 17.72 | mm | 0.0709 | printed | lens table of Example 9 in text.md |
| f_3 | focal length | position 3 | 57.17 | mm | 0.229 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
