# Camera lens, 18 elements, 71.4 mm, f/2.9

- lens: US8405906B2/table-2
- source: US8405906B2
- example: Table 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 71.4
- f_number: 2.9
- half_field_deg: 17.36
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Zoom lens system, optical apparatus, and method
for manufacturing zoom lens system". It has 18 elements with spherical surfaces only. The focal
length is 71.4 mm at f/2.9, with a half field of 17.36 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.36 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 135.1468 | 2.2 | 1.84666 / 23.78 | element 1 |
| 2 | 84.9511 | 10 | 1.58913 / 61.16 | element 2 |
| 3 | -813.1564 | 0.2 | air |  |
| 4 | 113.3913 | 7 | 1.5186 / 69.98 | element 3 |
| 5 | 743.8242 | 5.92 | air |  |
| 6 | -2245.4292 | 2 | 1.816 / 46.62 | element 4 |
| 7 | 56.2633 | 8.71 | air |  |
| 8 | -61.9401 | 2 | 1.7432 / 49.31 | element 5 |
| 9 | 54.9894 | 6.58 | 1.84666 / 23.78 | element 6 |
| 10 | -499.2235 | 45.4 | air |  |
| 11 | -368.4063 | 3 | 1.84666 / 23.78 | element 7 |
| 12 | -191.2623 | 0.1 | air |  |
| 13 | 140.9456 | 8.53 | 1.49782 / 82.52 | element 8 |
| 14 | -47.6116 | 2 | 1.71736 / 29.52 | element 9 |
| 15 | -86.4134 | 29.97 | air |  |
| 16 | infinity | 1 | air | stop |
| 17 | 59.0174 | 6.31 | 1.62299 / 58.22 | element 10 |
| 18 | -140.9788 | 2 | 1.69895 / 30.13 | element 11 |
| 19 | -1550.1599 | 7.11 | air |  |
| 20 | 42.678 | 5.82 | 1.49782 / 82.52 | element 12 |
| 21 | 255.8094 | 4.21 | air |  |
| 22 | -249.8902 | 7 | 1.84666 / 23.78 | element 13 |
| 23 | -54.1617 | 2 | 1.6228 / 57.03 | element 14 |
| 24 | 39.8633 | 4.72 | air |  |
| 25 | -101.2003 | 2 | 1.84666 / 23.78 | element 15 |
| 26 | 47.6125 | 3.8 | air |  |
| 27 | 257.6495 | 4.2 | 1.61293 / 36.96 | element 16 |
| 28 | -53.9609 | 0.1 | air |  |
| 29 | 53.2999 | 2 | 1.49782 / 82.52 | element 17 |
| 30 | 46.7243 | 24.04 | air |  |
| 31 | 51.0023 | 7.56 | 1.49782 / 82.52 | element 18 |
| 32 | -500 | 42.0895 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 71.4 | mm | 0.286 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 42.1 | mm | 0.168 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 17.36 deg | 21.6 | mm | 0.432 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
