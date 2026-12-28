# Zoom lens, 18 elements, 24.7 to 67.88 mm, f/2.91

- lens: US8736971B2/example-3
- source: US8736971B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.7 to 67.88
- f_number: 2.91
- half_field_deg: 41.22 to 17.68
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 18 elements and 4 aspheric surfaces. The focal length is 24.7 to 67.88
mm at f/2.91, with a half field of 41.22 to 17.68 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d15 | d24 | d33 |
|---|---|---|---|---|---|---|---|
| 1 | 24.7 | 2.91 | 41.22 | 2.75 | 13.76 | 8.79 | 38.08 |
| 2 | 34.93 | 2.91 | 31.77 | 11.72 | 7.73 | 4.8 | 46.62 |
| 3 | 67.88 | 2.91 | 17.68 | 30.3 | 0.23 | 0.74 | 63.32 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 203.844 | 2.1 | 1.84666 / 23.9 | element 1 |
| 2 | 72.022 | 7.41 | 1.7725 / 49.6 | element 2 |
| 3 | 330.893 | 0.15 | air |  |
| 4 | 56.152 | 6.73 | 1.7725 / 49.6 | element 3 |
| 5 | 146.214 | d5 | air |  |
| 6 | 108.833 | 1.6 | 1.883 / 40.8 | element 4, asphere |
| 7 | 16.535 | 7.96 | air |  |
| 8 | -46.335 | 1.15 | 1.59522 / 67.7 | element 5 |
| 9 | 21.502 | 4.18 | 1.883 / 40.8 | element 6 |
| 10 | 66.987 | 1.43 | air |  |
| 11 | 126.217 | 3.1 | 1.5927 / 35.3 | element 7 |
| 12 | -49.936 | 1.62 | air |  |
| 13 | -23.459 | 1.15 | 1.72916 / 54.7 | element 8 |
| 14 | 432.841 | 2.76 | 1.84666 / 23.9 | element 9 |
| 15 | -57.478 | d15 | air |  |
| 16 | infinity | 1.9 | air |  |
| 17 | infinity | 0 | air | stop |
| 18 | 27.563 | 1.45 | 1.883 / 40.8 | element 10 |
| 19 | 21.272 | 11.03 | 1.497 / 81.5 | element 11 |
| 20 | -66.483 | 0.2 | air |  |
| 21 | 43.019 | 2.7 | 1.58313 / 59.4 | element 12 |
| 22 | 63.198 | 4.67 | air | asphere |
| 23 | -45.003 | 1.4 | 1.72047 / 34.7 | element 13 |
| 24 | -151.84 | d24 | air |  |
| 25 | 31.049 | 6.94 | 1.43875 / 94.9 | element 14 |
| 26 | -216.866 | 0.2 | air |  |
| 27 | 47.221 | 5.86 | 1.497 / 81.5 | element 15 |
| 28 | -71.326 | 1.9 | air |  |
| 29 | -208.068 | 2.13 | 1.85006 / 40.2 | element 16, asphere |
| 30 | 86.193 | 2.76 | air | asphere |
| 31 | -613.677 | 1.4 | 1.834 / 37.2 | element 17 |
| 32 | 57.864 | 5.29 | 1.51633 / 64.1 | element 18 |
| 33 | -61.669 | d33 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | 7.24687E-06 | -9.33789E-09 | 2.38226E-11 | -5.23831E-14 | 8.03521E-17 |
| 22 | 0 | 5.45182E-06 | 4.70739E-09 | 2.0643E-13 | 7.1617E-14 | -2.30646E-17 |
| 29 | 0 | 2.73159E-05 | -1.56554E-07 | 4.00484E-10 | -7.50876E-13 | 7.0143E-16 |
| 30 | 0 | 4.4299E-05 | -1.3391E-07 | 3.22402E-10 | -4.4014E-13 | 2.46872E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.7 | mm | 0.0988 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.08 | mm | 0.152 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.22 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 34.93 | mm | 0.14 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 31.77 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 46.62 | mm | 0.186 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 67.88 | mm | 0.272 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 17.68 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 63.32 | mm | 0.253 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, back
  focus.
- **Doubtful values** `ih_1` (calculated 20.9605), `ih_3` (calculated 22.1794): the printed height
  is that without distortion.
