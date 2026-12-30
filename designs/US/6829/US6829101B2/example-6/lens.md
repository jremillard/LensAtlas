# Zoom lens, 11 elements, 6.39763 to 62.6973 mm, f/2.8312 to 3.6378

- lens: US6829101B2/example-6
- source: US6829101B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.39763 to 62.6973
- f_number: 2.8312 to 3.6378
- half_field_deg: 30.3 to 3.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens, and image pickup apparatus". It has
11 elements and 3 aspheric surfaces. The focal length is 6.39763 to 62.6973 mm at f/2.8312 to
3.6378, with a half field of 30.3 to 3.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d11 | d12 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.39763 | 2.8312 | 30.3 | 1 | 23.39674 | 5.09105 | 3.97902 | 4.89005 |
| 2 | 19.89997 | 3.5055 | 10.3 | 13.0492 | 11.34755 | 0.97942 | 5.27649 | 7.70421 |
| 3 | 62.6973 | 3.6378 | 3.3 | 22.1968 | 2.2 | 0.8 | 10.9229 | 2.23718 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.4625 | 1.8 | 1.84666 / 23.78 | element 1 |
| 2 | 30.6454 | 0.16 | air |  |
| 3 | 31.5579 | 6.15 | 1.497 / 81.54 | element 2 |
| 4 | -396.8751 | 0.15 | air |  |
| 5 | 26.0058 | 4.25 | 1.618 / 63.33 | element 3 |
| 6 | 97.7731 | d6 | air |  |
| 7 | 110.1228 | 1.1 | 1.883 / 40.76 | element 4 |
| 8 | 8.437 | 4.2 | air |  |
| 9 | -22.0281 | 0.85 | 1.51742 / 52.43 | element 5 |
| 10 | 10.618 | 3.55 | 1.84666 / 23.78 | element 6 |
| 11 | 63.2347 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 7.5612 | 3.5 | 1.58313 / 59.38 | element 7, asphere |
| 14 | -10.2086 | 0.8 | 1.72916 / 54.68 | element 8 |
| 15 | -21.8741 | 0.2 | air |  |
| 16 | 12.4993 | 2.2 | 1.497 / 81.54 | element 9 |
| 17 | 43.6982 | 0.8 | 1.71736 / 29.52 | element 10 |
| 18 | 5.073 | d18 | air |  |
| 19 | 10.3805 | 2.9 | 1.497 / 81.54 | element 11, asphere |
| 20 | -34.5689 | d20 | air | asphere |
| 21 | infinity | 1.2 | 1.51633 / 64.14 |  |
| 22 | infinity | 1.1 | 1.54771 / 62.84 |  |
| 23 | infinity | 0.8 | air |  |
| 24 | infinity | 0.75 | 1.51633 / 64.14 |  |
| 25 | infinity | 1.2001 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | -0.9699 | 1.5746E-05 | -6.719E-08 | 1.753E-09 | 0 |
| 19 | 0.4544 | -1.7737E-04 | -1.4118E-05 | 1.0786E-06 | -2.882E-08 |
| 20 | 29.7571 | -9.0947E-05 | -1.5903E-05 | 1.2881E-06 | -2.9941E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.39763 | mm | 0.0256 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 19.89997 | mm | 0.0796 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 62.6973 | mm | 0.251 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
