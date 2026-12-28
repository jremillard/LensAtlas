# Zoom lens, 16 elements, 12.27 to 39.2 mm, f/2.88

- lens: US8988783B2/example-1
- source: US8988783B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.27 to 39.2
- f_number: 2.88
- half_field_deg: 44.08 to 15.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 16 elements and 6 aspheric surfaces. The focal length is 12.27 to 39.2 mm at
f/2.88, with a half field of 44.08 to 15.05 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d13 | d21 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 12.27 | 2.88 | 44.075 | 0.7947 | 21.1256 | 1.35 | 3.1082 |
| 2 | 21.97 | 2.88 | 26.91 | 4.0667 | 7.8959 | 7.399 | 9.9266 |
| 3 | 39.2 | 2.88 | 15.05 | 22.3141 | 1.5004 | 13.2829 | 10.5817 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 182.0248 | 2.4 | 1.84666 / 23.78 | element 1 |
| 2 | 87.8417 | 4.148 | 1.60311 / 60.64 | element 2 |
| 3 | infinity | 0.15 | air |  |
| 4 | 62.0596 | 3.883 | 1.72916 / 54.68 | element 3 |
| 5 | 226.0435 | d5 | air |  |
| 6 | 298.9904 | 1.5 | 1.8061 / 40.88 | element 4, asphere |
| 7 | 14.4879 | 7.668 | air | asphere |
| 8 | -25.2722 | 1.2 | 1.7725 / 49.6 | element 5 |
| 9 | 83.5456 | 0.15 | air |  |
| 10 | 50.7017 | 3.311 | 1.92286 / 20.88 | element 6 |
| 11 | -47.356 | 3.294 | air |  |
| 12 | -18.1882 | 1.1 | 1.48749 / 70.23 | element 7 |
| 13 | -43.8608 | d13 | air |  |
| 14 | infinity | 1.5 | air | stop |
| 15 | 18.6553 | 4.964 | 1.497 / 81.54 | element 8, asphere |
| 16 | -63.1764 | 5.244 | air | asphere |
| 17 | 21.7188 | 4.874 | 1.497 / 81.54 | element 9 |
| 18 | 32.4127 | 1.2 | 1.92286 / 20.88 | element 10 |
| 19 | 14.7886 | 1.632 | air |  |
| 20 | 15.1321 | 4.859 | 1.58313 / 59.38 | element 11, asphere |
| 21 | -44.0345 | d21 | air | asphere |
| 22 | -262.2626 | 2.05 | 1.84666 / 23.78 | element 12 |
| 23 | -33.0062 | 1 | 1.72916 / 54.68 | element 13 |
| 24 | 17.1689 | d24 | air |  |
| 25 | 30.4652 | 5.28 | 1.497 / 81.54 | element 14 |
| 26 | -36.5007 | 0.363 | air |  |
| 27 | 71.3147 | 3.718 | 1.48749 / 70.23 | element 15 |
| 28 | -130.4071 | 1.5 | 1.902 / 25.1 | element 16 |
| 29 | 228.5548 | 10.0027 | air |  |
| 30 | infinity | 4 | 1.51633 / 64.14 |  |
| 31 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | 0 | 1.5542E-05 | 0 | 0 |
| 7 | 0.3199 | -1.3902E-05 | -3.7218E-08 | 0 |
| 15 | -0.356 | -2.0358E-05 | -8.8225E-09 | -1.1013E-11 |
| 16 | 0 | -2.3426E-06 | 0 | 0 |
| 20 | -0.4174 | -2.0888E-05 | 2.0485E-08 | -3.0249E-11 |
| 21 | 3.345 | 1.9632E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.27 | mm | 0.0491 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 44.075 deg, position 1 | 10.82 | mm | 0.216 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 21.97 | mm | 0.0879 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 26.91 deg, position 2 | 10.82 | mm | 0.216 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 39.2 | mm | 0.157 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 15.05 deg, position 3 | 10.82 | mm | 0.216 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
