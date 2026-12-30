# Zoom lens, 13 elements, 4.015 to 45.782 mm, f/1.84 to 2.83

- lens: US8730587B2/example-2
- source: US8730587B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.015 to 45.782
- f_number: 1.84 to 2.83
- half_field_deg: 38.4 to 3.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens and image pickup apparatus using the
same". It has 13 elements and 6 aspheric surfaces. The focal length is 4.015 to 45.782 mm at f/1.84
to 2.83, with a half field of 38.4 to 3.6 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d12 | d17 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 4.01483 | 1.8351 | 38.4 | 0.7 | 31.027 | 18.78297 | 2.23403 |
| 2 | 13.5398 | 2.3179 | 12.2 | 19.77901 | 11.94178 | 12.69713 | 8.29987 |
| 3 | 45.7819 | 2.8306 | 3.6 | 29.92741 | 1.79959 | 6.30809 | 14.70891 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.1556 | 1.2 | 1.84666 / 23.78 | element 1 |
| 2 | 37.0904 | 8.4716 | 1.497 / 81.55 | element 2 |
| 3 | -1162.2792 | 0.15 | air |  |
| 4 | 34.0187 | 5.0784 | 1.72916 / 54.68 | element 3 |
| 5 | 101.4155 | d5 | air |  |
| 6 | 297.4979 | 1.1 | 1.72916 / 54.68 | element 4 |
| 7 | 7.7542 | 3.4141 | air |  |
| 8 | 37.4496 | 1.1 | 1.53368 / 55.9 | element 5, asphere |
| 9 | 18.3906 | 2.1481 | air | asphere |
| 10 | -13.3282 | 1 | 1.59282 / 68.62 | element 6 |
| 11 | 39.537 | 2.2 | 1.94594 / 17.98 | element 7 |
| 12 | -52.4756 | d12 | air |  |
| 13 | infinity | 0.7 | air | stop |
| 14 | 13.7419 | 3.2 | 1.53368 / 55.9 | element 8, asphere |
| 15 | -16.6667 | 0.2 | air | asphere |
| 16 | 646.8277 | 0.7 | 1.84666 / 23.78 | element 9 |
| 17 | 21.5938 | d17 | air |  |
| 18 | 21.0176 | 3.4 | 1.762 / 40.1 | element 10 |
| 19 | -32.7582 | 0.15 | air |  |
| 20 | 15.6826 | 3.9 | 1.56883 / 56.36 | element 11 |
| 21 | -15.6029 | 0.7 | 1.80518 / 25.43 | element 12 |
| 22 | 15.0481 | d22 | air |  |
| 23 | 593.473 | 2 | 1.53368 / 55.9 | element 13, asphere |
| 24 | -15.3902 | 2.2 | air | asphere |
| 25 | infinity | 1 | 1.51633 / 64.14 |  |
| 26 | infinity | 0.3 | air |  |
| 27 | infinity | 0.7 | 1.51633 / 64.14 |  |
| 28 | infinity | 0.5213 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | -4.2882E-04 | 7.7927E-06 | -1.3054E-08 |
| 9 | 0 | -6.0362E-04 | 8.9092E-06 | -3.8039E-08 |
| 14 | 0 | -9.1865E-05 | 1.0809E-07 | 0 |
| 15 | 0 | 8.8658E-05 | 0 | 0 |
| 23 | 0 | -4.9854E-04 | 0 | 0 |
| 24 | 0 | -2.6516E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.01483 | mm | 0.0161 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.52132 | mm | 0.006 | printed | lens table of Example 2 in text.md |
| ih_1 | image height of the chief ray, magnitude | 38.4 deg, position 1 | 3 | mm | 0.06 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 13.5398 | mm | 0.0542 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.52132 | mm | 0.00677 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 45.7819 | mm | 0.183 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.52132 | mm | 0.0229 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
