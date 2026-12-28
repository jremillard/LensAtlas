# Zoom lens, 8 elements, 18.6 to 53 mm, f/3.6 to 6.7

- lens: US8446679B2/table-1
- source: US8446679B2
- example: Table 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.6 to 53
- f_number: 3.6 to 6.7
- half_field_deg: 43 to 15.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "Zoom lens system and electronic imaging apparatus
using the same". It has 8 elements and 5 aspheric surfaces. The focal length is 18.6 to 53 mm at
f/3.6 to 6.7, with a half field of 43 to 15.1 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d10 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 18.6 | 3.6 | 43 | 16.072 | 5.471 | 3.003 | 3.000644 |
| 2 | 28.01 | 4.9 | 28.2 | 10.253 | 3.178 | 13.049 | 3.002204 |
| 3 | 53 | 6.7 | 15.1 | 2 | 1.354 | 34.774 | 3.005408 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1334.671 | 1.2 | 1.618 / 63.4 | element 1 |
| 2 | 12.871 | 3.3 | air |  |
| 3 | 16.395 | 2.2 | 1.84666 / 23.8 | element 2 |
| 4 | 25.167 | d4 | air |  |
| 5 | infinity | 1 | air | stop |
| 6 | 14.14 | 4.215 | 1.497 / 81.6 | element 3 |
| 7 | -15.047 | 1.1 | 1.90366 / 31.3 | element 4 |
| 8 | -75.813 | 2.834 | air |  |
| 9 | 29.029 | 3.823 | 1.59201 / 67 | element 5, asphere |
| 10 | -17.34 | d10 | air | asphere |
| 11 | -104.029 | 1.5 | 1.52538 / 56.3 | element 6, asphere |
| 12 | 25.683 | 1.215 | air |  |
| 13 | -54.738 | 2.36 | 1.63548 / 23.9 | element 7, asphere |
| 14 | -28.914 | 4.225 | air | asphere |
| 15 | -8.87 | 1.2 | 1.58913 / 61.2 | element 8 |
| 16 | -19.156 | d16 | air |  |
| 17 | infinity | 2 | 1.51633 / 64.1 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 9 | 0 | -3.003E-05 | 5.68E-07 | 6.042E-09 |
| 10 | 0 | 1.112E-04 | 3.802E-07 | 8.883E-09 |
| 11 | 0 | 5.288E-05 | -4.674E-08 | 0 |
| 13 | 0 | 1.021E-04 | 2.72E-06 | -6.838E-09 |
| 14 | 0 | 5.377E-05 | 1.964E-06 | 6.335E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.6 | mm | 0.0744 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 3 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 43.0 deg, position 1 | 14.24 | mm | 0.285 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 28.01 | mm | 0.112 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 3 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 28.2 deg, position 2 | 14.24 | mm | 0.285 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 53 | mm | 0.212 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 3 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 15.1 deg, position 3 | 14.24 | mm | 0.285 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
