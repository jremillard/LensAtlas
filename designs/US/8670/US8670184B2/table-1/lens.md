# Zoom lens, 5 elements, 4.18 to 25.32 mm, f/3.5 to 6.6

- lens: US8670184B2/table-1
- source: US8670184B2
- example: Table 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.18 to 25.32
- f_number: 3.5 to 6.6
- half_field_deg: 43.2 to 8.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "Zoom lens system and electronic imaging apparatus
provided with the same". It has 5 elements and 10 aspheric surfaces. The focal length is 4.18 to
25.32 mm at f/3.5 to 6.6, with a half field of 43.2 to 8.6 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 4.18 | 3.5 | 43.2 | 19.588 | 3.081 | 3.409 | 0.591386 |
| 2 | 10.48 | 5.6 | 20.3 | 6.049 | 10.841 | 3.374 | 0.593575 |
| 3 | 25.32 | 6.6 | 8.6 | 0.741 | 29.02 | 3.439 | 0.600573 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -27.097 | 0.65 | 1.76802 / 49.2 | element 1, asphere |
| 2 | 6.747 | 1.987 | air | asphere |
| 3 | 9.309 | 2.188 | 1.63548 / 23.9 | element 2, asphere |
| 4 | 29.934 | d4 | air | asphere |
| 5 | infinity | 0.55 | air | stop |
| 6 | 5.35 | 2.432 | 1.4971 / 81.6 | element 3, asphere |
| 7 | -9.889 | 0.05 | air | asphere |
| 8 | 8.343 | 2.137 | 1.63548 / 23.9 | element 4, asphere |
| 9 | 3.457 | d9 | air | asphere |
| 10 | 31.761 | 1.9 | 1.54358 / 55.7 | element 5, asphere |
| 11 | -17.471 | d11 | air | asphere |
| 12 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.56 | air |  |
| 14 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 8.554E-04 | -1.434E-05 | 7.861E-08 | 0 |
| 2 | 0 | -1.314E-04 | 4.08E-05 | -9.891E-07 | 1.228E-09 |
| 3 | 0 | -1.024E-03 | 2.519E-05 | -6.169E-07 | 1.172E-08 |
| 4 | 0 | -5.198E-04 | 1.388E-06 | -1.124E-07 | 3.584E-09 |
| 6 | -3.526 | 2.131E-03 | -2.085E-05 | -3.156E-06 | 0 |
| 7 | 0 | 2.356E-03 | -1.909E-04 | 4.201E-06 | 0 |
| 8 | 0 | 5.387E-05 | -2.597E-05 | -1.342E-05 | 9.144E-07 |
| 9 | 0 | -3.227E-03 | 4.794E-04 | -9.257E-05 | 5.208E-06 |
| 10 | 0 | 6.914E-04 | -3.22E-05 | 1.737E-06 | -2.837E-08 |
| 11 | 0 | 1.081E-03 | -5.843E-05 | 2.968E-06 | -5.178E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.18 | mm | 0.0167 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.59 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 43.2 deg, position 1 | 3.3 | mm | 0.066 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 10.48 | mm | 0.0419 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.59 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 20.3 deg, position 2 | 3.86 | mm | 0.0772 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 25.32 | mm | 0.101 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.59 | mm | 0.0127 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 8.6 deg, position 3 | 3.86 | mm | 0.0772 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
