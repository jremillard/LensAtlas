# Zoom lens, 12 elements, 18.54 to 58.79 mm, f/4.12 to 5.82

- lens: US11073684B2/data-5
- source: US11073684B2
- example: Numerical Data 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.54 to 58.79
- f_number: 4.12 to 5.82
- half_field_deg: 28.34 to 9.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 12 elements and one aspheric surface. The focal length is 18.54 to 58.79
mm at f/4.12 to 5.82, with a half field of 28.34 to 9.65 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d12 | d14 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 18.54 | 4.12 | 28.34 | 0.9 | 22.28 | 4.71 | 4.83 | 35.91 |
| 2 | 35.23 | 4.93 | 15.85 | 15.2 | 9.54 | 5.81 | 3.73 | 46.09 |
| 3 | 58.79 | 5.82 | 9.65 | 27.02 | 3.72 | 7.56 | 1.98 | 55.56 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.207 | 1.5 | 1.84666 / 23.8 | element 1 |
| 2 | 33.336 | 7.58 | 1.72 / 50.2 | element 2 |
| 3 | 268.925 | d3 | air |  |
| 4 | 42.581 | 1.1 | 1.90043 / 37.4 | element 3 |
| 5 | 11.665 | 7.84 | air |  |
| 6 | -53.113 | 0.9 | 1.59522 / 67.7 | element 4 |
| 7 | 25.16 | 0.3 | air |  |
| 8 | 20.13 | 3.28 | 1.85478 / 24.8 | element 5 |
| 9 | 106.753 | d9 | air |  |
| 10 | infinity | 2.2 | air | stop |
| 11 | 725.432 | 1.38 | 1.64 / 60.1 | element 6 |
| 12 | -44.098 | d12 | air |  |
| 13 | -41.409 | 0.8 | 1.804 / 46.6 | element 7 |
| 14 | -485.697 | d14 | air |  |
| 15 | 16.936 | 2.38 | 1.755 / 52.3 | element 8 |
| 16 | 50.548 | 0.2 | air |  |
| 17 | 18.924 | 0.8 | 1.8919 / 37.1 | element 9 |
| 18 | 12.345 | 3.31 | 1.6516 / 58.5 | element 10 |
| 19 | 87.608 | 1.25 | air |  |
| 20 | 123.604 | 0.75 | 1.8515 / 40.8 | element 11 |
| 21 | 9.666 | 4.16 | 1.58313 / 59.4 | element 12 |
| 22 | -103.215 | d22 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 22 | -720.897 | -1.51321E-05 | 2.4279E-06 | -4.96675E-08 | 6.94423E-10 | -3.88085E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.54 | mm | 0.0742 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 35.91 | mm | 0.144 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 28.34 deg, position 1 | 10 | mm | 0.2 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 35.23 | mm | 0.141 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 46.09 | mm | 0.184 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 15.85 deg, position 2 | 10 | mm | 0.2 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 58.79 | mm | 0.235 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 55.56 | mm | 0.222 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 9.65 deg, position 3 | 10 | mm | 0.2 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 9.61966): the printed height is that without distortion.
