# Zoom lens, 16 elements, 73 to 195 mm, f/2.88

- lens: US11822064B2/example-2
- source: US11822064B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 73 to 195
- f_number: 2.88
- half_field_deg: 16.51 to 6.33
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
16 elements with spherical surfaces only. The focal length is 73 to 195 mm at f/2.88, with a half
field of 16.51 to 6.33 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d10 | d11 | d17 | d22 | d25 | d27 | d29 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 73 | 2.88 | 16.51 | 3.83 | 35.16 | 6.96 | 4.53 | 10.36 | 6.76 | 18.85 | 13.78 |
| 2 | 135 | 2.88 | 9.1 | 52.89 | 12.5 | 7.19 | 4.3 | 6.94 | 10.18 | 11.72 | 20.91 |
| 3 | 195 | 2.88 | 6.33 | 75.63 | 2 | 2 | 9.49 | 2 | 15.12 | 4.77 | 27.87 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 82.966 | 2.9 | 2.00069 / 25.5 | element 1 |
| 2 | 69.557 | 10.16 | 1.43875 / 94.7 | element 2 |
| 3 | 2233.248 | 1 | air |  |
| 4 | 153.356 | 3.58 | 1.53775 / 74.7 | element 3 |
| 5 | 389.429 | d5 | air |  |
| 6 | -322.755 | 1.5 | 1.54072 / 47.2 | element 4 |
| 7 | 61.557 | 6.16 | air |  |
| 8 | -83.812 | 1.5 | 1.56384 / 60.7 | element 5 |
| 9 | 65.479 | 3.16 | 2.00069 / 25.5 | element 6 |
| 10 | 304.05 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 65.027 | 4.8 | 1.8515 / 40.8 | element 7 |
| 13 | -138.057 | 1.77 | air |  |
| 14 | -51.477 | 1.5 | 1.74077 / 27.8 | element 8 |
| 15 | 61.753 | 0.2 | air |  |
| 16 | 51.535 | 3.48 | 1.883 / 40.8 | element 9 |
| 17 | 194.91 | d17 | air |  |
| 18 | -402.524 | 3.64 | 2.0033 / 28.3 | element 10 |
| 19 | -54.926 | 0.2 | air |  |
| 20 | 51.153 | 7.06 | 1.60311 / 60.6 | element 11 |
| 21 | -39.556 | 1.7 | 2.00069 / 25.5 | element 12 |
| 22 | 379.488 | d22 | air |  |
| 23 | 236.282 | 5.17 | 1.92286 / 20.9 | element 13 |
| 24 | -31.12 | 1.3 | 1.90525 / 35 | element 14 |
| 25 | 31.079 | d25 | air |  |
| 26 | 43.402 | 9.23 | 1.51633 / 64.1 | element 15 |
| 27 | -46.442 | d27 | air |  |
| 28 | -51.385 | 1.8 | 1.90043 / 37.4 | element 16 |
| 29 | -293.245 | d29 | air |  |
| 30 | infinity | 0.2 | 1.51633 / 64.1 |  |
| 31 | infinity | 6.02 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 73 | mm | 0.292 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 16.51 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 135 | mm | 0.54 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 9.1 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 195 | mm | 0.78 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 6.33 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_3` (calculated 22.1098): the printed height is that without distortion.
