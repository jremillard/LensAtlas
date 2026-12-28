# Zoom lens, 14 elements, 9.5 to 21.31 mm, f/4.4 to 5.8

- lens: US9377606B2/example-3
- source: US9377606B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.5 to 21.31
- f_number: 4.4 to 5.8
- half_field_deg: 55.12 to 32.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup device including
the same". It has 14 elements and 3 aspheric surfaces. The focal length is 9.5 to 21.31 mm at f/4.4
to 5.8, with a half field of 55.12 to 32.6 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d10 | d21 | d23 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 9.5 | 4.4 | 55.12 | 26.64 | 0.5 | 2.2 | 37.3 |
| 2 | 15.2 | 5.08 | 41.88 | 9.54 | 1.07 | 1.43 | 48.94 |
| 3 | 21.31 | 5.8 | 32.6 | 1.29 | 1.74 | 0.58 | 60.58 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.304 | 1.7 | 1.804 / 46.6 | element 1, asphere |
| 2 | 19.433 | 0.2 | air |  |
| 3 | 19.433 | 2.3 | 1.52996 / 55.8 | element 2 |
| 4 | 12.025 | 11.34 | air | asphere |
| 5 | 25.935 | 0.9 | 1.7725 / 49.6 | element 3 |
| 6 | 12.88 | 8.02 | air |  |
| 7 | -19.426 | 0.8 | 1.59522 / 67.7 | element 4 |
| 8 | -85.193 | 0.15 | air |  |
| 9 | 56.6 | 3.28 | 1.72047 / 34.7 | element 5 |
| 10 | -49.434 | d10 | air |  |
| 11 | -211.721 | 1.73 | 1.48749 / 70.2 | element 6 |
| 12 | -29.805 | 1.07 | air |  |
| 13 | 22.774 | 0.7 | 1.91082 / 35.3 | element 7 |
| 14 | 9.661 | 3.64 | 1.58144 / 40.8 | element 8 |
| 15 | -58.601 | 3.21 | air |  |
| 16 | infinity | 3.19 | air | stop |
| 17 | -27.572 | 0.7 | 1.83481 / 42.7 | element 9 |
| 18 | 11.105 | 3.57 | 1.71736 / 29.5 | element 10 |
| 19 | -31.515 | 0.15 | air |  |
| 20 | 21.783 | 3.76 | 1.497 / 81.5 | element 11 |
| 21 | -17.267 | d21 | air |  |
| 22 | -45.767 | 0.6 | 1.91082 / 35.3 | element 12 |
| 23 | 49.785 | d23 | air |  |
| 24 | 105.075 | 0.7 | 1.91082 / 35.3 | element 13 |
| 25 | 12.506 | 5.05 | 1.4971 / 81.6 | element 14 |
| 26 | -14.235 | d26 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -3.81397 | 1.78033E-05 | -6.0578E-09 | -5.40009E-11 | 8.31988E-14 | -1.6486E-17 |
| 4 | -0.372017 | -1.05015E-05 | 3.69314E-08 | 1.4499E-09 | -1.71363E-11 | 2.40573E-14 |
| 26 | 0 | -1.2331E-05 | -4.96373E-07 | 1.19352E-08 | -5.80436E-10 | 5.32465E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.5 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.3 | mm | 0.149 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 55.12 deg, position 1 | 13.63 | mm | 0.273 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 15.2 | mm | 0.0608 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 48.94 | mm | 0.196 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 41.88 deg, position 2 | 13.63 | mm | 0.273 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 21.31 | mm | 0.0852 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 60.58 | mm | 0.242 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 32.6 deg, position 3 | 13.63 | mm | 0.273 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, aspheric
  terms.
- **Doubtful value** `ih_1` (calculated 13.1258): the printed height is that without distortion.
