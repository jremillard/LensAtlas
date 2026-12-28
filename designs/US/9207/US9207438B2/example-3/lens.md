# Zoom lens, 16 elements, 28.9 to 193.28 mm, f/3.6 to 5.88

- lens: US9207438B2/example-3
- source: US9207438B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.9 to 193.28
- f_number: 3.6 to 5.88
- half_field_deg: 36.82 to 6.39
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pick-up apparatus having
the same". It has 16 elements and 4 aspheric surfaces. The focal length is 28.9 to 193.28 mm at
f/3.6 to 5.88, with a half field of 36.82 to 6.39 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d12 | d14 | d23 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 28.9 | 3.6 | 36.82 | 1.06 | 2.86 | 26.98 | 8.26 | 38 |
| 2 | 76.87 | 5.27 | 15.72 | 23.02 | 4.53 | 12.08 | 2.6 | 66.95 |
| 3 | 193.28 | 5.88 | 6.39 | 48.69 | 11.19 | 2.52 | 1.81 | 76.98 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 114.376 | 2 | 1.84666 / 23.9 | element 1 |
| 2 | 67.281 | 8.87 | 1.497 / 81.5 | element 2 |
| 3 | -9905.006 | 0.16 | air |  |
| 4 | 61.737 | 6.85 | 1.603 / 65.4 | element 3 |
| 5 | 282.71 | d5 | air |  |
| 6 | 1062.76 | 0.08 | 1.5164 / 52.2 | element 4, asphere |
| 7 | 1138.379 | 1.6 | 1.816 / 46.6 | element 5 |
| 8 | 18.89 | 6.86 | air |  |
| 9 | -61.304 | 1.3 | 1.816 / 46.6 | element 6 |
| 10 | 116.595 | 0.16 | air |  |
| 11 | 38.764 | 5.62 | 1.84666 / 23.9 | element 7 |
| 12 | -48.808 | d12 | air |  |
| 13 | -32.757 | 1 | 1.804 / 46.6 | element 8, asphere |
| 14 | 342.032 | d14 | air |  |
| 15 | infinity | 0.4 | air | stop |
| 16 | 62.34 | 2.84 | 1.6968 / 55.5 | element 9 |
| 17 | -59.066 | 0.16 | air |  |
| 18 | 26.585 | 4.72 | 1.497 / 81.5 | element 10 |
| 19 | -33.996 | 0.9 | 1.84666 / 23.9 | element 11 |
| 20 | -8042.681 | 3.35 | air |  |
| 21 | -116.75 | 0.9 | 1.8061 / 40.9 | element 12, asphere |
| 22 | 23.589 | 2.31 | 1.84666 / 23.9 | element 13 |
| 23 | 70.619 | d23 | air |  |
| 24 | 86.149 | 4.4 | 1.58313 / 59.4 | element 14, asphere |
| 25 | -27.204 | 8.29 | air |  |
| 26 | -3162.335 | 1.1 | 1.883 / 40.8 | element 15 |
| 27 | 35.096 | 1.28 | air |  |
| 28 | 51.894 | 2.29 | 1.603 / 65.4 | element 16 |
| 29 | 360.7 | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.32728E-06 | 3.19088E-09 | -1.82287E-11 | 2.42134E-14 |
| 13 | 0 | 2.54686E-06 | -1.85676E-10 | -4.01493E-11 | 4.1517E-13 |
| 21 | 0 | 4.17108E-06 | -3.87287E-08 | 4.75576E-10 | -2.00405E-12 |
| 24 | 0 | -2.4589E-05 | 5.88756E-08 | -6.1008E-10 | 2.33946E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.9 | mm | 0.116 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38 | mm | 0.152 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.82 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 76.87 | mm | 0.307 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 66.95 | mm | 0.268 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 15.72 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 193.28 | mm | 0.773 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 76.98 | mm | 0.308 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 6.39 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 20.3075), `ih_2` (calculated 22.41), `ih_3` (calculated
  22.7187): the printed height is that without distortion.
