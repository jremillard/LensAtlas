# Zoom lens, 6 elements, 3.01 to 8.63 mm, f/3.5 to 5.9

- lens: US8514495B2/table-5
- source: US8514495B2
- example: Table 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.01 to 8.63
- f_number: 3.5 to 5.9
- half_field_deg: 42.7 to 15.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "Zoom lens system". It has 6 elements and 6 aspheric
surfaces. The focal length is 3.01 to 8.63 mm at f/3.5 to 5.9, with a half field of 42.7 to 15.4
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 | d13 |
|---|---|---|---|---|---|---|---|
| 1 | 3.01 | 3.5 | 42.7 | 7.523 | 1.962 | 1.3113 | 1.004606 |
| 2 | 5.06 | 4.6 | 26.2 | 3.751 | 5.776 | 1.269 | 1.004941 |
| 3 | 8.63 | 5.9 | 15.4 | 0.3 | 0.997 | 9.499 | 1.004897 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -516.136 | 0.5 | 1.6968 / 55.5 | element 1 |
| 2 | 2.884 | 1.112 | air |  |
| 3 | 10.314 | 4.347 | 1.63548 / 23.9 | element 2, asphere |
| 4 | 84.904 | d4 | air | asphere |
| 5 | infinity | 0 | air | stop |
| 6 | 4.821 | 2.744 | 1.55332 / 71.7 | element 3, asphere |
| 7 | -4.935 | 0.4 | air | asphere |
| 8 | 10.113 | 0.672 | 1.60641 / 27.2 | element 4 |
| 9 | 3.454 | d9 | air |  |
| 10 | infinity | 0.996 | 1.54358 / 55.7 | element 5, asphere |
| 11 | -15.651 | d11 | air | asphere |
| 12 | 12.565 | 4.423 | 1.60641 / 27.2 | element 6 |
| 13 | 10 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 2.39E-03 | 4.593E-04 | -5.055E-05 | 9.365E-06 |
| 4 | 0 | -8.829E-04 | 1.191E-04 | 4.734E-05 | -7.808E-06 |
| 6 | 0 | -3.801E-03 | 0 | 0 | 0 |
| 7 | 0 | 1.078E-03 | 0 | 0 | 0 |
| 10 | 0 | -5.986E-03 | 1.289E-03 | -3.152E-05 | 0 |
| 11 | 0 | -6.037E-03 | 8.594E-04 | 1.647E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.01 | mm | 0.012 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.01 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.7 deg, position 1 | 2.3 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 5.06 | mm | 0.0202 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.01 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 26.2 deg, position 2 | 2.3 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 8.63 | mm | 0.0345 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.01 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 15.4 deg, position 3 | 2.3 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
