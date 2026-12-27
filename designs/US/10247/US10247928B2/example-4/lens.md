# Zoom lens, 11 elements, 3.4 to 12.65 mm, f/1.83 to 3.73

- lens: US10247928B2/example-4
- source: US10247928B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 3.4 to 12.65
- f_number: 1.83 to 3.73
- half_field_deg: 47.34 to 13.98
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus including
the same". It has 11 elements and 6 aspheric surfaces. The focal length is 3.4 to 12.65 mm at f/1.83
to 3.73, with a half field of 47.34 to 13.98 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d14 | d16 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 3.4 | 1.83 | 47.345 | 23.52 | 1 | 1.3 | 2.41 |
| 2 | 8.16 | 3.02 | 21.515 | 11.8 | 2.16 | 13.03 | 1.24 |
| 3 | 19.6 | 4.29 | 9.125 | 2.45 | 7.86 | 17.42 | 0.5 |
| 4 | 5.27 | 2.38 | 32.67 | 17.55 | 1.32 | 7.7 | 1.66 |
| 5 | 12.65 | 3.73 | 13.985 | 6.58 | 4.12 | 16.53 | 1 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.593 | 1 | 1.7432 / 49.34 | element 1 |
| 2 | 8.189 | 3.45 | air |  |
| 3 | 35.515 | 1.2 | 1.7432 / 49.34 | element 2, asphere |
| 4 | 10 | 1.94 | air | asphere |
| 5 | 510.37 | 0.5 | 1.66672 / 48.32 | element 3 |
| 6 | 16.2 | 0.3 | air |  |
| 7 | 12.563 | 1.86 | 1.94595 / 17.98 | element 4 |
| 8 | 26.827 | d8 | air |  |
| 9 | infinity | 0 | air | stop |
| 10 | 12.983 | 3.41 | 1.8061 / 40.92 | element 5, asphere |
| 11 | -24.691 | 0.74 | air | asphere |
| 12 | 100.684 | 0.5 | 1.84666 / 23.78 | element 6 |
| 13 | 9.31 | 4.3 | 1.497 / 81.54 | element 7 |
| 14 | -9.557 | d14 | air |  |
| 15 | -66.968 | 0.5 | 1.51633 / 64.14 | element 8 |
| 16 | 8.092 | d16 | air |  |
| 17 | 7.519 | 1.8 | 1.881 / 40.14 | element 9 |
| 18 | 13.057 | 0.91 | air |  |
| 19 | -1774.722 | 0.5 | 1.64769 / 33.79 | element 10 |
| 20 | 7.343 | 0.87 | air |  |
| 21 | 12.136 | 2.95 | 1.53071 / 55.69 | element 11, asphere |
| 22 | -7.219 | d22 | air | asphere |
| 23 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 24 | infinity | 0.5 | air |  |
| 25 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 26 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -6.5565E-04 | 2.62352E-05 | -3.64861E-07 | 1.8248E-09 |
| 4 | 0 | -7.56762E-04 | 3.04136E-05 | -3.34738E-07 | 0 |
| 10 | 0 | -9.95882E-05 | -1.78724E-07 | 0 | 0 |
| 11 | 0 | 2.1071E-04 | 0 | 0 | 0 |
| 21 | 0 | -1.0103E-03 | 2.40837E-05 | -3.70862E-07 | 0 |
| 22 | 0 | 1.67185E-04 | 4.03221E-05 | -9.29003E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.4 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 47.345 deg, position 1 | 3.084 | mm | 0.0617 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 8.16 | mm | 0.0326 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 19.6 | mm | 0.0784 | printed | TABLE-US-00004 or the text next to it |
| f_4 | focal length | position 4 | 5.27 | mm | 0.0211 | printed | TABLE-US-00004 or the text next to it |
| f_5 | focal length | position 5 | 12.65 | mm | 0.0506 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `ih_1`
  (calculated 3.20972). The patent means something else, or the number was misread.
