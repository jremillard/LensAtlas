# Zoom lens, 13 elements, 4.03 to 46.18 mm, f/1.83 to 2.82

- lens: US8941926B2/example-3
- source: US8941926B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.03 to 46.18
- f_number: 1.83 to 2.82
- half_field_deg: 38.13 to 3.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens, image pickup apparatus using the
same, image transmission apparatus, and image transmission system". It has 13 elements and 6
aspheric surfaces. The focal length is 4.03 to 46.18 mm at f/1.83 to 2.82, with a half field of
38.13 to 3.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 13 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d9 | d12 | d17 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.03 | 1.83 | 38.13 | 0.9 | 4.6 | 28.91 | 16.78 | 2.71 |
| 2 | 9.57 | 2.02 | 17.17 | 15.85 | 2.1 | 16.46 | 12.23 | 6.55 |
| 3 | 46.18 | 2.82 | 3.6 | 30.71 | 2.1 | 1.6 | 4.66 | 14.13 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.743 | 2 | 1.84666 / 23.78 | element 1 |
| 2 | 34.334 | 9.7 | 1.48749 / 70.23 | element 2 |
| 3 | 533.369 | 0.15 | air |  |
| 4 | 33.217 | 5.4 | 1.72916 / 54.68 | element 3 |
| 5 | 99.739 | d5 | air |  |
| 6 | 401.89 | 1.1 | 1.72916 / 54.68 | element 4 |
| 7 | 7.293 | 4.09 | air |  |
| 8 | 53.008 | 1.1 | 1.53368 / 55.87 | element 5, asphere |
| 9 | 19.388 | d9 | air | asphere |
| 10 | -14.499 | 0.85 | 1.618 / 63.4 | element 6 |
| 11 | 152.297 | 2.2 | 1.94595 / 17.98 | element 7 |
| 12 | -30.595 | d12 | air |  |
| 13 | infinity | 0.7 | air | stop |
| 14 | 13.041 | 3.2 | 1.53368 / 55.87 | element 8, asphere |
| 15 | -19.65 | 0.15 | air | asphere |
| 16 | 66.026 | 0.7 | 1.84666 / 23.78 | element 9 |
| 17 | 17.209 | d17 | air |  |
| 18 | 20.723 | 3.4 | 1.713 / 53.87 | element 10 |
| 19 | -33.024 | 0.15 | air |  |
| 20 | 16.17 | 3.8 | 1.59551 / 39.24 | element 11 |
| 21 | -16.17 | 0.7 | 1.80518 / 25.42 | element 12 |
| 22 | 15.688 | d22 | air |  |
| 23 | -79.198 | 1.6 | 1.53368 / 55.87 | element 13, asphere |
| 24 | -13.604 | 2.7 | air | asphere |
| 25 | infinity | 1 | 1.51633 / 64.14 |  |
| 26 | infinity | 0.3 | air |  |
| 27 | infinity | 0.7 | 1.51633 / 64.14 |  |
| 28 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | -5.00871E-04 | 7.43E-06 | -2.3E-08 | -1.89E-10 |
| 9 | 0 | -7.17111E-04 | 8E-06 | -4.25E-08 | -7.75E-10 |
| 14 | 0 | -9.54E-05 | 2.47E-08 | 0 | 0 |
| 15 | 0 | 6.96E-05 | 0 | 0 | 0 |
| 23 | 0 | -5.35346E-04 | 1.5E-05 | 1.1E-07 | 0 |
| 24 | 0 | -2.76E-05 | 1.04E-05 | 3.34E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.03 | mm | 0.0161 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 9.57 | mm | 0.0383 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 46.18 | mm | 0.185 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.5 | mm | 0.03 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.5 | mm | 0.043 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.5 | mm | 0.11 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The positions were added in the second check: the printed focal length follows from the spaces at
  each of them.
