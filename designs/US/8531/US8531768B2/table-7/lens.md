# Zoom lens, 10 elements, 16.22 to 53.51 mm, f/3.6 to 5.8

- lens: US8531768B2/table-7
- source: US8531768B2
- example: Table 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.22 to 53.51
- f_number: 3.6 to 5.8
- half_field_deg: 47.1 to 14.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "Zoom lens system". It has 10 elements and 7
aspheric surfaces. The focal length is 16.22 to 53.51 mm at f/3.6 to 5.8, with a half field of 47.1
to 14.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d16 | d18 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 16.22 | 3.6 | 47.1 | 25.52 | 6.112 | 7.483 | 3.181335 |
| 2 | 28.69 | 5 | 26.4 | 11.262 | 20.345 | 5.977 | 3.180841 |
| 3 | 53.51 | 5.8 | 14.8 | 2.949 | 45.748 | 2 | 3.175533 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 500 | 1.2 | 1.8042 / 46.5 | element 1 |
| 2 | 15.72 | 4.371 | air |  |
| 3 | 32.168 | 1.4 | 1.54358 / 55.7 | element 2, asphere |
| 4 | 24.4 | 0.1 | air | asphere |
| 5 | 24.846 | 2.908 | 1.84666 / 23.8 | element 3 |
| 6 | 62.17 | d6 | air |  |
| 7 | infinity | 0.2 | air | stop |
| 8 | 14.679 | 3.4 | 1.6935 / 53.2 | element 4, asphere |
| 9 | -39.498 | 0.1 | air | asphere |
| 10 | 23.683 | 3.4 | 1.618 / 63.4 | element 5 |
| 11 | -30.733 | 0.8 | 1.68893 / 31.2 | element 6 |
| 12 | 11.07 | 1.604 | air |  |
| 13 | -131.215 | 1.618 | 1.72916 / 54.7 | element 7 |
| 14 | -17.776 | 1.065 | air |  |
| 15 | -87.264 | 0.8 | 1.6968 / 55.5 | element 8 |
| 16 | 19.468 | d16 | air |  |
| 17 | 178.487 | 5.357 | 1.54358 / 55.7 | element 9, asphere |
| 18 | -30.729 | d18 | air | asphere |
| 19 | -42.495 | 1.6 | 1.54358 / 55.7 | element 10 |
| 20 | -53.879 | 0.2 | air | asphere |
| 21 | infinity | 2 | 1.5168 / 64.2 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -8.077E-05 | 2.678E-07 | -6.677E-10 |
| 4 | 0 | -1.013E-04 | 3.274E-07 | -1.139E-09 |
| 8 | -1.495 | 1.843E-05 | 1.034E-07 | 0 |
| 9 | 0 | 5.859E-05 | -4.389E-08 | 0 |
| 17 | 0 | 1.899E-05 | -9.932E-08 | 2.394E-10 |
| 18 | 0 | 3.258E-05 | -1.799E-07 | 4.226E-10 |
| 20 | 0 | 8.034E-07 | 1.338E-07 | -4.239E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.22 | mm | 0.0649 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 3.182 | mm | 0.0127 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 47.1 deg, position 1 | 14.2 | mm | 0.284 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 28.69 | mm | 0.115 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 3.182 | mm | 0.0143 | printed | TABLE-US-00007 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 26.4 deg, position 2 | 14.2 | mm | 0.284 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 53.51 | mm | 0.214 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 3.182 | mm | 0.0268 | printed | TABLE-US-00007 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 14.8 deg, position 3 | 14.2 | mm | 0.284 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
