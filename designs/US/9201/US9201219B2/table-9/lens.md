# Camera lens, 11 elements, 90.07 mm, f/2.85

- lens: US9201219B2/table-9
- source: US9201219B2
- example: Table 9, TABLE-US-00009 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 90.07
- f_number: 2.85
- half_field_deg: 21.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by RICOH IMAGING COMPANY, LTD. from the patent "Close-distance correcting lens
system". It has 11 elements and one aspheric surface. The focal length is 90.07 mm at f/2.85, with a
half field of 21.1 degrees.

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
- Half field: 21.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 396.791 | 2 | 1.7433 / 49.2 | element 1 |
| 2 | 41.655 | 14.13 | air |  |
| 3 | 55.722 | 7.34 | 1.8045 / 39.6 | element 2 |
| 4 | 925.902 | 4.33 | air |  |
| 5 | 79.513 | 6.8 | 1.497 / 81.6 | element 3 |
| 6 | -130.947 | 8.61 | air |  |
| 7 | -270.69 | 1.45 | 1.6398 / 34.6 | element 4 |
| 8 | 34.89 | 4.44 | 1.84666 / 23.8 | element 5 |
| 9 | 71.321 | 6.22 | air |  |
| 10 | infinity | 6.75 | air | stop |
| 11 | -37.654 | 1.4 | 1.72825 / 28.3 | element 6 |
| 12 | 64.373 | 9.5 | 1.497 / 81.6 | element 7 |
| 13 | -36.125 | 1.51 | air |  |
| 14 | 56.221 | 5.74 | 1.80139 / 45.5 | element 8 |
| 15 | -183.527 | 5.68 | air | asphere |
| 16 | 224.032 | 1.5 | 1.6727 / 32.2 | element 9 |
| 17 | 45.955 | 5.03 | air |  |
| 18 | 126.696 | 5.01 | 1.80518 / 25.5 | element 10 |
| 19 | -90.517 | 3.7 | air |  |
| 20 | -107.635 | 1.45 | 1.70154 / 41.2 | element 11 |
| 21 | 148.223 | 70.111709 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 15 | 0 | 1.461E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 90.07 | mm | 0.36 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 70.11 | mm | 0.28 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 21.1 deg | 34.85 | mm | 0.697 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
