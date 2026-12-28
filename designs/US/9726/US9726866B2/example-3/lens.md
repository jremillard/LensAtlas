# Zoom lens, 13 elements, 3.94 to 87.68 mm, f/1.85 to 2.88

- lens: US9726866B2/example-3
- source: US9726866B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.94 to 87.68
- f_number: 1.85 to 2.88
- half_field_deg: 34.97 to 1.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup device including
the same". It has 13 elements and 2 aspheric surfaces. The focal length is 3.94 to 87.68 mm at
f/1.85 to 2.88, with a half field of 34.97 to 1.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d15 | d16 | d22 | d25 | d27 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 3.94 | 1.85 | 34.97 | 0.66 | 34.24 | 4.56 | 10.48 | 6.64 | 0.997062 |
| 2 | 38.76 | 2.68 | 4.06 | 28.95 | 5.95 | 3.17 | 4.62 | 13.9 | 0.998387 |
| 3 | 87.68 | 2.88 | 1.8 | 33.27 | 1.64 | 3.11 | 10.25 | 8.33 | 0.97203 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 80.533 | 1.63 | 1.8061 / 33.3 | element 1 |
| 2 | 35.312 | 6.55 | 1.437 / 95.1 | element 2 |
| 3 | -731.128 | 0.16 | air |  |
| 4 | 66.197 | 2.31 | 1.497 / 81.5 | element 3 |
| 5 | 239.131 | 0.17 | air |  |
| 6 | 31.288 | 4.12 | 1.59522 / 67.7 | element 4 |
| 7 | 188.277 | d7 | air |  |
| 8 | 117.072 | 0.62 | 1.883 / 40.8 | element 5 |
| 9 | 7.241 | 3.2 | air |  |
| 10 | -348.351 | 0.6 | 2.00069 / 25.5 | element 6 |
| 11 | 78.155 | 1.12 | air |  |
| 12 | -18.328 | 0.6 | 1.91082 / 35.3 | element 7 |
| 13 | 35.258 | 0.17 | air |  |
| 14 | 22.32 | 1.92 | 2.10205 / 16.8 | element 8 |
| 15 | -63.226 | d15 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 9.731 | 3.37 | 1.58313 / 59.4 | element 9, asphere |
| 18 | -72.681 | 2.96 | air |  |
| 19 | 526.078 | 0.6 | 1.8061 / 33.3 | element 10 |
| 20 | 8.789 | 0.85 | air |  |
| 21 | 11.845 | 2.14 | 1.55332 / 71.7 | element 11, asphere |
| 22 | -62.598 | d22 | air |  |
| 23 | 15.631 | 3.15 | 1.59522 / 67.7 | element 12 |
| 24 | -12.878 | 0.6 | 1.90366 / 31.3 | element 13 |
| 25 | -27.059 | d25 | air |  |
| 26 | infinity | 1.97 | 1.51633 / 64.1 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 17 | -0.450803 | -1.33946E-05 | -2.84777E-07 |
| 21 | -1.31826 | 2.06647E-05 | 1.32008E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.94 | mm | 0.0158 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 8.94 | mm | 0.0358 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 34.97 deg, position 1 | 2.75 | mm | 0.055 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 38.76 | mm | 0.155 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 16.2 | mm | 0.0648 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 4.06 deg, position 2 | 2.75 | mm | 0.055 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 87.68 | mm | 0.351 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 10.62 | mm | 0.0438 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.8 deg, position 3 | 2.75 | mm | 0.055 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 2.55068): the printed height is that without distortion.
